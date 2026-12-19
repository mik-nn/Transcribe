import { useState } from 'react'

function App() {
  const [activeTab, setActiveTab] = useState<'overview' | 'install' | 'usage' | 'api'>('overview')

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      {/* Header */}
      <header className="border-b border-white/10 backdrop-blur-sm">
        <div className="max-w-6xl mx-auto px-6 py-6">
          <div className="flex items-center gap-4">
            <div className="text-4xl">🎙️</div>
            <div>
              <h1 className="text-3xl font-bold text-white">Audio Transcriber</h1>
              <p className="text-purple-300 text-sm">M4A → SRT | GigaAm + Fast-Whisper</p>
            </div>
          </div>
        </div>
      </header>

      {/* Hero Section */}
      <section className="max-w-6xl mx-auto px-6 py-12">
        <div className="bg-white/5 backdrop-blur-md rounded-2xl border border-white/10 p-8 mb-8">
          <h2 className="text-2xl font-bold text-white mb-4">
            Транскрибация аудио в субтитры
          </h2>
          <p className="text-gray-300 text-lg mb-6">
            Приложение для конвертации аудиофайлов (m4a, wav, mp3, flac) в SRT субтитры 
            с использованием нейросетевых моделей распознавания речи.
          </p>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="bg-gradient-to-r from-blue-500/20 to-blue-600/10 rounded-xl p-5 border border-blue-500/30">
              <div className="flex items-center gap-3 mb-2">
                <span className="text-2xl">⚡</span>
                <h3 className="text-white font-semibold">Fast-Whisper</h3>
              </div>
              <p className="text-gray-400 text-sm">
                Быстрая реализация Whisper от OpenAI на CTranslate2. 
                Мультиязычная поддержка, VAD фильтр, GPU ускорение.
              </p>
            </div>
            <div className="bg-gradient-to-r from-green-500/20 to-green-600/10 rounded-xl p-5 border border-green-500/30">
              <div className="flex items-center gap-3 mb-2">
                <span className="text-2xl">🇷🇺</span>
                <h3 className="text-white font-semibold">GigaAm</h3>
              </div>
              <p className="text-gray-400 text-sm">
                STT модель от SberDevices. Оптимизирована для русского языка, 
                высокое качество распознавания.
              </p>
            </div>
          </div>
        </div>

        {/* Tabs */}
        <div className="flex gap-2 mb-6 flex-wrap">
          {[
            { id: 'overview', label: '📋 Обзор', icon: '' },
            { id: 'install', label: '📦 Установка', icon: '' },
            { id: 'usage', label: '🚀 Использование', icon: '' },
            { id: 'api', label: '🔧 API', icon: '' },
          ].map(tab => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id as any)}
              className={`px-5 py-2.5 rounded-lg font-medium text-sm transition-all ${
                activeTab === tab.id
                  ? 'bg-purple-500 text-white shadow-lg shadow-purple-500/30'
                  : 'bg-white/5 text-gray-400 hover:bg-white/10 hover:text-white'
              }`}
            >
              {tab.label}
            </button>
          ))}
        </div>

        {/* Tab Content */}
        <div className="bg-white/5 backdrop-blur-md rounded-2xl border border-white/10 p-8">
          {activeTab === 'overview' && <OverviewTab />}
          {activeTab === 'install' && <InstallTab />}
          {activeTab === 'usage' && <UsageTab />}
          {activeTab === 'api' && <ApiTab />}
        </div>

        {/* SRT Preview */}
        <div className="mt-8 bg-white/5 backdrop-blur-md rounded-2xl border border-white/10 p-8">
          <h3 className="text-xl font-bold text-white mb-4">📝 Пример SRT вывода</h3>
          <pre className="bg-black/40 rounded-xl p-6 text-sm overflow-x-auto border border-white/5">
            <code className="text-green-400">
{`1
00:00:00,000 --> 00:00:03,500
Привет, добро пожаловать на эту презентацию.

2
00:00:03,500 --> 00:00:07,200
Сегодня мы поговорим о транскрибации аудио.

3
00:00:07,200 --> 00:00:11,800
Мы используем модели GigaAm и Fast-Whisper.

4
00:00:11,800 --> 00:00:15,400
Результат сохраняется в формате SRT субтитров.

5
00:00:15,400 --> 00:00:19,000
Эти субтитры можно использовать в видеоплеерах.`}
            </code>
          </pre>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-white/10 mt-12">
        <div className="max-w-6xl mx-auto px-6 py-6">
          <p className="text-gray-500 text-center text-sm">
            Audio Transcriber — M4A to SRT | Python + Gradio + Fast-Whisper + GigaAm
          </p>
        </div>
      </footer>
    </div>
  )
}

function OverviewTab() {
  return (
    <div className="space-y-6">
      <h3 className="text-xl font-bold text-white">Возможности</h3>
      
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {[
          { icon: '🎵', title: 'Форматы', desc: 'm4a, wav, mp3, flac, ogg, webm' },
          { icon: '🌐', title: 'Языки', desc: 'Русский, English, и 90+ языков' },
          { icon: '📄', title: 'Выход', desc: 'SRT субтитры с таймкодами' },
          { icon: '🖥️', title: 'Интерфейсы', desc: 'Web (Gradio), CLI, Batch' },
          { icon: '⚡', title: 'GPU', desc: 'CUDA ускорение для NVIDIA' },
          { icon: '🔇', title: 'VAD', desc: 'Фильтр тишины и пауз' },
        ].map((item, i) => (
          <div key={i} className="bg-white/5 rounded-xl p-4 border border-white/5">
            <div className="text-2xl mb-2">{item.icon}</div>
            <h4 className="text-white font-medium text-sm">{item.title}</h4>
            <p className="text-gray-400 text-xs mt-1">{item.desc}</p>
          </div>
        ))}
      </div>

      <div className="mt-6">
        <h4 className="text-white font-semibold mb-3">Структура проекта</h4>
        <pre className="bg-black/40 rounded-xl p-4 text-sm border border-white/5">
          <code className="text-blue-300">
{`backend/
├── app.py              # 🌐 Gradio веб-интерфейс
├── transcriber.py      # 🧠 Логика транскрибации
├── cli.py              # ⌨️  CLI для одного файла
├── batch.py            # 📦 Пакетная обработка
├── requirements.txt    # 📋 Зависимости
└── README.md           # 📖 Документация`}
          </code>
        </pre>
      </div>

      <div className="mt-6">
        <h4 className="text-white font-semibold mb-3">Сравнение моделей</h4>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead>
              <tr className="border-b border-white/10">
                <th className="text-left py-2 px-3 text-gray-400">Характеристика</th>
                <th className="text-left py-2 px-3 text-blue-400">Fast-Whisper</th>
                <th className="text-left py-2 px-3 text-green-400">GigaAm</th>
              </tr>
            </thead>
            <tbody className="text-gray-300">
              <tr className="border-b border-white/5">
                <td className="py-2 px-3">Языки</td>
                <td className="py-2 px-3">90+</td>
                <td className="py-2 px-3">Русский, English</td>
              </tr>
              <tr className="border-b border-white/5">
                <td className="py-2 px-3">Качество (русский)</td>
                <td className="py-2 px-3">⭐⭐⭐⭐</td>
                <td className="py-2 px-3">⭐⭐⭐⭐⭐</td>
              </tr>
              <tr className="border-b border-white/5">
                <td className="py-2 px-3">Скорость</td>
                <td className="py-2 px-3">Быстрая (CTranslate2)</td>
                <td className="py-2 px-3">Средняя</td>
              </tr>
              <tr className="border-b border-white/5">
                <td className="py-2 px-3">Размер модели</td>
                <td className="py-2 px-3">39MB — 3GB</td>
                <td className="py-2 px-3">~1GB</td>
              </tr>
              <tr>
                <td className="py-2 px-3">Таймкоды</td>
                <td className="py-2 px-3">✅ Встроенные</td>
                <td className="py-2 px-3">✅ Поддержка</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}

function InstallTab() {
  return (
    <div className="space-y-6">
      <h3 className="text-xl font-bold text-white">Установка</h3>
      
      <div className="space-y-4">
        <div>
          <h4 className="text-white font-semibold mb-2 flex items-center gap-2">
            <span className="bg-purple-500/30 text-purple-300 text-xs px-2 py-0.5 rounded">Шаг 1</span>
            Установите ffmpeg
          </h4>
          <div className="bg-black/40 rounded-xl p-4 border border-white/5 space-y-2">
            <div>
              <span className="text-gray-500 text-xs"># Ubuntu/Debian</span>
              <pre className="text-green-400 text-sm">sudo apt update && sudo apt install ffmpeg</pre>
            </div>
            <div>
              <span className="text-gray-500 text-xs"># macOS</span>
              <pre className="text-green-400 text-sm">brew install ffmpeg</pre>
            </div>
            <div>
              <span className="text-gray-500 text-xs"># Windows — скачайте с ffmpeg.org</span>
            </div>
          </div>
        </div>

        <div>
          <h4 className="text-white font-semibold mb-2 flex items-center gap-2">
            <span className="bg-purple-500/30 text-purple-300 text-xs px-2 py-0.5 rounded">Шаг 2</span>
            Установите Python зависимости
          </h4>
          <div className="bg-black/40 rounded-xl p-4 border border-white/5">
            <pre className="text-green-400 text-sm">
{`cd backend
pip install -r requirements.txt`}
            </pre>
          </div>
        </div>

        <div>
          <h4 className="text-white font-semibold mb-2 flex items-center gap-2">
            <span className="bg-purple-500/30 text-purple-300 text-xs px-2 py-0.5 rounded">Шаг 3</span>
            (Опционально) Установите CUDA для GPU
          </h4>
          <div className="bg-black/40 rounded-xl p-4 border border-white/5">
            <pre className="text-green-400 text-sm">
{`pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121`}
            </pre>
          </div>
        </div>

        <div>
          <h4 className="text-white font-semibold mb-2 flex items-center gap-2">
            <span className="bg-purple-500/30 text-purple-300 text-xs px-2 py-0.5 rounded">Шаг 4</span>
            Запустите приложение
          </h4>
          <div className="bg-black/40 rounded-xl p-4 border border-white/5">
            <pre className="text-green-400 text-sm">
{`# Веб-интерфейс (Gradio)
python app.py

# Или CLI
python cli.py recording.m4a --engine fast-whisper --model base`}
            </pre>
          </div>
        </div>
      </div>

      <div className="mt-6 bg-yellow-500/10 border border-yellow-500/30 rounded-xl p-4">
        <p className="text-yellow-300 text-sm">
          💡 <strong>Совет:</strong> Для GPU ускорения нужна видеокарта NVIDIA с поддержкой CUDA. 
          Без GPU приложение будет работать на процессоре (медленнее, но функционально).
        </p>
      </div>
    </div>
  )
}

function UsageTab() {
  return (
    <div className="space-y-6">
      <h3 className="text-xl font-bold text-white">Использование</h3>

      <div className="space-y-6">
        {/* Web UI */}
        <div>
          <h4 className="text-white font-semibold mb-3 flex items-center gap-2">
            🌐 Веб-интерфейс (Gradio)
          </h4>
          <div className="bg-black/40 rounded-xl p-4 border border-white/5">
            <pre className="text-green-400 text-sm">
{`python app.py
# Откройте http://localhost:7860`}
            </pre>
          </div>
          <p className="text-gray-400 text-sm mt-2">
            Загрузите файл через браузер, выберите модель и нажмите "Транскрибировать".
            Результат можно скопировать или скачать как .srt файл.
          </p>
        </div>

        {/* CLI */}
        <div>
          <h4 className="text-white font-semibold mb-3 flex items-center gap-2">
            ⌨️ CLI — одиночный файл
          </h4>
          <div className="bg-black/40 rounded-xl p-4 border border-white/5 space-y-3">
            <div>
              <span className="text-gray-500 text-xs"># Базовая транскрибация</span>
              <pre className="text-green-400 text-sm">python cli.py recording.m4a</pre>
            </div>
            <div>
              <span className="text-gray-500 text-xs"># С выбором движка и модели</span>
              <pre className="text-green-400 text-sm">python cli.py recording.m4a --engine gigaam --model standard</pre>
            </div>
            <div>
              <span className="text-gray-500 text-xs"># С указанием выхода и GPU</span>
              <pre className="text-green-400 text-sm">python cli.py recording.m4a --engine fast-whisper --model small --device cuda --output subs.srt</pre>
            </div>
            <div>
              <span className="text-gray-500 text-xs"># English language</span>
              <pre className="text-green-400 text-sm">python cli.py recording.m4a --lang en --model medium</pre>
            </div>
          </div>
        </div>

        {/* Batch */}
        <div>
          <h4 className="text-white font-semibold mb-3 flex items-center gap-2">
            📦 Batch — пакетная обработка
          </h4>
          <div className="bg-black/40 rounded-xl p-4 border border-white/5 space-y-3">
            <div>
              <span className="text-gray-500 text-xs"># Обработка всей директории</span>
              <pre className="text-green-400 text-sm">python batch.py /path/to/audio/folder --engine fast-whisper</pre>
            </div>
            <div>
              <span className="text-gray-500 text-xs"># Несколько файлов с выводом в папку</span>
              <pre className="text-green-400 text-sm">python batch.py file1.m4a file2.m4a file3.m4a --output ./srt_output/</pre>
            </div>
            <div>
              <span className="text-gray-500 text-xs"># Рекурсивный поиск + GigaAm</span>
              <pre className="text-green-400 text-sm">python batch.py ./recordings/ --engine gigaam --output ./subtitles/</pre>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

function ApiTab() {
  return (
    <div className="space-y-6">
      <h3 className="text-xl font-bold text-white">Python API</h3>

      <div className="space-y-6">
        <div>
          <h4 className="text-white font-semibold mb-3">Базовое использование</h4>
          <div className="bg-black/40 rounded-xl p-4 border border-white/5">
            <pre className="text-sm">
              <code>
                <span className="text-purple-400">from</span>
                <span className="text-gray-300"> transcriber </span>
                <span className="text-purple-400">import</span>
                <span className="text-blue-300"> AudioTranscriber</span>
                {'\n\n'}
                <span className="text-gray-500"># Инициализация с Fast-Whisper</span>{'\n'}
                <span className="text-gray-300">transcriber = </span>
                <span className="text-blue-300">AudioTranscriber</span>
                <span className="text-gray-300">(</span>{'\n'}
                <span className="text-gray-300">{'    '}engine=</span>
                <span className="text-green-400">"fast-whisper"</span>
                <span className="text-gray-300">,</span>{'\n'}
                <span className="text-gray-300">{'    '}model_size=</span>
                <span className="text-green-400">"base"</span>
                <span className="text-gray-300">,</span>{'\n'}
                <span className="text-gray-300">{'    '}device=</span>
                <span className="text-green-400">"cpu"</span>{'\n'}
                <span className="text-gray-300">)</span>{'\n\n'}
                <span className="text-gray-500"># Транскрибация в SRT</span>{'\n'}
                <span className="text-gray-300">srt_content = transcriber.</span>
                <span className="text-yellow-300">transcribe_to_srt</span>
                <span className="text-gray-300">(</span>{'\n'}
                <span className="text-gray-300">{'    '}audio_path=</span>
                <span className="text-green-400">"recording.m4a"</span>
                <span className="text-gray-300">,</span>{'\n'}
                <span className="text-gray-300">{'    '}language=</span>
                <span className="text-green-400">"ru"</span>
                <span className="text-gray-300">,</span>{'\n'}
                <span className="text-gray-300">{'    '}output_path=</span>
                <span className="text-green-400">"output.srt"</span>{'\n'}
                <span className="text-gray-300">)</span>{'\n\n'}
                <span className="text-yellow-300">print</span>
                <span className="text-gray-300">(srt_content)</span>
              </code>
            </pre>
          </div>
        </div>

        <div>
          <h4 className="text-white font-semibold mb-3">GigaAm</h4>
          <div className="bg-black/40 rounded-xl p-4 border border-white/5">
            <pre className="text-sm">
              <code>
                <span className="text-purple-400">from</span>
                <span className="text-gray-300"> transcriber </span>
                <span className="text-purple-400">import</span>
                <span className="text-blue-300"> AudioTranscriber</span>
                {'\n\n'}
                <span className="text-gray-500"># Инициализация с GigaAm</span>{'\n'}
                <span className="text-gray-300">transcriber = </span>
                <span className="text-blue-300">AudioTranscriber</span>
                <span className="text-gray-300">(</span>{'\n'}
                <span className="text-gray-300">{'    '}engine=</span>
                <span className="text-green-400">"gigaam"</span>
                <span className="text-gray-300">,</span>{'\n'}
                <span className="text-gray-300">{'    '}model_size=</span>
                <span className="text-green-400">"standard"</span>{'\n'}
                <span className="text-gray-300">)</span>{'\n\n'}
                <span className="text-gray-300">srt_content = transcriber.</span>
                <span className="text-yellow-300">transcribe_to_srt</span>
                <span className="text-gray-300">(</span>{'\n'}
                <span className="text-gray-300">{'    '}audio_path=</span>
                <span className="text-green-400">"recording.m4a"</span>
                <span className="text-gray-300">,</span>{'\n'}
                <span className="text-gray-300">{'    '}output_path=</span>
                <span className="text-green-400">"output.srt"</span>{'\n'}
                <span className="text-gray-300">)</span>
              </code>
            </pre>
          </div>
        </div>

        <div>
          <h4 className="text-white font-semibold mb-3">Классы и методы</h4>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-white/10">
                  <th className="text-left py-2 px-3 text-gray-400">Класс</th>
                  <th className="text-left py-2 px-3 text-gray-400">Метод</th>
                  <th className="text-left py-2 px-3 text-gray-400">Описание</th>
                </tr>
              </thead>
              <tbody className="text-gray-300">
                <tr className="border-b border-white/5">
                  <td className="py-2 px-3 text-blue-300">AudioTranscriber</td>
                  <td className="py-2 px-3 text-yellow-300">__init__()</td>
                  <td className="py-2 px-3">engine, model_size, device, compute_type</td>
                </tr>
                <tr className="border-b border-white/5">
                  <td className="py-2 px-3 text-blue-300">AudioTranscriber</td>
                  <td className="py-2 px-3 text-yellow-300">transcribe_to_srt()</td>
                  <td className="py-2 px-3">Полная транскрибация → SRT строка</td>
                </tr>
                <tr className="border-b border-white/5">
                  <td className="py-2 px-3 text-blue-300">FastWhisperTranscriber</td>
                  <td className="py-2 px-3 text-yellow-300">transcribe()</td>
                  <td className="py-2 px-3">Транскрибация → список сегментов</td>
                </tr>
                <tr className="border-b border-white/5">
                  <td className="py-2 px-3 text-blue-300">GigaAmTranscriber</td>
                  <td className="py-2 px-3 text-yellow-300">transcribe()</td>
                  <td className="py-2 px-3">Транскрибация → список сегментов</td>
                </tr>
                <tr>
                  <td className="py-2 px-3 text-blue-300">—</td>
                  <td className="py-2 px-3 text-yellow-300">generate_srt()</td>
                  <td className="py-2 px-3">Сегменты → SRT формат</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

        <div>
          <h4 className="text-white font-semibold mb-3">Параметры Fast-Whisper</h4>
          <div className="overflow-x-auto">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-white/10">
                  <th className="text-left py-2 px-3 text-gray-400">Параметр</th>
                  <th className="text-left py-2 px-3 text-gray-400">Тип</th>
                  <th className="text-left py-2 px-3 text-gray-400">По умолчанию</th>
                  <th className="text-left py-2 px-3 text-gray-400">Описание</th>
                </tr>
              </thead>
              <tbody className="text-gray-300">
                <tr className="border-b border-white/5">
                  <td className="py-2 px-3 text-purple-300">model_size</td>
                  <td className="py-2 px-3">str</td>
                  <td className="py-2 px-3">"base"</td>
                  <td className="py-2 px-3">tiny, base, small, medium, large-v3</td>
                </tr>
                <tr className="border-b border-white/5">
                  <td className="py-2 px-3 text-purple-300">language</td>
                  <td className="py-2 px-3">str</td>
                  <td className="py-2 px-3">"ru"</td>
                  <td className="py-2 px-3">Код языка (ISO 639-1)</td>
                </tr>
                <tr className="border-b border-white/5">
                  <td className="py-2 px-3 text-purple-300">beam_size</td>
                  <td className="py-2 px-3">int</td>
                  <td className="py-2 px-3">5</td>
                  <td className="py-2 px-3">Размер луча декодирования</td>
                </tr>
                <tr className="border-b border-white/5">
                  <td className="py-2 px-3 text-purple-300">vad_filter</td>
                  <td className="py-2 px-3">bool</td>
                  <td className="py-2 px-3">True</td>
                  <td className="py-2 px-3">Фильтр Voice Activity Detection</td>
                </tr>
                <tr>
                  <td className="py-2 px-3 text-purple-300">compute_type</td>
                  <td className="py-2 px-3">str</td>
                  <td className="py-2 px-3">"auto"</td>
                  <td className="py-2 px-3">int8, float16, float32</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
