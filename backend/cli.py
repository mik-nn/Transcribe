#!/usr/bin/env python3
"""
CLI-интерфейс для транскрибации аудиофайлов в SRT субтитры.

Использование:
    python cli.py input.m4a --engine fast-whisper --model base --lang ru
    python cli.py input.m4a --engine gigaam --output result.srt
"""

import argparse
import sys
import os
import time
import logging

from transcriber import AudioTranscriber

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s'
)
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(
        description="Транскрибация аудиофайлов в SRT субтитры",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры:
  python cli.py recording.m4a
  python cli.py recording.m4a --engine gigaam
  python cli.py recording.m4a --engine fast-whisper --model small --device cuda
  python cli.py recording.m4a --lang en --output subtitles.srt
        """
    )
    
    parser.add_argument(
        'input',
        help='Путь к аудиофайлу (m4a, wav, mp3, flac, ogg)'
    )
    
    parser.add_argument(
        '--engine', '-e',
        choices=['fast-whisper', 'gigaam'],
        default='fast-whisper',
        help='Движок транскрибации (по умолчанию: fast-whisper)'
    )
    
    parser.add_argument(
        '--model', '-m',
        default='base',
        help='Размер/тип модели (по умолчанию: base)'
    )
    
    parser.add_argument(
        '--lang', '-l',
        default='ru',
        help='Язык распознавания (по умолчанию: ru)'
    )
    
    parser.add_argument(
        '--device', '-d',
        choices=['auto', 'cpu', 'cuda'],
        default='auto',
        help='Устройство для вычислений (по умолчанию: auto)'
    )
    
    parser.add_argument(
        '--compute-type', '-ct',
        choices=['auto', 'int8', 'float16', 'float32'],
        default='auto',
        help='Тип вычислений (по умолчанию: auto)'
    )
    
    parser.add_argument(
        '--beam-size', '-b',
        type=int,
        default=5,
        help='Размер луча для Fast-Whisper (по умолчанию: 5)'
    )
    
    parser.add_argument(
        '--no-vad',
        action='store_true',
        help='Отключить VAD фильтр'
    )
    
    parser.add_argument(
        '--output', '-o',
        help='Путь для сохранения SRT файла (по умолчанию: <input>.srt)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Подробный вывод'
    )
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    # Проверяем входной файл
    if not os.path.exists(args.input):
        logger.error(f"Файл не найден: {args.input}")
        sys.exit(1)
    
    # Определяем путь вывода
    if args.output:
        output_path = args.output
    else:
        base_name = os.path.splitext(args.input)[0]
        output_path = f"{base_name}.srt"
    
    print(f"\n{'='*60}")
    print(f"  🎙️  Audio Transcriber — M4A → SRT")
    print(f"{'='*60}")
    print(f"  Входной файл: {args.input}")
    print(f"  Движок:       {args.engine}")
    print(f"  Модель:       {args.model}")
    print(f"  Язык:         {args.lang}")
    print(f"  Устройство:   {args.device}")
    print(f"  Выход:        {output_path}")
    print(f"{'='*60}\n")
    
    try:
        # Инициализация модели
        print("📦 Загрузка модели...")
        transcriber = AudioTranscriber(
            engine=args.engine,
            model_size=args.model,
            device=args.device,
            compute_type=args.compute_type
        )
        
        # Транскрибация
        print("🎧 Транскрибация аудио...")
        start_time = time.time()
        
        kwargs = {}
        if args.engine == "fast-whisper":
            kwargs = {
                "beam_size": args.beam_size,
                "vad_filter": not args.no_vad
            }
        
        srt_content = transcriber.transcribe_to_srt(
            audio_path=args.input,
            language=args.lang,
            output_path=output_path,
            **kwargs
        )
        
        elapsed = time.time() - start_time
        
        # Результат
        print(f"\n✅ Транскрибация завершена за {elapsed:.1f}с")
        print(f"📄 SRT файл сохранён: {output_path}")
        
        # Подсчёт статистики
        num_segments = srt_content.count('\n\n') + 1
        print(f"📊 Сегментов: {num_segments}")
        
        # Вывод первых нескольких сегментов
        lines = srt_content.split('\n')
        preview_lines = min(15, len(lines))
        print(f"\n{'─'*40}")
        print("Предпросмотр:")
        print(f"{'─'*40}")
        for line in lines[:preview_lines]:
            print(f"  {line}")
        if len(lines) > preview_lines:
            print(f"  ... (ещё {len(lines) - preview_lines} строк)")
        print()
        
    except KeyboardInterrupt:
        print("\n\n⚠️ Прервано пользователем")
        sys.exit(130)
    except Exception as e:
        logger.error(f"Ошибка: {e}")
        if args.verbose:
            logger.exception("Детали ошибки:")
        sys.exit(1)


if __name__ == '__main__':
    main()
