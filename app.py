# -*- coding: utf-8 -*-
"""
Piper Studio — оболочка для Piper TTS на pywebview.
  * каталог голосов с прямым скачиванием (HuggingFace rhasspy/piper-voices)
  * пакетная озвучка: каждая фраза -> отдельный WAV (+ по желанию общий файл)
JemikiVa
"""
import base64
import dataclasses
import inspect
import json
import os
import re
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
import urllib.parse
import urllib.request
import wave

APP_NAME = "Piper Studio"
APP_VERSION = "1.5"
APP_ID = "JemikiVa.PiperStudio"  # чтобы Windows не группировал окно с python.exe
APP_AUTHOR = "JemikiVa"
APP_LICENSE = "GPL-3.0-or-later"
HF_MAIN = "https://huggingface.co/rhasspy/piper-voices/resolve/main/"
SAMPLES = "https://rhasspy.github.io/piper-samples/samples/"
HTTP_HEADERS = {"User-Agent": "PiperStudio/1.0"}
CATALOG_MAX_AGE = 3 * 24 * 3600  # обновлять каталог раз в 3 дня


def app_dir():
    if getattr(sys, "frozen", False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))


def res_path(*parts):
    return os.path.join(getattr(sys, "_MEIPASS", app_dir()), *parts)


# ---------------------------------------------------------------- Piper
PIPER_ERROR = None
try:
    from piper import PiperVoice
    try:
        from piper import SynthesisConfig  # piper-tts >= 1.3
    except Exception:
        SynthesisConfig = None
except Exception as exc:  # piper не установлен
    PiperVoice = None
    SynthesisConfig = None
    PIPER_ERROR = f"{type(exc).__name__}: {exc}"


def piper_version():
    try:
        from importlib.metadata import version
        return version("piper-tts")
    except Exception:
        return "?"


# ---------------------------------------------------------------- utils
_TR = dict(zip(
    "абвгдеёжзийклмнопрстуфхцчшщъыьэюя",
    ["a", "b", "v", "g", "d", "e", "e", "zh", "z", "i", "y", "k", "l", "m", "n", "o", "p",
     "r", "s", "t", "u", "f", "h", "ts", "ch", "sh", "sch", "", "y", "", "e", "yu", "ya"]))


def translit(s):
    out = []
    for ch in s:
        low = ch.lower()
        if low in _TR:
            t = _TR[low]
            out.append(t.capitalize() if ch != low else t)
        else:
            out.append(ch)
    s = "".join(out)
    s = unicodedata.normalize("NFKD", s)
    return "".join(c for c in s if not unicodedata.combining(c))


def safe_name(s, latin=False, maxlen=48):
    s = (s or "").strip()
    if latin:
        s = translit(s)
        s = re.sub(r"[^A-Za-z0-9 _\-]", "", s)
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]', "", s)
    s = re.sub(r"[\s.,;!?…«»“”\"'()\[\]]+", "_", s)
    s = re.sub(r"_+", "_", s).strip("._ ")
    return s[:maxlen].rstrip("._ ")


def wav_duration(path):
    try:
        with wave.open(path, "rb") as w:
            return w.getnframes() / float(w.getframerate())
    except Exception:
        return 0.0


def merge_wavs(paths, dest, pause_ms):
    with wave.open(paths[0], "rb") as w0:
        nch, sw, fr = w0.getnchannels(), w0.getsampwidth(), w0.getframerate()
    silence = b"\x00" * int(fr * pause_ms / 1000.0) * sw * nch
    with wave.open(dest, "wb") as out:
        out.setnchannels(nch)
        out.setsampwidth(sw)
        out.setframerate(fr)
        for i, p in enumerate(paths):
            with wave.open(p, "rb") as w:
                out.writeframes(w.readframes(w.getnframes()))
            if i < len(paths) - 1 and silence:
                out.writeframes(silence)


def _win_clip_get():
    import ctypes
    u, k = ctypes.windll.user32, ctypes.windll.kernel32
    u.GetClipboardData.restype = ctypes.c_void_p
    k.GlobalLock.restype = ctypes.c_void_p
    k.GlobalLock.argtypes = [ctypes.c_void_p]
    k.GlobalUnlock.argtypes = [ctypes.c_void_p]
    for _ in range(5):
        if u.OpenClipboard(None):
            break
        time.sleep(0.05)
    else:
        return None
    try:
        h = u.GetClipboardData(13)  # CF_UNICODETEXT
        if not h:
            return ""
        p = k.GlobalLock(h)
        try:
            return ctypes.wstring_at(p)
        finally:
            k.GlobalUnlock(h)
    finally:
        u.CloseClipboard()


def _win_clip_set(text):
    import ctypes
    u, k = ctypes.windll.user32, ctypes.windll.kernel32
    k.GlobalAlloc.restype = ctypes.c_void_p
    k.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
    k.GlobalLock.restype = ctypes.c_void_p
    k.GlobalLock.argtypes = [ctypes.c_void_p]
    k.GlobalUnlock.argtypes = [ctypes.c_void_p]
    u.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
    u.SetClipboardData.restype = ctypes.c_void_p
    data = text.encode("utf-16-le") + b"\x00\x00"
    h = k.GlobalAlloc(0x0002, len(data))  # GMEM_MOVEABLE
    p = k.GlobalLock(h)
    ctypes.memmove(p, data, len(data))
    k.GlobalUnlock(h)
    for _ in range(5):
        if u.OpenClipboard(None):
            break
        time.sleep(0.05)
    else:
        return False
    try:
        u.EmptyClipboard()
        u.SetClipboardData(13, h)
        return True
    finally:
        u.CloseClipboard()


def read_text_file(path):
    with open(path, "rb") as f:
        raw = f.read()
    for enc in ("utf-8-sig", "utf-16", "cp1251", "cp1257", "latin-1"):
        try:
            t = raw.decode(enc)
            if enc == "utf-16" and not raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
                continue
            return t
        except Exception:
            continue
    return raw.decode("utf-8", "replace")


def open_in_explorer(path):
    if sys.platform.startswith("win"):
        os.startfile(path)  # noqa
    elif sys.platform == "darwin":
        subprocess.Popen(["open", path])
    else:
        subprocess.Popen(["xdg-open", path])


# ---------------------------------------------------------------- переводы сообщений
# ключ: [ru, en, lv, de, fr]
_LANG_IDX = {"ru": 0, "en": 1, "lv": 2, "de": 3, "fr": 4}
_MSG = {
    "no_catalog": ["Нет каталога: {e}", "No catalog: {e}", "Nav kataloga: {e}", "Kein Katalog: {e}", "Pas de catalogue : {e}"],
    "no_license": ["Файл LICENSE не найден. Текст GPL-3.0: https://www.gnu.org/licenses/gpl-3.0.html",
                   "LICENSE file not found. GPL-3.0 text: https://www.gnu.org/licenses/gpl-3.0.html",
                   "LICENSE fails nav atrasts. GPL-3.0 teksts: https://www.gnu.org/licenses/gpl-3.0.html",
                   "Datei LICENSE nicht gefunden. GPL-3.0-Text: https://www.gnu.org/licenses/gpl-3.0.html",
                   "Fichier LICENSE introuvable. Texte GPL-3.0 : https://www.gnu.org/licenses/gpl-3.0.html"],
    "ft_text": ["Текст (*.txt;*.md;*.csv)", "Text (*.txt;*.md;*.csv)", "Teksts (*.txt;*.md;*.csv)", "Text (*.txt;*.md;*.csv)", "Texte (*.txt;*.md;*.csv)"],
    "ft_all": ["Все файлы (*.*)", "All files (*.*)", "Visi faili (*.*)", "Alle Dateien (*.*)", "Tous les fichiers (*.*)"],
    "voice_not_in_catalog": ["Голос не найден в каталоге", "Voice not found in the catalog", "Balss nav atrasta katalogā", "Stimme nicht im Katalog gefunden", "Voix introuvable dans le catalogue"],
    "already_dl": ["Уже скачивается", "Already downloading", "Jau tiek lejupielādēta", "Wird bereits heruntergeladen", "Téléchargement déjà en cours"],
    "cancelled": ["Отменено", "Cancelled", "Atcelts", "Abgebrochen", "Annulé"],
    "voice_missing": ["Голос «{k}» не найден в папке голосов", "Voice “{k}” not found in the voices folder", "Balss “{k}” nav atrasta balsu mapē", "Stimme „{k}“ nicht im Stimmenordner gefunden", "Voix « {k} » introuvable dans le dossier des voix"],
    "no_piper": ["Piper не найден: {e}", "Piper not found: {e}", "Piper nav atrasts: {e}", "Piper nicht gefunden: {e}", "Piper introuvable : {e}"],
    "empty": ["Пустая фраза", "Empty phrase", "Tukša frāze", "Leerer Satz", "Phrase vide"],
    "busy": ["Озвучка уже идёт", "Synthesis is already running", "Ierunāšana jau notiek", "Vertonung läuft bereits", "Synthèse déjà en cours"],
    "no_voice": ["Не выбран голос", "No voice selected", "Balss nav izvēlēta", "Keine Stimme ausgewählt", "Aucune voix choisie"],
    "loading_voice": ["Загружаю голос…", "Loading voice…", "Ielādēju balsi…", "Stimme wird geladen…", "Chargement de la voix…"],
    "progress": ["Озвучиваю {i} из {n}…", "Synthesizing {i} of {n}…", "Ierunāju {i} no {n}…", "Vertone {i} von {n}…", "Synthèse {i} sur {n}…"],
}
_FILES = {"ru": ("_список.txt", "_все_фразы.wav")}
_FILES_LATIN = ("_list.txt", "_all_phrases.wav")


# ---------------------------------------------------------------- settings
DEFAULTS = {
    "voices_dir": "",
    "output_dir": "",
    "voice": "",
    "speaker": 0,
    "speed": 1.0,
    "noise_scale": 0.667,
    "noise_w": 0.8,
    "volume": 1.0,
    "pause_ms": 400,
    "numbering": True,
    "latin": False,
    "merge": False,
    "lang_filter": "ru_RU",
    "phrases": [],
    "about_seen": False,
    "ui_lang": "",
    # эффекты голоса
    "fx_preset": "",
    "fx_pitch": 0.0,
    "fx_effect": "none",
    "fx_amount": 70,
    "fx_reverb": 0,
    "fx_room": 40,
    "fx_echo": 0,
    "fx_echo_ms": 250,
}


class Api:
    """Методы этого класса доступны из JS как window.pywebview.api.*"""

    def __init__(self):
        self._window = None
        self._settings_file = os.path.join(app_dir(), "settings.json")
        self._s = dict(DEFAULTS)
        self._s["voices_dir"] = os.path.join(app_dir(), "voices")
        self._s["output_dir"] = os.path.join(app_dir(), "output")
        self._load_settings()
        self._catalog = {}
        self._voices = {}
        self._voice_lock = threading.Lock()
        self._downloads = set()
        self._cancel_dl = set()
        self._busy = False
        self._cancel = False

    # ---------- служебное
    def _t(self, key, **kw):
        row = _MSG.get(key)
        if not row:
            return key
        txt = row[_LANG_IDX.get(self._s.get("ui_lang") or "ru", 1)]
        return txt.format(**kw) if kw else txt

    def set_lang(self, lang):
        if lang in _LANG_IDX:
            self._s["ui_lang"] = lang
            self._save_settings()
        return True

    def _load_settings(self):
        try:
            with open(self._settings_file, encoding="utf-8") as f:
                self._s.update(json.load(f))
        except Exception:
            pass

    def _save_settings(self):
        try:
            with open(self._settings_file, "w", encoding="utf-8") as f:
                json.dump(self._s, f, ensure_ascii=False, indent=1)
        except Exception:
            pass

    def _emit(self, kind, **data):
        data["type"] = kind
        if self._window is None:
            return
        try:
            self._window.evaluate_js(
                "window.onPy && window.onPy(%s)" % json.dumps(data, ensure_ascii=False))
        except Exception:
            pass

    # ---------- состояние / настройки
    def get_state(self):
        return {
            "settings": self._s,
            "installed": self.list_installed(),
            "piper_ok": PiperVoice is not None,
            "piper_error": PIPER_ERROR,
            "piper_version": piper_version() if PiperVoice else None,
            "app_version": APP_VERSION,
            "app_author": APP_AUTHOR,
            "app_license": APP_LICENSE,
        }

    def set_settings(self, patch):
        if isinstance(patch, dict):
            self._s.update({k: v for k, v in patch.items() if k in DEFAULTS})
            self._save_settings()
        return True

    def choose_folder(self, kind):
        if kind not in ("voices_dir", "output_dir"):
            return None
        try:
            import webview
            ftype = getattr(getattr(webview, "FileDialog", None), "FOLDER", None)
            if ftype is None:
                ftype = webview.FOLDER_DIALOG
            start = self._s.get(kind) or app_dir()
            res = self._window.create_file_dialog(
                ftype, directory=start if os.path.isdir(start) else app_dir())
        except Exception as exc:
            return {"error": str(exc)}
        if not res:
            return None
        path = res[0] if isinstance(res, (list, tuple)) else res
        self._s[kind] = path
        if kind == "voices_dir":
            self._voices.clear()
        self._save_settings()
        return path

    def open_folder(self, kind_or_path):
        path = self._s.get(kind_or_path, kind_or_path)
        try:
            os.makedirs(path, exist_ok=True)
            open_in_explorer(path)
            return True
        except Exception as exc:
            return {"error": str(exc)}

    # ---------- установленные голоса
    def list_installed(self):
        d = self._s["voices_dir"]
        res = []
        if not os.path.isdir(d):
            return res
        for f in sorted(os.listdir(d)):
            if not f.endswith(".onnx"):
                continue
            mp = os.path.join(d, f)
            cp = mp + ".json"
            if not os.path.exists(cp):
                continue
            key = f[:-5]
            try:
                with open(cp, encoding="utf-8") as fh:
                    cfg = json.load(fh)
            except Exception:
                cfg = {}
            spk_map = cfg.get("speaker_id_map") or {}
            n = int(cfg.get("num_speakers") or 1)
            if spk_map:
                speakers = [{"id": v, "name": k} for k, v in sorted(spk_map.items(), key=lambda kv: kv[1])]
            elif n > 1:
                speakers = [{"id": i, "name": str(i)} for i in range(n)]
            else:
                speakers = []
            lang = (cfg.get("language") or {})
            inf = cfg.get("inference") or {}
            res.append({
                "key": key,
                "lang": lang.get("code") or (cfg.get("espeak") or {}).get("voice", ""),
                "lang_name": lang.get("name_native") or "",
                "speakers": speakers,
                "size": os.path.getsize(mp),
                "defaults": {
                    "noise_scale": inf.get("noise_scale", 0.667),
                    "noise_w": inf.get("noise_w", 0.8),
                    "length_scale": inf.get("length_scale", 1.0),
                },
            })
        return res

    def delete_voice(self, key):
        d = self._s["voices_dir"]
        self._voices.pop(key, None)
        err = None
        for ext in (".onnx", ".onnx.json", ".MODEL_CARD.md"):
            p = os.path.join(d, key + ext)
            try:
                if os.path.exists(p):
                    os.remove(p)
            except Exception as exc:
                err = str(exc)
        return {"ok": err is None, "error": err, "installed": self.list_installed()}

    # ---------- каталог
    def load_catalog(self, force=False):
        cache = os.path.join(app_dir(), "voices_catalog.json")
        data, source, net_err = None, "", None
        fresh = os.path.exists(cache) and time.time() - os.path.getmtime(cache) < CATALOG_MAX_AGE
        if force or not fresh:
            try:
                req = urllib.request.Request(HF_MAIN + "voices.json", headers=HTTP_HEADERS)
                with urllib.request.urlopen(req, timeout=20) as r:
                    data = json.loads(r.read().decode("utf-8"))
                with open(cache, "w", encoding="utf-8") as f:
                    json.dump(data, f, ensure_ascii=False)
                source = "интернет"
            except Exception as exc:
                net_err = str(exc)
        if data is None and os.path.exists(cache):
            try:
                with open(cache, encoding="utf-8") as f:
                    data = json.load(f)
                source = "кэш"
            except Exception:
                data = None
        if data is None:
            try:
                with open(res_path("voices.json"), encoding="utf-8") as f:
                    data = json.load(f)
                source = "встроенный список (старый)"
            except Exception as exc:
                return {"ok": False, "error": self._t("no_catalog", e=net_err or exc)}

        entries = []
        for key, v in data.items():
            lang = v.get("language") or {}
            files = {p: m for p, m in (v.get("files") or {}).items()
                     if p.endswith(".onnx") or p.endswith(".onnx.json")}
            if not any(p.endswith(".onnx") for p in files):
                continue
            card = next((p for p in (v.get("files") or {}) if p.endswith("MODEL_CARD")), "")
            fam, code = lang.get("family", ""), lang.get("code", "")
            name, quality = v.get("name", ""), v.get("quality", "")
            e = {
                "key": key,
                "name": name,
                "quality": quality,
                "code": code,
                "lang_en": lang.get("name_english", ""),
                "lang_native": lang.get("name_native", ""),
                "country": lang.get("country_english", ""),
                "speakers": int(v.get("num_speakers") or 1),
                "size": sum(int(m.get("size_bytes") or 0) for m in files.values()),
                "files": list(files),
                "card": card,
                "page": "https://huggingface.co/rhasspy/piper-voices/tree/main/" + os.path.dirname(card or next(iter(files))),
                "sample": f"{SAMPLES}{fam}/{code}/{name}/{quality}/speaker_0.mp3",
            }
            entries.append(e)
            self._catalog[key] = e
        qorder = {"x_low": 0, "low": 1, "medium": 2, "high": 3}
        entries.sort(key=lambda e: (e["lang_en"], e["code"], e["name"], qorder.get(e["quality"], 9)))
        return {"ok": True, "source": source, "net_error": net_err, "voices": entries}

    # ---------- лицензии
    def get_model_card(self, key):
        """Карточка модели (MODEL_CARD) — там указан датасет и его лицензия."""
        e = self._catalog.get(key)
        cache_dir = os.path.join(app_dir(), "cards")
        cache = os.path.join(cache_dir, key + ".md")
        local = os.path.join(self._s["voices_dir"], key + ".MODEL_CARD.md")
        page = e["page"] if e else ""
        text, err = None, None
        for p in (local, cache):
            if os.path.exists(p):
                with open(p, encoding="utf-8", errors="replace") as f:
                    text = f.read()
                break
        if text is None and e and e.get("card"):
            try:
                req = urllib.request.Request(HF_MAIN + urllib.parse.quote(e["card"]) + "?download=true",
                                             headers=HTTP_HEADERS)
                with urllib.request.urlopen(req, timeout=15) as r:
                    text = r.read().decode("utf-8", "replace")
                os.makedirs(cache_dir, exist_ok=True)
                with open(cache, "w", encoding="utf-8") as f:
                    f.write(text)
            except Exception as exc:
                err = str(exc)
        licenses = []
        if text:
            for line in text.splitlines():
                if re.search(r"licen[sc]e", line, re.I):
                    licenses.append(re.sub(r"^[\s*#-]+", "", line).strip())
        return {"ok": text is not None, "text": text or "", "licenses": licenses,
                "error": err, "page": page}

    def get_license_text(self):
        try:
            with open(res_path("LICENSE"), encoding="utf-8") as f:
                return f.read()
        except Exception:
            return self._t("no_license")

    def open_url(self, url):
        if not str(url).startswith(("https://", "http://")):
            return False
        import webbrowser
        webbrowser.open(url)
        return True

    # ---------- буфер обмена / файлы
    def clipboard_get(self):
        if sys.platform.startswith("win"):
            try:
                return _win_clip_get()
            except Exception:
                return None
        return None

    def clipboard_set(self, text):
        if sys.platform.startswith("win"):
            try:
                return _win_clip_set(str(text))
            except Exception:
                return False
        return False

    def open_text_file(self):
        try:
            import webview
            ftype = getattr(getattr(webview, "FileDialog", None), "OPEN", None)
            if ftype is None:
                ftype = webview.OPEN_DIALOG
            res = self._window.create_file_dialog(
                ftype, file_types=(self._t("ft_text"), self._t("ft_all")))
            if not res:
                return None
            path = res[0] if isinstance(res, (list, tuple)) else res
            return {"ok": True, "text": read_text_file(path), "name": os.path.basename(path)}
        except Exception as exc:
            return {"ok": False, "error": str(exc)}

    # ---------- скачивание
    def download_voice(self, key):
        e = self._catalog.get(key)
        if not e:
            return {"ok": False, "error": self._t("voice_not_in_catalog")}
        if key in self._downloads:
            return {"ok": False, "error": self._t("already_dl")}
        self._downloads.add(key)
        threading.Thread(target=self._download_worker, args=(e,), daemon=True).start()
        return {"ok": True}

    def cancel_download(self, key):
        self._cancel_dl.add(key)
        return True

    def _download_worker(self, e):
        key = e["key"]
        d = self._s["voices_dir"]
        tmp = None
        try:
            os.makedirs(d, exist_ok=True)
            files = sorted(e["files"], key=lambda p: not p.endswith(".json"))  # json первым
            total, done, last = e["size"], 0, 0.0
            for p in files:
                url = HF_MAIN + urllib.parse.quote(p) + "?download=true"
                dest = os.path.join(d, os.path.basename(p))
                tmp = dest + ".part"
                req = urllib.request.Request(url, headers=HTTP_HEADERS)
                with urllib.request.urlopen(req, timeout=30) as r, open(tmp, "wb") as f:
                    if not e["size"]:
                        total += int(r.headers.get("Content-Length") or 0)
                    while True:
                        if key in self._cancel_dl:
                            raise RuntimeError(self._t("cancelled"))
                        chunk = r.read(256 * 1024)
                        if not chunk:
                            break
                        f.write(chunk)
                        done += len(chunk)
                        now = time.time()
                        if now - last > 0.15:
                            last = now
                            self._emit("dl_progress", key=key, done=done, total=total)
                os.replace(tmp, dest)
                tmp = None
            try:  # сохранить карточку с лицензией рядом с голосом
                card = self.get_model_card(key)
                if card["ok"]:
                    with open(os.path.join(d, key + ".MODEL_CARD.md"), "w", encoding="utf-8") as f:
                        f.write(card["text"])
            except Exception:
                pass
            self._emit("dl_done", key=key, ok=True, installed=self.list_installed())
        except Exception as exc:
            if tmp and os.path.exists(tmp):
                try:
                    os.remove(tmp)
                except Exception:
                    pass
            self._emit("dl_done", key=key, ok=False, error=str(exc))
        finally:
            self._downloads.discard(key)
            self._cancel_dl.discard(key)

    # ---------- синтез
    def _get_voice(self, key):
        with self._voice_lock:
            if key in self._voices:
                return self._voices[key]
            mp = os.path.join(self._s["voices_dir"], key + ".onnx")
            if not os.path.exists(mp):
                raise FileNotFoundError(self._t("voice_missing", k=key))
            kwargs = {"config_path": mp + ".json"}
            if getattr(sys, "frozen", False):
                esp = res_path("piper", "espeak-ng-data")
                if os.path.isdir(esp) and "espeak_data_dir" in inspect.signature(PiperVoice.load).parameters:
                    kwargs["espeak_data_dir"] = esp
            v = PiperVoice.load(mp, **kwargs)
            self._voices[key] = v
            return v

    def _synth_to_file(self, voice, text, path, p):
        nspk = int(getattr(voice.config, "num_speakers", 1) or 1)
        spk = p.get("speaker")
        spk = int(spk) if (nspk > 1 and spk not in (None, "")) else None
        length_scale = 1.0 / max(0.1, float(p.get("speed", 1.0)))
        fx = None
        try:
            import effects as fx
        except Exception:
            fx = None
        if fx is not None and fx.is_active(p):
            # тон поднимается пересэмплированием, которое укорачивает звук,
            # поэтому заранее синтезируем медленнее на тот же коэффициент
            length_scale *= fx.pitch_factor(p)
        else:
            fx = None
        noise_scale = float(p.get("noise_scale", 0.667))
        noise_w = float(p.get("noise_w", 0.8))
        volume = float(p.get("volume", 1.0))
        with wave.open(path, "wb") as w:
            if SynthesisConfig is not None and hasattr(voice, "synthesize_wav"):
                fields = {f.name for f in dataclasses.fields(SynthesisConfig)}
                cfg = {"speaker_id": spk, "length_scale": length_scale, "noise_scale": noise_scale}
                if "noise_w_scale" in fields:
                    cfg["noise_w_scale"] = noise_w
                elif "noise_w" in fields:
                    cfg["noise_w"] = noise_w
                if "volume" in fields:
                    cfg["volume"] = volume
                voice.synthesize_wav(text, w, syn_config=SynthesisConfig(
                    **{k: v for k, v in cfg.items() if k in fields}))
            else:  # piper-tts 1.2.x
                voice.synthesize(text, w, speaker_id=spk, length_scale=length_scale,
                                 noise_scale=noise_scale, noise_w=noise_w)
        if fx is not None:
            fx.process_file(path, p)

    def preview(self, text, params):
        """Озвучить одну фразу во временный файл и вернуть её как data-URL."""
        if PiperVoice is None:
            return {"ok": False, "error": self._t("no_piper", e=PIPER_ERROR)}
        text = (text or "").strip()
        if not text:
            return {"ok": False, "error": self._t("empty")}
        try:
            voice = self._get_voice(params.get("voice"))
            fd, tmp = tempfile.mkstemp(suffix=".wav")
            os.close(fd)
            self._synth_to_file(voice, text, tmp, params)
            with open(tmp, "rb") as f:
                b = f.read()
            os.remove(tmp)
            return {"ok": True, "audio": "data:audio/wav;base64," + base64.b64encode(b).decode()}
        except Exception as exc:
            return {"ok": False, "error": f"{type(exc).__name__}: {exc}"}

    def get_audio(self, path):
        try:
            with open(path, "rb") as f:
                return "data:audio/wav;base64," + base64.b64encode(f.read()).decode()
        except Exception:
            return None

    def synthesize(self, job):
        if PiperVoice is None:
            return {"ok": False, "error": self._t("no_piper", e=PIPER_ERROR)}
        if self._busy:
            return {"ok": False, "error": self._t("busy")}
        if not job.get("voice"):
            return {"ok": False, "error": self._t("no_voice")}
        self._busy = True
        self._cancel = False
        threading.Thread(target=self._synth_worker, args=(job,), daemon=True).start()
        return {"ok": True}

    def cancel(self):
        self._cancel = True
        return True

    def _file_base(self, idx, width, item, job):
        """Заданное имя используется как есть; номер добавляется только к автоматическим."""
        latin = bool(job.get("latin"))
        name = (item.get("name") or "").strip()
        if name.lower().endswith(".wav"):
            name = name[:-4]
        base = safe_name(name, latin, 120)
        if base:
            return base
        words = (item.get("text") or "").split()[:5]
        base = safe_name(" ".join(words), latin, 32) or "fraza"
        if job.get("numbering", True):
            base = f"{idx:0{width}d}_{base}"
        return base

    def _synth_worker(self, job):
        made, errors = [], 0
        out_dir = job.get("output_dir") or self._s["output_dir"]
        items = job.get("items") or []
        try:
            os.makedirs(out_dir, exist_ok=True)
            self._emit("synth_status", text=self._t("loading_voice"))
            voice = self._get_voice(job["voice"])
            width = max(2, len(str(len(items))))
            used = set()
            for i, it in enumerate(items, 1):
                if self._cancel:
                    break
                text = (it.get("text") or "").strip()
                if not text:
                    self._emit("item", id=it.get("id"), status="skip")
                    continue
                base = self._file_base(i, width, it, job)
                name, n = base, 2
                while name.lower() in used:
                    name = f"{base}_{n}"
                    n += 1
                used.add(name.lower())
                path = os.path.join(out_dir, name + ".wav")
                self._emit("item", id=it.get("id"), status="work")
                self._emit("synth_status", text=self._t("progress", i=i, n=len(items)))
                try:
                    self._synth_to_file(voice, text, path, job)
                    made.append((path, name, text))
                    self._emit("item", id=it.get("id"), status="done", path=path,
                               file=name + ".wav", dur=round(wav_duration(path), 2))
                except Exception as exc:
                    errors += 1
                    self._emit("item", id=it.get("id"), status="error", error=str(exc))
                self._emit("progress", done=i, total=len(items))

            merged = None
            if made:
                latin = bool(job.get("latin"))
                names = _FILES_LATIN if latin else _FILES.get(self._s.get("ui_lang") or "ru", _FILES_LATIN)
                lst = os.path.join(out_dir, names[0])
                with open(lst, "w", encoding="utf-8") as f:
                    for _, name, text in made:
                        f.write(f"{name}.wav\t{text}\n")
                if job.get("merge") and not self._cancel:
                    merged = os.path.join(out_dir, names[1])
                    merge_wavs([m[0] for m in made], merged, int(job.get("pause_ms", 400)))
            self._emit("synth_done", ok=True, count=len(made), errors=errors,
                       cancelled=self._cancel, out_dir=out_dir, merged=merged)
        except Exception as exc:
            self._emit("synth_done", ok=False, error=f"{type(exc).__name__}: {exc}")
        finally:
            self._busy = False


def set_app_id():
    """Своя иконка в панели задач даже при запуске через python.exe."""
    if sys.platform.startswith("win"):
        try:
            import ctypes
            ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(APP_ID)
        except Exception:
            pass


def set_window_icon(window, title):
    """Поставить иконку окну (заголовок + панель задач) через WinAPI."""
    if not sys.platform.startswith("win"):
        return
    ico = res_path("PiperStudio.ico")
    if not os.path.exists(ico):
        return
    try:
        import ctypes
        u = ctypes.windll.user32
        u.FindWindowW.restype = ctypes.c_void_p
        u.FindWindowW.argtypes = [ctypes.c_wchar_p, ctypes.c_wchar_p]
        u.LoadImageW.restype = ctypes.c_void_p
        u.LoadImageW.argtypes = [ctypes.c_void_p, ctypes.c_wchar_p, ctypes.c_uint,
                                 ctypes.c_int, ctypes.c_int, ctypes.c_uint]
        u.SendMessageW.argtypes = [ctypes.c_void_p, ctypes.c_uint, ctypes.c_void_p, ctypes.c_void_p]
        hwnd = None
        for _ in range(30):
            hwnd = u.FindWindowW(None, title)
            if hwnd:
                break
            time.sleep(0.1)
        if not hwnd:
            try:
                hwnd = int(window.native.Handle.ToInt64())
            except Exception:
                return
        IMAGE_ICON, LR_LOADFROMFILE, WM_SETICON = 1, 0x10, 0x80
        big = u.LoadImageW(None, ico, IMAGE_ICON, u.GetSystemMetrics(11), u.GetSystemMetrics(12), LR_LOADFROMFILE)
        small = u.LoadImageW(None, ico, IMAGE_ICON, u.GetSystemMetrics(49), u.GetSystemMetrics(50), LR_LOADFROMFILE)
        if big:
            u.SendMessageW(hwnd, WM_SETICON, 1, big)
        if small:
            u.SendMessageW(hwnd, WM_SETICON, 0, small)
    except Exception:
        pass


def main():
    import webview
    set_app_id()
    api = Api()
    title = APP_NAME
    # размер окна — по экрану, чтобы не вылезало за края
    width, height = 1180, 740
    try:
        sc = webview.screens[0]
        width = int(min(1240, sc.width * 0.88))
        height = int(min(800, sc.height * 0.82))
    except Exception:
        pass
    window = webview.create_window(
        title,
        url=res_path("web", "index.html"),
        js_api=api,
        width=width, height=height, min_size=(900, 540),
        background_color="#0e1116",
    )
    api._window = window
    window.events.shown += lambda *a: threading.Thread(
        target=set_window_icon, args=(window, title), daemon=True).start()
    webview.start(debug=bool(os.environ.get("PIPER_STUDIO_DEBUG")))


if __name__ == "__main__":
    main()
