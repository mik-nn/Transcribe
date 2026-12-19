# 🎙️ Audio Transcriber — M4A to SRT

Приложение для транскрибации аудиофайлов (m4a, wav, mp3, flac) в субтитры формата SRT.

Поддерживает два движка:
- **Fast-Whisper** — быстрая реализация Whisper от OpenAI на CTranslate2
- **GigaAm** — STT модель от SberDevices, оптимизированная для русского языка

## 📋 Требования

- Python 3.9+
- ffmpeg (для конвертации аудио)
- GPU (опционально, для ускорения)

## 🚀 Установка

### 1. Установите ffmpeg

```bash
# Ubuntu/Debian
sudo apt update && sudo apt install ffmpeg

# macOS
brew install ffmpeg

# Windows
# Скачайте с https://ffmpeg.org/download.html
```

### 2. Установите Python зависимости

```bash
cd backend
pip install -r requirements.txt
```

### 3. (Опционально) Установите CUDA для GPU

```bash
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
```

## 🏃 Запуск

```bash
cd backend
python app.py
```

Откройте браузер по адресу: http://localhost:7860

## 📖 Использование

### Через веб-интерфейс (Gradio)

1. Загрузите аудиофайл (m4a, wav, mp3, flac)
2. Выберите движок транскрибации
3. Настройте параметры модели
4. Нажмите "Транскрибировать"
5. Скопируйте SRT текст или скачайте файл

### Через Python API

```python
from transcriber import AudioTranscriber

# Инициализация с Fast-Whisper
transcriber = AudioTranscriber(
    engine="fast-whisper",
    model_size="base",
    device="cpu"
)

# Транскрибация в SRT
srt_content = transcriber.transcribe_to_srt(
    audio_path="recording.m4a",
    language="ru",
    output_path="output.srt"
)

print(srt_content)
```

```python
# Инициализация с GigaAm
transcriber = AudioTranscriber(
    engine="gigaam",
    model_type="standard"
)

srt_content = transcriber.transcribe_to_srt(
    audio_path="recording.m4a",
    output_path="output.srt"
)
```

## ⚙️ Параметры

### Fast-Whisper

| Параметр | Описание | По умолчанию |
|----------|----------|-------------|
| model_size | tiny, base, small, medium, large-v3 | base |
| device | auto, cpu, cuda | auto |
| compute_type | auto, int8, float16, float32 | auto |
| beam_size | Размер луча декодирования | 5 |
| vad_filter | Фильтр Voice Activity Detection | True |
| language | Язык (ru, en, uk, ...) | ru |

### GigaAm

| Параметр | Описание | По умолчанию |
|----------|----------|-------------|
| model_type | standard, small | standard |

## 📁 Структура проекта

```
backend/
├── app.py              # Gradio веб-интерфейс
├── transcriber.py      # Логика транскрибации
├── requirements.txt    # Зависимости Python
└── README.md          # Документация
```

## 📝 Формат SRT

Результат транскрибации — стандартный SRT файл:

```srt
1
00:00:00,000 --> 00:00:03,500
Привет, это первый сегмент субтитров.

2
00:00:03,500 --> 00:00:07,200
Второй сегмент с текстом распознавания.

3
00:00:07,200 --> 00:00:10,800
И третий сегмент завершает пример.
```

## 🔧 Troubleshooting

### ffmpeg не найден
Установите ffmpeg (см. раздел Установка).

### CUDA Out of Memory
Используйте `compute_type="int8"` или уменьшите `model_size`.

### Медленная транскрибация
- Используйте GPU (device="cuda")
- Уменьшите модель (tiny или base)
- Включите VAD фильтр

## 📄 Лицензия

MIT
