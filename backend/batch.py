"""
Batch-скрипт для обработки нескольких файлов.

Использование:
    python batch.py /path/to/audio/folder --engine fast-whisper --model base
    python batch.py file1.m4a file2.m4a file3.m4a --output /path/to/output/
"""

import argparse
import os
import sys
import glob
import time
import logging
from pathlib import Path

from transcriber import AudioTranscriber

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)

SUPPORTED_EXTENSIONS = {'.m4a', '.wav', '.mp3', '.flac', '.ogg', '.webm', '.aac'}


def find_audio_files(paths: list) -> list:
    """Находит все аудиофайлы по указанным путям."""
    audio_files = []
    
    for path in paths:
        if os.path.isdir(path):
            # Рекурсивный поиск в директории
            for ext in SUPPORTED_EXTENSIONS:
                audio_files.extend(glob.glob(os.path.join(path, f'**/*{ext}'), recursive=True))
        elif os.path.isfile(path):
            ext = os.path.splitext(path)[1].lower()
            if ext in SUPPORTED_EXTENSIONS:
                audio_files.append(path)
            else:
                logger.warning(f"Неподдерживаемый формат: {path}")
        else:
            # Попробуем как glob pattern
            matched = glob.glob(path)
            for f in matched:
                if os.path.isfile(f):
                    ext = os.path.splitext(f)[1].lower()
                    if ext in SUPPORTED_EXTENSIONS:
                        audio_files.append(f)
    
    return sorted(set(audio_files))


def main():
    parser = argparse.ArgumentParser(
        description="Пакетная транскрибация аудиофайлов в SRT"
    )
    
    parser.add_argument(
        'inputs',
        nargs='+',
        help='Пути к файлам или директориям с аудио'
    )
    
    parser.add_argument(
        '--engine', '-e',
        choices=['fast-whisper', 'gigaam'],
        default='fast-whisper',
        help='Движок транскрибации'
    )
    
    parser.add_argument(
        '--model', '-m',
        default='base',
        help='Размер модели'
    )
    
    parser.add_argument(
        '--lang', '-l',
        default='ru',
        help='Язык распознавания'
    )
    
    parser.add_argument(
        '--device', '-d',
        choices=['auto', 'cpu', 'cuda'],
        default='auto',
        help='Устройство'
    )
    
    parser.add_argument(
        '--compute-type', '-ct',
        default='auto',
        help='Тип вычислений'
    )
    
    parser.add_argument(
        '--output', '-o',
        help='Директория для SRT файлов (по умолчанию: рядом с аудио)'
    )
    
    args = parser.parse_args()
    
    # Поиск файлов
    audio_files = find_audio_files(args.inputs)
    
    if not audio_files:
        logger.error("Аудиофайлы не найдены")
        sys.exit(1)
    
    print(f"\n🎙️  Batch Transcriber")
    print(f"{'='*50}")
    print(f"  Найдено файлов: {len(audio_files)}")
    print(f"  Движок: {args.engine}")
    print(f"  Модель: {args.model}")
    print(f"{'='*50}\n")
    
    # Инициализация модели
    print("📦 Загрузка модели...")
    transcriber = AudioTranscriber(
        engine=args.engine,
        model_size=args.model,
        device=args.device,
        compute_type=args.compute_type
    )
    print("✅ Модель загружена\n")
    
    # Обработка файлов
    total_start = time.time()
    success_count = 0
    error_count = 0
    
    for i, audio_file in enumerate(audio_files, 1):
        print(f"[{i}/{len(audio_files)}] Обработка: {audio_file}")
        
        # Определяем путь вывода
        if args.output:
            os.makedirs(args.output, exist_ok=True)
            base_name = Path(audio_file).stem
            output_path = os.path.join(args.output, f"{base_name}.srt")
        else:
            base_name = os.path.splitext(audio_file)[0]
            output_path = f"{base_name}.srt"
        
        try:
            start = time.time()
            
            kwargs = {}
            if args.engine == "fast-whisper":
                kwargs = {"vad_filter": True}
            
            transcriber.transcribe_to_srt(
                audio_path=audio_file,
                language=args.lang,
                output_path=output_path,
                **kwargs
            )
            
            elapsed = time.time() - start
            print(f"  ✅ Готово ({elapsed:.1f}с) → {output_path}")
            success_count += 1
            
        except Exception as e:
            logger.error(f"  ❌ Ошибка: {e}")
            error_count += 1
    
    total_elapsed = time.time() - total_start
    
    print(f"\n{'='*50}")
    print(f"  Итого: {success_count} успешно, {error_count} ошибок")
    print(f"  Общее время: {total_elapsed:.1f}с")
    print(f"{'='*50}\n")


if __name__ == '__main__':
    main()
