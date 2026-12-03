# Piper Studio

**Офлайн-озвучка текста для Windows** — удобная оболочка для нейросетевого синтеза речи [Piper](https://github.com/OHF-Voice/piper1-gpl).
Вставляете список фраз — получаете отдельный WAV-файл на каждую. Без интернета, без подписок, бесплатно.

Подходит для озвучки игр, видео, презентаций, обучающих материалов — везде, где нужно много коротких реплик.

*English description below.*

---

## Возможности

**Голоса**
- Каталог всех голосов Piper (около 190 голосов, 50+ языков, в том числе русский, латышский, английский, немецкий…).
- Скачивание прямо из программы, с прогрессом и отменой; образец голоса перед скачиванием.
- Перед скачиванием показывается карточка модели с её лицензией.

**Озвучка**
- Вставка большого текста с разбивкой на фразы: по строкам, по пустым строкам, по разделителю или по предложениям.
- Каждая фраза — отдельный файл. Имя файла можно задать:
  прямо в строке (`scientist_hello | Привет, я учёный!`), списком имён по порядку, из файла
  или вставкой двух столбцов из Excel (имя + текст).
- Предпросмотр: видно, как разобьётся текст и как будут называться файлы.
- Прослушивание любой фразы до сохранения.
- По желанию — общий файл со всеми фразами и паузами между ними, плюс `_список.txt` (файл → текст).
- Скорость, выразительность, ритм, громкость; выбор диктора у многоголосых моделей.

**Эффекты голоса**
- Высота тона без изменения скорости, рация, телефон, робот, мегафон, старое радио, реверберация, эхо.
- Готовые пресеты: учёный, великан, мультяшный, бурундук, робот, призрак, пещера, большой зал и др.

**Удобство**
- Интерфейс на 5 языках: русский, English, latviešu, Deutsch, français (переключатель в шапке, при первом запуске — по языку Windows).
- Тёмная тема, правка текста прямо в окне (контекстное меню мыши).
- Список фраз и настройки сохраняются между запусками.

## Установка

1. Откройте раздел **[Releases](../../releases)** и скачайте `PiperStudio_Setup.exe`.
2. Запустите установщик. Права администратора не нужны — программа ставится в профиль пользователя.
3. При первом запуске откройте вкладку **«Голоса»** и скачайте голос (например, `ru_RU-irina-medium`).

> Windows может предупредить о «неизвестном издателе» — программа не подписана платным сертификатом.
> Нажмите «Подробнее» → «Выполнить в любом случае».

## Быстрый старт

1. **Голоса** → выберите язык → «Скачать…» → прочитайте лицензию → подтвердите.
2. **Озвучка** → «Вставить текст» → вставьте фразы, при необходимости задайте имена файлов.
3. Выберите голос, при желании — пресет эффекта, проверьте фразу кнопкой ▶.
4. «Озвучить все» — файлы появятся в выбранной папке.

## Запуск из исходников

Нужен Python 3.10+ и Windows 10/11 (с WebView2, он есть в Windows по умолчанию).

```bat
pip install piper-tts pywebview
python app.py
```

Или просто `run.bat` — он сам доустановит зависимости.
`make_shortcut.bat` создаёт ярлык на рабочем столе и в меню «Пуск» для запуска из исходников.

### Сборка exe и установщика

```bat
build.bat
```

Собирает `dist\PiperStudio\PiperStudio.exe` (PyInstaller). Если установлен
[Inno Setup 6](https://jrsoftware.org/isinfo.php), сразу собирается и `installer\PiperStudio_Setup.exe`.

### Состав проекта

| Файл | Назначение |
|---|---|
| `app.py` | программа: окно, синтез, скачивание голосов |
| `effects.py` | эффекты голоса (numpy) |
| `web/index.html` | интерфейс |
| `web/i18n.js` | переводы интерфейса (добавить язык — дописать столбец) |
| `voices.json` | запасной каталог голосов на случай работы без интернета |
| `installer.iss` | сценарий установщика Inno Setup |

## Лицензии

**Piper Studio** — © 2026 JemikiVa. Свободная программа под лицензией
**GNU GPL v3 или новее** (см. [LICENSE](LICENSE)). Её можно бесплатно использовать, распространять и изменять;
изменённые версии тоже должны распространяться под GPL с исходным кодом.
Программа предоставляется «как есть», без каких-либо гарантий.

Используемые компоненты: Piper TTS / piper-tts (GPL-3.0-or-later), eSpeak NG (GPL-3.0),
ONNX Runtime (MIT), pywebview (BSD-3-Clause), NumPy (BSD-3-Clause).

### ⚠ Голоса — отдельная тема

Голосовые модели **не входят** в программу и скачиваются отдельно с
[huggingface.co/rhasspy/piper-voices](https://huggingface.co/rhasspy/piper-voices).
У каждого голоса своя лицензия, которую задаёт автор набора записей, на котором он обучен:
одни разрешают почти любое использование, другие — **только некоммерческое** или требуют указать автора.
Лицензия Piper Studio на голоса не распространяется.

Перед использованием озвучки — особенно в игре, видео или платном проекте — прочитайте карточку модели.
Программа показывает её перед скачиванием и сохраняет рядом с голосом (`*.MODEL_CARD.md`).

---

## English

**Piper Studio** is a free offline text-to-speech app for Windows, built on [Piper](https://github.com/OHF-Voice/piper1-gpl).
Paste a list of phrases and get a separate WAV file for each one. Useful for game dialogue, videos and presentations.

- Browse and download any Piper voice (~190 voices, 50+ languages) right from the app, with a sample and license card.
- Split pasted text into phrases by lines, blank lines, a separator or sentences.
- Name output files yourself: `file_name | text`, a list of names, a file or two columns pasted from Excel.
- Speed, expressiveness and volume controls; voice effects (pitch, radio, phone, robot, megaphone, reverb, echo) with character presets.
- Interface in 5 languages: English, Russian, Latvian, German, French (switch in the header; picked from the Windows language on first start).

**Install:** download `PiperStudio_Setup.exe` from [Releases](../../releases).
**From source:** `pip install piper-tts pywebview`, then `python app.py`.

**License:** GPL-3.0-or-later. Voice models are downloaded separately and each has its **own license**
(some are non-commercial only) — check the model card before using generated audio.
