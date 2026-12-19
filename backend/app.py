"""
Приложение для транскрибации m4a аудиофайлов в SRT субтитры.
Использует GigaAm и Fast-Whisper-base модели.
Интерфейс построен на Gradio.
"""

import os
import logging
import tempfile
import time
from pathlib import Path

import gradio as gr

from transcriber import AudioTranscriber, generate_srt

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Глобальные переменные для хранения загруженных моделей
_models = {}


def get_model(engine: str, model_size: str, device: str, compute_type: str) -> AudioTranscriber:
    """
    Получает или создаёт экземпляр модели транскрибации.
    Кэширует модели для повторного использования.
    """
    cache_key = f"{engine}_{model_size}_{device}_{compute_type}"
    
    if cache_key not in _models:
        logger.info(f"Загрузка модели: {cache_key}")
        _models[cache_key] = AudioTranscriber(
            engine=engine,
            model_size=model_size,
            device=device,
            compute_type=compute_type
        )
    
    return _models[cache_key]


def transcribe_audio(
    audio_file,
    engine: str,
    model_size: str,
    language: str,
    device: str,
    compute_type: str,
    beam_size: int,
    vad_filter: bool,
    progress=gr.Progress()
):
    """
    Основная функция транскрибации.
    
    Args:
        audio_file: Загруженный аудиофайл
        engine: Движок (fast-whisper или gigaam)
        model_size: Размер модели
        language: Язык
        device: Устройство
        compute_type: Тип вычислений
        beam_size: Размер луча
        vad_filter: VAD фильтр
        progress: Gradio progress tracker
    
    Returns:
        Кортеж (SRT текст, путь к файлу, статус)
    """
    if audio_file is None:
        return "Загрузите аудиофайл", None, "⚠️ Файл не загружен"
    
    audio_path = audio_file if isinstance(audio_file, str) else audio_file.name
    
    if not os.path.exists(audio_path):
        return "Ошибка: файл не найден", None, "❌ Файл не существует"
    
    try:
        progress(0.1, desc="Загрузка модели...")
        
        model = get_model(engine, model_size, device, compute_type)
        
        progress(0.3, desc="Транскрибация аудио...")
        
        # Параметры для транскрибации
        kwargs = {}
        if engine == "fast-whisper":
            kwargs = {
                "beam_size": int(beam_size),
                "vad_filter": vad_filter
            }
        
        start_time = time.time()
        
        srt_content = model.transcribe_to_srt(
            audio_path=audio_path,
            language=language,
            **kwargs
        )
        
        elapsed = time.time() - start_time
        
        progress(0.9, desc="Сохранение результата...")
        
        # Сохраняем SRT файл
        output_dir = tempfile.mkdtemp()
        audio_name = Path(audio_path).stem
        srt_path = os.path.join(output_dir, f"{audio_name}.srt")
        
        with open(srt_path, 'w', encoding='utf-8') as f:
            f.write(srt_content)
        
        progress(1.0, desc="Готово!")
        
        status = f"✅ Готово! Время: {elapsed:.1f}с | Движок: {engine} | Модель: {model_size}"
        
        return srt_content, srt_path, status
    
    except Exception as e:
        logger.exception("Ошибка транскрибации")
        error_msg = str(e)
        return f"❌ Ошибка: {error_msg}", None, f"❌ {error_msg}"


def create_interface():
    """Создаёт Gradio интерфейс."""
    
    with gr.Blocks(
        title="🎙️ Audio Transcriber - M4A to SRT",
        theme=gr.themes.Soft(),
        css="""
        .main-title { text-align: center; margin-bottom: 20px; }
        .status-box { font-weight: bold; }
        """
    ) as app:
        gr.Markdown(
            """
            # 🎙️ Audio Transcriber — M4A → SRT
            
            Транскрибация аудиофайлов в субтитры с использованием **GigaAm** и **Fast-Whisper**.
            
            ---
            """
        )
        
        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown("### 📁 Входные данные")
                
                audio_input = gr.Audio(
                    label="Загрузите аудиофайл (m4a, wav, mp3, flac)",
                    type="filepath",
                    sources=["upload", "microphone"]
                )
                
                gr.Markdown("### ⚙️ Настройки модели")
                
                engine = gr.Radio(
                    choices=["fast-whisper", "gigaam"],
                    value="fast-whisper",
                    label="Движок транскрибации",
                    info="Fast-Whisper — мультиязычный, GigaAm — оптимизирован для русского"
                )
                
                model_size = gr.Dropdown(
                    choices=["tiny", "base", "small", "medium", "large-v3"],
                    value="base",
                    label="Размер модели",
                    info="Больше модель = лучше качество, но медленнее"
                )
                
                language = gr.Dropdown(
                    choices=["ru", "en", "uk", "de", "fr", "es", "auto"],
                    value="ru",
                    label="Язык",
                    info="Язык аудио (auto — автоматическое определение)"
                )
                
                with gr.Row():
                    device = gr.Dropdown(
                        choices=["auto", "cpu", "cuda"],
                        value="auto",
                        label="Устройство"
                    )
                    compute_type = gr.Dropdown(
                        choices=["auto", "int8", "float16", "float32"],
                        value="auto",
                        label="Тип вычислений"
                    )
                
                with gr.Row():
                    beam_size = gr.Slider(
                        minimum=1, maximum=10, value=5, step=1,
                        label="Beam Size",
                        info="Размер луча (Fast-Whisper)"
                    )
                    vad_filter = gr.Checkbox(
                        value=True,
                        label="VAD Filter",
                        info="Фильтр тишины (Fast-Whisper)"
                    )
                
                transcribe_btn = gr.Button(
                    "🚀 Транскрибировать",
                    variant="primary",
                    size="lg"
                )
            
            with gr.Column(scale=1):
                gr.Markdown("### 📝 Результат")
                
                status_output = gr.Textbox(
                    label="Статус",
                    interactive=False,
                    elem_classes="status-box"
                )
                
                srt_output = gr.Textbox(
                    label="SRT субтитры",
                    lines=20,
                    max_lines=50,
                    interactive=False,
                    show_copy_button=True
                )
                
                srt_file = gr.File(
                    label="Скачать SRT файл",
                    interactive=False
                )
        
        # Обработка кнопки
        transcribe_btn.click(
            fn=transcribe_audio,
            inputs=[
                audio_input, engine, model_size, language,
                device, compute_type, beam_size, vad_filter
            ],
            outputs=[srt_output, srt_file, status_output]
        )
        
        gr.Markdown(
            """
            ---
            ### 📋 Поддерживаемые форматы
            | Формат | Расширение | Поддержка |
            |--------|-----------|-----------|
            | M4A (AAC) | .m4a | ✅ |
            | WAV | .wav | ✅ |
            | MP3 | .mp3 | ✅ |
            | FLAC | .flac | ✅ |
            | OGG | .ogg | ✅ |
            
            ### 🔧 Требования
            - Python 3.9+
            - ffmpeg (для конвертации m4a)
            - CUDA (опционально, для GPU ускорения)
            """
        )
    
    return app


if __name__ == "__main__":
    app = create_interface()
    app.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False,
        show_error=True
    )
