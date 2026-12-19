"""
Модуль транскрибации аудиофайлов с использованием GigaAm и Fast-Whisper.
Поддерживает формат m4a и генерирует SRT субтитры.
"""

import os
import subprocess
import tempfile
import wave
import struct
from pathlib import Path
from typing import List, Tuple, Optional
import logging

logger = logging.getLogger(__name__)


def convert_m4a_to_wav(m4a_path: str, sample_rate: int = 16000) -> str:
    """
    Конвертирует m4a файл в WAV формат (16kHz, mono, 16-bit) для обработки STT моделями.
    
    Args:
        m4a_path: Путь к исходному m4a файлу
        sample_rate: Частота дискретизации (по умолчанию 16000 Hz)
    
    Returns:
        Путь к временному WAV файлу
    """
    wav_path = tempfile.mktemp(suffix='.wav')
    
    try:
        # Используем ffmpeg для конвертации
        subprocess.run(
            [
                'ffmpeg', '-y',
                '-i', m4a_path,
                '-ar', str(sample_rate),
                '-ac', '1',
                '-sample_fmt', 's16',
                wav_path
            ],
            capture_output=True,
            check=True
        )
    except FileNotFoundError:
        raise RuntimeError(
            "ffmpeg не найден. Установите ffmpeg: "
            "Ubuntu/Debian: sudo apt install ffmpeg\n"
            "macOS: brew install ffmpeg\n"
            "Windows: https://ffmpeg.org/download.html"
        )
    except subprocess.CalledProcessError as e:
        raise RuntimeError(f"Ошибка конвертации аудио: {e.stderr.decode()}")
    
    return wav_path


def get_audio_duration(wav_path: str) -> float:
    """Получает длительность WAV файла в секундах."""
    with wave.open(wav_path, 'rb') as wf:
        frames = wf.getnframes()
        rate = wf.getframerate()
        return frames / float(rate)


def format_srt_time(seconds: float) -> str:
    """
    Форматирует время в SRT формат: HH:MM:SS,mmm
    
    Args:
        seconds: Время в секундах
    
    Returns:
        Строка в формате SRT времени
    """
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    millis = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def generate_srt(segments: List[Tuple[float, float, str]], output_path: str = None) -> str:
    """
    Генерирует SRT контент из списка сегментов.
    
    Args:
        segments: Список кортежей (start_time, end_time, text)
        output_path: Опциональный путь для сохранения файла
    
    Returns:
        SRT контент в виде строки
    """
    srt_lines = []
    
    for idx, (start, end, text) in enumerate(segments, 1):
        srt_lines.append(f"{idx}")
        srt_lines.append(f"{format_srt_time(start)} --> {format_srt_time(end)}")
        srt_lines.append(text.strip())
        srt_lines.append("")  # Пустая строка между субтитрами
    
    srt_content = "\n".join(srt_lines)
    
    if output_path:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(srt_content)
    
    return srt_content


class FastWhisperTranscriber:
    """Транскрибация с использованием Fast-Whisper (CTranslate2)."""
    
    def __init__(self, model_size: str = "base", device: str = "auto", compute_type: str = "auto"):
        """
        Инициализация Fast-Whisper модели.
        
        Args:
            model_size: Размер модели (tiny, base, small, medium, large-v2, large-v3)
            device: Устройство (auto, cpu, cuda)
            compute_type: Тип вычислений (auto, int8, float16, float32)
        """
        try:
            from faster_whisper import WhisperModel
        except ImportError:
            raise ImportError(
                "faster-whisper не установлен. Установите: pip install faster-whisper"
            )
        
        logger.info(f"Загрузка Fast-Whisper модели: {model_size} на {device}")
        
        self.model = WhisperModel(
            model_size,
            device=device,
            compute_type=compute_type
        )
        self.model_name = f"fast-whisper-{model_size}"
        logger.info("Модель Fast-Whisper загружена успешно")
    
    def transcribe(self, audio_path: str, language: str = "ru", 
                   beam_size: int = 5, vad_filter: bool = True) -> List[Tuple[float, float, str]]:
        """
        Транскрибирует аудиофайл и возвращает сегменты с таймкодами.
        
        Args:
            audio_path: Путь к аудиофайлу (wav или m4a)
            language: Язык распознавания (ru, en, и т.д.)
            beam_size: Размер луча для декодирования
            vad_filter: Использовать VAD фильтр для удаления тишины
        
        Returns:
            Список кортежей (start_time, end_time, text)
        """
        # Конвертируем m4a в wav если необходимо
        if audio_path.lower().endswith('.m4a'):
            wav_path = convert_m4a_to_wav(audio_path)
            cleanup_path = wav_path
        else:
            wav_path = audio_path
            cleanup_path = None
        
        try:
            segments_iter, info = self.model.transcribe(
                wav_path,
                language=language,
                beam_size=beam_size,
                vad_filter=vad_filter,
                vad_parameters=dict(
                    min_silence_duration_ms=500,
                    speech_pad_ms=200
                )
            )
            
            logger.info(f"Обнаружен язык: {info.language} (вероятность: {info.language_probability:.2f})")
            
            segments = []
            for segment in segments_iter:
                segments.append((
                    segment.start,
                    segment.end,
                    segment.text.strip()
                ))
                logger.debug(f"[{format_srt_time(segment.start)} --> {format_srt_time(segment.end)}] {segment.text}")
            
            return segments
        
        finally:
            if cleanup_path and os.path.exists(cleanup_path):
                os.remove(cleanup_path)


class GigaAmTranscriber:
    """Транскрибация с использованием GigaAm (SberDevices)."""
    
    def __init__(self, model_type: str = "standard"):
        """
        Инициализация GigaAm модели.
        
        Args:
            model_type: Тип модели (standard, small)
        """
        try:
            import gigaam
        except ImportError:
            raise ImportError(
                "gigaam не установлен. Установите: pip install gigaam"
            )
        
        logger.info(f"Загрузка GigaAm модели: {model_type}")
        
        if model_type == "small":
            self.model = gigaam.load_model("small")
        else:
            self.model = gigaam.load_model()
        
        self.model_name = f"gigaam-{model_type}"
        logger.info("Модель GigaAm загружена успешно")
    
    def transcribe(self, audio_path: str) -> List[Tuple[float, float, str]]:
        """
        Транскрибирует аудиофайл и возвращает сегменты с таймкодами.
        
        Args:
            audio_path: Путь к аудиофайлу (wav или m4a)
        
        Returns:
            Список кортежей (start_time, end_time, text)
        """
        try:
            # GigaAm поддерживает прямую транскрибацию с таймкодами
            result = self.model.transcribe(audio_path, timestamps=True)
            
            segments = []
            
            if isinstance(result, dict) and 'segments' in result:
                # Формат с сегментами
                for seg in result['segments']:
                    segments.append((
                        seg.get('start', 0.0),
                        seg.get('end', 0.0),
                        seg.get('text', '').strip()
                    ))
            elif isinstance(result, list):
                # Формат списка сегментов
                for seg in result:
                    if isinstance(seg, dict):
                        segments.append((
                            seg.get('start', 0.0),
                            seg.get('end', 0.0),
                            seg.get('text', '').strip()
                        ))
                    elif isinstance(seg, (tuple, list)) and len(seg) >= 3:
                        segments.append((seg[0], seg[1], str(seg[2]).strip()))
            else:
                # Если модель вернула просто текст, разбиваем на сегменты по предложениям
                full_text = str(result).strip() if not isinstance(result, str) else result.strip()
                duration = 0.0
                
                # Конвертируем для получения длительности
                if audio_path.lower().endswith('.m4a'):
                    wav_path = convert_m4a_to_wav(audio_path)
                    duration = get_audio_duration(wav_path)
                    os.remove(wav_path)
                else:
                    duration = get_audio_duration(audio_path)
                
                # Разбиваем текст на предложения
                sentences = self._split_to_sentences(full_text)
                segment_duration = duration / max(len(sentences), 1)
                
                for i, sentence in enumerate(sentences):
                    start = i * segment_duration
                    end = (i + 1) * segment_duration
                    segments.append((start, end, sentence.strip()))
            
            return segments
        
        except Exception as e:
            logger.error(f"Ошибка транскрибации GigaAm: {e}")
            raise
    
    def _split_to_sentences(self, text: str) -> List[str]:
        """Разбивает текст на предложения."""
        import re
        # Разбиваем по точкам, восклицательным и вопросительным знакам
        sentences = re.split(r'(?<=[.!?])\s+', text)
        return [s.strip() for s in sentences if s.strip()]


class AudioTranscriber:
    """
    Универсальный класс транскрибации, объединяющий GigaAm и Fast-Whisper.
    """
    
    def __init__(self, engine: str = "fast-whisper", model_size: str = "base",
                 device: str = "auto", compute_type: str = "auto"):
        """
        Инициализация транскрайбера.
        
        Args:
            engine: Движок транскрибации (fast-whisper или gigaam)
            model_size: Размер модели
            device: Устройство вычислений
            compute_type: Тип вычислений
        """
        self.engine = engine
        
        if engine == "fast-whisper":
            self.transcriber = FastWhisperTranscriber(
                model_size=model_size,
                device=device,
                compute_type=compute_type
            )
        elif engine == "gigaam":
            self.transcriber = GigaAmTranscriber(
                model_type=model_size
            )
        else:
            raise ValueError(f"Неизвестный движок: {engine}. Используйте 'fast-whisper' или 'gigaam'")
    
    def transcribe_to_srt(self, audio_path: str, language: str = "ru",
                          output_path: str = None, **kwargs) -> str:
        """
        Транскрибирует аудиофайл и генерирует SRT субтитры.
        
        Args:
            audio_path: Путь к аудиофайлу
            language: Язык распознавания
            output_path: Путь для сохранения SRT файла
            **kwargs: Дополнительные параметры для модели
        
        Returns:
            SRT контент в виде строки
        """
        logger.info(f"Начало транскрибации: {audio_path}")
        logger.info(f"Движок: {self.engine}")
        
        if self.engine == "fast-whisper":
            segments = self.transcriber.transcribe(
                audio_path,
                language=language,
                **kwargs
            )
        else:
            segments = self.transcriber.transcribe(audio_path)
        
        if not segments:
            logger.warning("Не обнаружено речи в аудиофайле")
            return "1\n00:00:00,000 --> 00:00:00,000\n[Речь не обнаружена]\n"
        
        srt_content = generate_srt(segments, output_path)
        
        logger.info(f"Транскрибация завершена. Сегментов: {len(segments)}")
        
        return srt_content
