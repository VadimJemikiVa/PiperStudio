# -*- coding: utf-8 -*-
"""
Эффекты голоса для Piper Studio (только numpy).

Высота тона меняется без изменения скорости: Piper синтезирует речь с
поправкой length_scale, а затем звук пересэмплируется (FFT) обратно к
нужной длительности — получается чистый сдвиг тона без «бульканья».
"""
import wave

import numpy as np

EFFECTS = ("none", "radio", "phone", "robot", "megaphone", "oldradio")


def is_active(p):
    return bool(
        abs(float(p.get("fx_pitch", 0) or 0)) > 1e-3
        or (p.get("fx_effect", "none") not in ("", "none") and float(p.get("fx_amount", 0) or 0) > 0)
        or float(p.get("fx_reverb", 0) or 0) > 0
        or float(p.get("fx_echo", 0) or 0) > 0
    )


def pitch_factor(p):
    """Во сколько раз поднять тон (1.0 — без изменений)."""
    return 2.0 ** (float(p.get("fx_pitch", 0) or 0) / 12.0)


# ---------------------------------------------------------------- wav io
def read_wav(path):
    with wave.open(path, "rb") as w:
        sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(w.getnframes())
    if sw != 2:
        raise ValueError("Поддерживается только 16-битный WAV")
    x = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    return x, sr


def write_wav(path, x, sr):
    y = np.clip(x, -1.0, 1.0)
    data = (y * 32767.0).astype("<i2").tobytes()
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(data)


# ---------------------------------------------------------------- dsp
def resample(x, n_out):
    n_in = len(x)
    if n_out == n_in or n_in < 2:
        return x
    X = np.fft.rfft(x)
    m = n_out // 2 + 1
    Y = np.zeros(m, dtype=complex)
    k = min(m, len(X))
    Y[:k] = X[:k]
    return np.fft.irfft(Y, n_out) * (n_out / n_in)


def bandpass(x, sr, lo, hi, soft=0.25):
    """Полосовой фильтр через FFT с мягкими краями (soft — доля октавы)."""
    n = len(x)
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(n, 1.0 / sr)
    f = np.maximum(f, 1e-3)
    g = np.ones_like(f)
    if lo > 0:
        g *= 1.0 / (1.0 + (lo / f) ** (4 / max(soft, 0.05)))
    if hi < sr / 2:
        g *= 1.0 / (1.0 + (f / hi) ** (4 / max(soft, 0.05)))
    return np.fft.irfft(X * g, n)


def lowpass(x, sr, hi):
    return bandpass(x, sr, 0, hi)


def comb(x, d, g):
    """y[n] = x[n] + g*y[n-d] — считается блоками, быстро."""
    y = x.copy()
    if d < 1:
        return y
    for s in range(d, len(y), d):
        e = min(s + d, len(y))
        y[s:e] += g * y[s - d:e - d]
    return y


def allpass(x, d, g):
    """y[n] = -g*x[n] + x[n-d] + g*y[n-d]"""
    y = -g * x
    y[d:] += x[:-d]
    for s in range(d, len(y), d):
        e = min(s + d, len(y))
        y[s:e] += g * y[s - d:e - d]
    return y


def soft_clip(x, drive):
    k = 1.0 + drive
    return np.tanh(x * k) / np.tanh(k)


def reverb(x, sr, amount, room):
    """Реверберация Шрёдера: 4 гребёнки + 2 фазовращателя. room 0..1 — размер помещения."""
    size = 0.6 + 1.6 * room
    decay = 0.70 + 0.27 * room
    tail = int(sr * (0.4 + 2.6 * room))
    xp = np.concatenate([x, np.zeros(tail)])
    wet = np.zeros_like(xp)
    for ms in (29.7, 37.1, 41.1, 43.7):
        wet += comb(xp, int(sr * ms * size / 1000.0), decay)
    wet /= 4.0
    for ms, g in ((5.0, 0.7), (1.7, 0.7)):
        wet = allpass(wet, max(1, int(sr * ms / 1000.0)), g)
    wet = lowpass(wet, sr, 7000 - 3500 * room)  # большие помещения «глуше»
    peak_x = np.max(np.abs(x)) + 1e-9
    wet *= peak_x / (np.max(np.abs(wet)) + 1e-9)
    return xp * (1.0 - 0.35 * amount) + wet * amount * 0.9


def echo(x, sr, amount, delay_ms):
    d = max(1, int(sr * delay_ms / 1000.0))
    fb = 0.25 + 0.45 * amount
    repeats = int(np.log(0.01) / np.log(fb)) + 1
    xp = np.concatenate([x, np.zeros(d * repeats)])
    wet = comb(xp, d, fb) - xp           # только отражения
    return xp + wet * (0.35 + 0.5 * amount)


def character(x, sr, kind, a):
    if kind in ("", "none") or a <= 0:
        return x
    t = np.arange(len(x)) / sr
    rng = np.random.default_rng(7)
    if kind == "radio":
        y = bandpass(x, sr, 450, 2800)
        y = soft_clip(y * 2.5, 4 * a)
        y += rng.normal(0, 0.012 * a, len(y))           # шипение эфира
    elif kind == "phone":
        y = bandpass(x, sr, 320, 3300, 0.15)
        y = soft_clip(y * 1.8, 1.5 * a)
    elif kind == "robot":
        ring = x * np.sin(2 * np.pi * 52.0 * t)
        metal = comb(x, int(sr * 0.0062), 0.55)
        y = 0.55 * ring + 0.45 * metal / (np.max(np.abs(metal)) + 1e-9) * np.max(np.abs(x))
    elif kind == "megaphone":
        y = bandpass(x, sr, 650, 3800, 0.2)
        y = soft_clip(y * 3.0, 6 * a)
        y = y + 0.25 * comb(y, int(sr * 0.012), 0.3) - 0.25 * y
    elif kind == "oldradio":
        y = bandpass(x, sr, 250, 2400, 0.3)
        y = soft_clip(y * 2.0, 2 * a)
        crackle = (rng.random(len(y)) < 0.0015 * a) * rng.normal(0, 0.25, len(y))
        hum = 0.006 * a * np.sin(2 * np.pi * 50 * t)
        y = y + rng.normal(0, 0.006 * a, len(y)) + crackle + hum
    else:
        return x
    # выровнять громкость и смешать с оригиналом
    y *= (np.max(np.abs(x)) + 1e-9) / (np.max(np.abs(y)) + 1e-9)
    return x * (1.0 - a) + y * a


def process_file(path, p):
    """Обработать WAV на месте по параметрам fx_* из словаря p."""
    if not is_active(p):
        return
    x, sr = read_wav(path)
    if len(x) == 0:
        return
    peak0 = max(np.max(np.abs(x)), 0.2)

    r = pitch_factor(p)
    if abs(r - 1.0) > 1e-4:
        x = resample(x, max(2, int(round(len(x) / r))))

    x = character(x, sr, p.get("fx_effect", "none"), float(p.get("fx_amount", 0) or 0) / 100.0)

    e = float(p.get("fx_echo", 0) or 0) / 100.0
    if e > 0:
        x = echo(x, sr, e, float(p.get("fx_echo_ms", 250) or 250))

    rv = float(p.get("fx_reverb", 0) or 0) / 100.0
    if rv > 0:
        x = reverb(x, sr, rv, float(p.get("fx_room", 50) or 50) / 100.0)

    # срезать хвост тишины и нормализовать к исходной громкости
    nz = np.nonzero(np.abs(x) > 1e-4)[0]
    if len(nz):
        x = x[: nz[-1] + int(sr * 0.05)]
    pk = np.max(np.abs(x)) + 1e-9
    x *= min(peak0, 0.97) / pk
    write_wav(path, x, sr)
