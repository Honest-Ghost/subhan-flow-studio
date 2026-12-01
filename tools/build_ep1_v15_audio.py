r"""EP1 v2, part 2: sound. Reads EP1_CUT/_v2/timeline.json + picture.mp4 and builds, entirely with local synthesis (numpy/scipy):
  stems/  dialogue.wav (the clips' own audio, level-matched, L/J overlaps), ambience.wav (scene beds with bridges), foley_fx.wav,
          music.wav (synthesized score, unducked)  ->  mix (music/ambience ducked under speech), final loudnorm -16 LUFS, muxed to EP1_v2.mp4.
No downloads, no sampled sounds. The score is a synthetic placeholder (piano-like, pad, drone, heartbeat); the user can replace stems/music.wav.
Run: python -X utf8 tools/build_ep1_v2_audio.py"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy import signal

SR = 48000
R = Path(__file__).resolve().parent.parent / "renders/S01E01"
import os
VER = os.environ.get("EPVER", "v2")
W = R / f"EP1_CUT/_{VER}"
STEMS = R / ("EP1_CUT/stems" if VER == "v2" else f"EP1_CUT/stems_{VER}")
STEMS.mkdir(parents=True, exist_ok=True)
TL = json.loads((W / "timeline.json").read_text(encoding="utf-8"))
TOTAL = TL["total"]
N = int((TOTAL + 2.0) * SR)
rng = np.random.default_rng(11)
CLIP = {c["shot"]: c for c in TL["clips"]}


def db(x):
    return 10 ** (x / 20.0)


def Z():
    return np.zeros((N, 2), np.float32)


dlg, amb, fx, mus = Z(), Z(), Z(), Z()
dlg_delta = Z()


def put(buf, sig, t, gain_db=0.0, pan=0.0):
    sig = np.asarray(sig, np.float32)
    if sig.ndim == 1:
        l = np.cos((pan + 1) * np.pi / 4)
        r = np.sin((pan + 1) * np.pi / 4)
        sig = np.stack([sig * l * 1.414, sig * r * 1.414], 1)
    i = int(round(t * SR))
    if i < 0:
        sig = sig[-i:]
        i = 0
    n = min(len(sig), N - i)
    if n > 0:
        buf[i:i + n] += sig[:n] * db(gain_db)


def fade(x, fi=0.0, fo=0.0):
    x = x.copy()
    n = len(x)
    a, b = int(fi * SR), int(fo * SR)
    if a > 0:
        a = min(a, n)
        x[:a] *= (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, a)))[:, None] if x.ndim == 2 else (0.5 - 0.5 * np.cos(np.linspace(0, np.pi, a)))
    if b > 0:
        b = min(b, n)
        w = (0.5 + 0.5 * np.cos(np.linspace(0, np.pi, b)))
        x[-b:] *= w[:, None] if x.ndim == 2 else w
    return x


def tt(d):
    return np.arange(int(d * SR)) / SR


def white(n):
    return rng.standard_normal(n).astype(np.float32)


def brown(n):
    y = signal.lfilter([1], [1, -0.997], white(n))
    return (y / (np.abs(y).max() + 1e-9)).astype(np.float32)


def pink(n):
    b = [0.049922035, -0.095993537, 0.050612699, -0.004408786]
    a = [1, -2.494956002, 2.017265875, -0.522189400]
    y = signal.lfilter(b, a, white(n))
    return (y / (np.abs(y).max() + 1e-9)).astype(np.float32)


def bp(x, lo, hi, order=2):
    sos = signal.butter(order, [lo, hi], btype="band", fs=SR, output="sos")
    return signal.sosfilt(sos, x).astype(np.float32)


def lp(x, fc, order=2):
    return signal.sosfilt(signal.butter(order, fc, btype="low", fs=SR, output="sos"), x).astype(np.float32)


def hp(x, fc, order=2):
    return signal.sosfilt(signal.butter(order, fc, btype="high", fs=SR, output="sos"), x).astype(np.float32)


def smooth_rand(n, rate_hz):
    x = lp(white(n), rate_hz, 1)
    x = (x - x.min()) / (x.max() - x.min() + 1e-9)
    return x.astype(np.float32)


def norm(x, peak=0.5):
    return (x / (np.abs(x).max() + 1e-9) * peak).astype(np.float32)


# ------------------------------------------------ dialogue bus (the clips' own audio)
def decode(f):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()


def lufs(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else -70.0


speech_mask = np.zeros(N // 480 + 2, np.float32)  # 100 Hz mask
for c in TL["clips"]:
    if c["card"]:
        continue
    L = lufs(c["file"])
    tgt = -16.0 if c["speech"] else -29.0
    gain = max(-14.0, min(12.0, tgt - L)) if L > -60 else 0.0
    a = decode(c["file"])
    _win = dict((k, tuple(map(float, v.split("-")))) for k, v in (x.split(":") for x in os.environ.get("AUDIO_WIN", "").split(",") if x)).get(c["shot"])
    if _win:
        _m = np.zeros(len(a), np.float32); _i0, _i1 = int(_win[0] * SR), int(_win[1] * SR); _m[_i0:_i1] = 1.0
        _k = np.hanning(int(0.03 * SR) * 2 + 1).astype(np.float32); _m = np.convolve(_m, _k / _k.sum(), mode="same")
        a = a * (_m[:, None] if a.ndim == 2 else _m)
    keep = int((c["out"] + (0.12 if c["speech"] else 0.3)) * SR)
    a = a[:keep] * db(gain)
    pk = float(np.abs(a).max())
    if pk > 0.89:  # keep headroom: lower this clip rather than clip it
        a = a * (0.89 / pk)
        gain += 20 * np.log10(0.89 / pk)
    a = fade(a, 0.006, 0.12 if c["speech"] else 0.3)
    _bp = dict((k.split(":")[0], tuple(map(float, k.split(":")[1].split("-")))) for k in os.environ.get("BEEP", "").split(",") if k).get(c["shot"])
    if _bp:  # censor beep (user 2026-11-25): replace [t0,t1] of this clip's dialogue by a 1 kHz tone at the dialogue loudness, 5 ms fades; keep an unbeeped copy
        _i0, _i1 = int(_bp[0] * SR), int(_bp[1] * SR)
        _seg = a[int(0.1 * SR):int(min(len(a), 2.9 * SR))]
        _rms = float(np.sqrt(np.mean(_seg ** 2)))
        _t = np.arange(_i1 - _i0) / SR
        _pk = float(np.percentile(np.abs(_seg), 99.5))
        _tone = (np.sin(2 * np.pi * 1000 * _t) * min(0.88, _pk * float(os.environ.get('BEEP_GAIN', '1.5')))).astype(np.float32)
        _f = int(0.005 * SR); _tone[:_f] *= np.linspace(0, 1, _f); _tone[-_f:] *= np.linspace(1, 0, _f)
        a_orig = a.copy()
        a = a.copy(); a[_i0:_i1] = _tone[:, None] if a.ndim == 2 else _tone
        put(dlg_delta, a_orig - a, c["A"])
        print("BEEP", c["shot"], "clip", _bp, "timeline", round(c["A"] + _bp[0], 3), round(c["A"] + _bp[1], 3), flush=True)
    put(dlg, a, c["A"])
    print("dlg", c["key"], "gain", round(gain, 1), flush=True)
    if c["speech"]:
        for s0, s1 in c["speech_win"]:
            if s0 >= c["out"]:
                continue
            i0 = int((c["A"] + s0 - 0.12) * 100)
            i1 = int((c["A"] + min(s1, c["out"]) + 0.35) * 100)
            speech_mask[max(i0, 0):i1] = 1.0
# duck curve: attack 0.12 s, release 0.7 s
sm = np.zeros_like(speech_mask)
v = 0.0
for i, m in enumerate(speech_mask):
    v = v + (m - v) * (0.20 if m > v else 0.014)
    sm[i] = v
duck100 = sm
duck_t = np.arange(len(duck100)) / 100.0


def duck_curve(depth_db):
    g = 1.0 - duck100 * (1.0 - db(-abs(depth_db)))
    return np.interp(np.arange(N) / SR, duck_t, g).astype(np.float32)


# ------------------------------------------------ ambience beds
def bed(kind, d):
    n = int(d * SR)
    t = tt(d)[:n]
    y = np.zeros(n, np.float32)

    def add(x, g):
        nonlocal y
        y = y + x[:n] * db(g)

    def ticks(period, g, f0=2400, f1=1500):
        out = np.zeros(n, np.float32)
        k = 0
        while k * period < d:
            i = int(k * period * SR)
            m = int(0.012 * SR)
            click = bp(white(m + 2000), f0 if k % 2 == 0 else f1, f0 * 1.9 if k % 2 == 0 else f1 * 1.9)[:m] * np.exp(-np.arange(m) / (0.003 * SR))
            out[i:i + m] += click[: max(0, min(m, n - i))] if i < n else 0
            k += 1
        return out

    if kind == "cold_open":
        add(lp(brown(n), 300), -2); add(0.5 * np.sin(2 * np.pi * 100 * t) + 0.2 * np.sin(2 * np.pi * 200 * t), -10)
        y *= db(-38); y += ticks(1.0, -36) * 0.9
    elif kind == "lab":
        fan = bp(pink(n), 180, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 1.25 * t))
        add(fan, 0); y *= db(-39)
        y += (0.4 * np.sin(2 * np.pi * 120 * t)) * db(-50)
        y += bp(pink(n), 2500, 6500) * smooth_rand(n, 3) * db(-46)
    elif kind == "canteen":
        m = bp(pink(n), 250, 2800) * (0.5 + 0.5 * smooth_rand(n, 1.8)) + 0.6 * bp(pink(n), 400, 1800) * smooth_rand(n, 0.9)
        y = norm(m, 0.5) * db(-30)
        cl = np.zeros(n, np.float32)
        for _ in range(int(d * 2.2)):
            i = int(rng.uniform(0, d - 0.1) * SR)
            m_ = int(0.02 * SR)
            cl[i:i + m_] += bp(white(m_ + 400), 3000, 8000)[:m_] * np.exp(-np.arange(m_) / (0.004 * SR)) * rng.uniform(0.3, 1.0)
        y += cl * db(-42)
    elif kind == "hall":
        y = lp(brown(n), 420) * db(-35)
        m = bp(pink(n), 300, 2200) * (0.5 + 0.5 * smooth_rand(n, 1.2))
        y += norm(m, 0.5) * db(-35)
    elif kind == "lane":
        y = lp(brown(n), 260) * (0.5 + 0.5 * smooth_rand(n, 0.15)) * db(-31)
        y += norm(bp(pink(n), 300, 2500) * smooth_rand(n, 1.5), 0.5) * db(-34)
        for _ in range(int(d / 1.4)):
            i = int(rng.uniform(0, max(d - 0.4, 0.1)) * SR)
            m_ = int(0.25 * SR)
            tt_ = np.arange(m_) / SR
            f = rng.uniform(400, 520) * (1 - 0.35 * tt_ / 0.25)
            horn = (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt_ * 6)).astype(np.float32)
            y[i:i + m_] += horn[: n - i][:m_] * db(-46) if i + m_ <= n else 0
    elif kind == "home":
        y = (0.4 * np.sin(2 * np.pi * 100 * t) + 0.15 * np.sin(2 * np.pi * 300 * t)) * db(-48)
        y = y + lp(brown(n), 250) * db(-46)
    elif kind == "office":
        y = (0.4 * np.sin(2 * np.pi * 100 * t)) * db(-46) + bp(pink(n), 150, 700) * db(-44) + bp(white(n), 5000, 9000) * smooth_rand(n, 0.7) * db(-60)
    elif kind == "roof_dusk":
        y = bp(pink(n), 150, 800) * (0.4 + 0.6 * smooth_rand(n, 0.25)) * db(-33) + lp(brown(n), 220) * db(-36)
        y += bp(pink(n), 500, 2500) * smooth_rand(n, 2) * db(-50)
    elif kind == "night_roof":
        y = bp(pink(n), 120, 700) * (0.3 + 0.7 * smooth_rand(n, 0.2)) * db(-31) + lp(brown(n), 200) * (0.5 + 0.5 * smooth_rand(n, 0.1)) * db(-33)
    elif kind == "dairy":
        y = norm(bp(pink(n), 280, 2400) * (0.5 + 0.5 * smooth_rand(n, 1.6)), 0.5) * db(-33)
        cl = np.zeros(n, np.float32)
        for _ in range(int(d * 0.8)):
            i = int(rng.uniform(0, d - 0.3) * SR)
            m_ = int(0.18 * SR)
            f0 = rng.uniform(1600, 3200)
            cl[i:i + m_] += (np.sin(2 * np.pi * f0 * np.arange(m_) / SR) * np.exp(-np.arange(m_) / (0.03 * SR))).astype(np.float32)[:m_] * 0.3
        y += cl * db(-44)
    elif kind == "room_day":
        y = (0.4 * np.sin(2 * np.pi * 100 * t)) * db(-50) + lp(brown(n), 300) * db(-44) + bp(pink(n), 500, 3000) * smooth_rand(n, 0.4) * db(-58)
    elif kind == "garden":
        y = bp(pink(n), 200, 900) * (0.4 + 0.6 * smooth_rand(n, 0.3)) * db(-40) + norm(bp(pink(n), 300, 2000) * smooth_rand(n, 2), 0.5) * db(-44)
        for _ in range(int(d * 1.1)):
            i = int(rng.uniform(0, d - 0.3) * SR)
            m_ = int(rng.uniform(0.06, 0.16) * SR)
            f0 = rng.uniform(3000, 5200)
            tt_ = np.arange(m_) / SR
            f = f0 * (1 + 0.25 * np.sin(2 * np.pi * rng.uniform(15, 30) * tt_))
            ch = (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(m_)).astype(np.float32)
            y[i:i + m_] += ch[: n - i][:m_] * db(-47) if i + m_ <= n else 0
    return y.astype(np.float32)


BED_PLAN = [("1X2", "1F", "cold_open"), ("2D", "2G", "lab"), ("3A2", "3D", "canteen"), ("3F", "3F", "home"),
            ("4A", "4G", "hall"), ("5A3", "5B1", "lane"), ("5C2", "5I3", "home"), 
            ("7C", "7E2", "roof_dusk"), ("8A", "8A", "home"), ("8C1R", "8L", "night_roof"), ("PK5", "9A", "dairy"),
            ("9C1", "9C5a", "room_day"), ("PK6", "SAD9", "garden"), ("12B", "12B", "home")]
for k0, k1, kind in BED_PLAN:
    a, b = CLIP[k0], CLIP[k1]
    t0 = a["P"] - 1.0
    t1 = b["P"] + b["pic_len"] + 0.9
    x = fade(bed(kind, t1 - t0), 1.0, 0.9)
    put(amb, x, t0)
    print("bed", kind, round(t0, 1), round(t1, 1), flush=True)


# ------------------------------------------------ foley / effects
def thump(d=0.35, f0=95, f1=42, g=1.0):
    t = tt(d)
    f = f1 + (f0 - f1) * np.exp(-t * 18)
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) * g).astype(np.float32)


def boom(d=3.0):
    t = tt(d)
    y = np.sin(2 * np.pi * 52 * t) * np.exp(-t * 1.5) + 0.5 * np.sin(2 * np.pi * 78 * t) * np.exp(-t * 2.2)
    y += lp(white(len(t)), 260) * np.exp(-t * 6) * 0.5
    return fade(y.astype(np.float32), 0.004, 0.6)


def riser(d=1.5):
    n = int(d * SR)
    y = hp(white(n), 900) * np.linspace(0, 1, n) ** 2.5
    return fade(y, 0.1, 0.05)


def palm_slap():
    """Synthetic palm-on-cheek slap: a sharp broadband crack plus a short low thump, ~0.18 s tail."""
    n = int(0.22 * SR); t = np.arange(n) / SR
    crack = bp(white(n), 900, 6500) * np.exp(-t * 55)
    crack[:int(0.0015 * SR)] *= np.linspace(0, 1, int(0.0015 * SR))
    body = np.sin(2 * np.pi * 140 * t) * np.exp(-t * 38) * 0.6
    y = (crack * 1.0 + body).astype(np.float32)
    return norm(y, 0.9)


def cough():
    r = []
    for dl, d_, lo, hi in [(0.0, 0.16, 250, 2800), (0.30, 0.26, 180, 2200)]:
        n = int(d_ * SR)
        x = bp(pink(n + 400), lo, hi)[:n] * np.hanning(n) ** 0.7
        r.append((dl, x))
    out = np.zeros(int(0.7 * SR), np.float32)
    for dl, x in r:
        i = int(dl * SR)
        out[i:i + len(x)] += x
    return norm(out, 0.5)


c = CLIP["1C"]
for k in range(7):  # bare feet on stairs
    s = 0.9 + k * 0.78
    x = thump(0.25, 160, 70, 1.0) + lp(white(int(0.25 * SR)), 400) * np.exp(-tt(0.25) * 30) * 0.4
    put(fx, x, c["P"] + s, -33 + rng.uniform(-2, 2), pan=-0.1)
for cc in TL["clips"]:
    if cc["card"]:
        put(fx, riser(1.4), cc["P"] - 1.4, -33)
        put(fx, boom(), cc["P"], -21)
for seg in TL["segments"]:
    if seg["type"] == "title":
        put(fx, riser(1.8), seg["start"] - 1.5, -31)
        put(fx, boom(4.0), seg["start"] + 0.2, -17)
        for k, m in enumerate([81, 85, 88]):
            n = int(2.5 * SR); t = tt(2.5)
            put(fx, (np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * t) * np.exp(-t * 2.0)).astype(np.float32), seg["start"] + 0.9 + k * 0.35, -33)
    if seg["type"] == "end":
        pass  # no end-card boom (v13)


# ------------------------------------------------ score (synthetic)
def mf(m):
    return 440.0 * 2 ** ((m - 69) / 12.0)


def piano(m, d, vel=0.5):
    t = tt(d)
    y = np.zeros_like(t)
    f0 = mf(m)
    for k, (a, dec) in enumerate([(1, 1.0), (0.55, 1.5), (0.32, 2.1), (0.2, 2.8), (0.11, 3.6), (0.06, 4.6)], 1):
        y += a * np.sin(2 * np.pi * f0 * k * (1 + 0.0003 * k * k) * t) * np.exp(-t * dec * (1.1 + f0 / 700))
    y *= np.minimum(1, t / 0.004)
    h = lp(white(len(t)), 3000) * np.exp(-t * 90) * 0.15
    y = (y + h) * vel
    return fade(y.astype(np.float32), 0, min(0.15, d / 2))


def pad(ms, d, bright=1100, fi=1.6, fo=2.2):
    t = tt(d)
    y = np.zeros_like(t)
    for m in ms:
        for dt in (-0.0035, 0.0, 0.0035):
            f = mf(m) * (1 + dt)
            y += signal.sawtooth(2 * np.pi * f * t + rng.uniform(0, 6)) * 0.33
    y = lp(y.astype(np.float32), bright, 2)
    y *= (0.85 + 0.15 * np.sin(2 * np.pi * 0.12 * t + rng.uniform(0, 6)))
    return fade(norm(y, 0.35), fi, fo)


def drone(m, d, fi=3.0, fo=2.0):
    t = tt(d)
    f = mf(m)
    y = np.sin(2 * np.pi * f * t) + 0.45 * np.sin(2 * np.pi * 2 * f * t) + 0.2 * np.sin(2 * np.pi * 3 * f * t)
    y *= 0.8 + 0.2 * np.sin(2 * np.pi * 0.11 * t)
    return fade(norm(y, 0.4), fi, fo)


def tanpura(m, d, g=0.9985):
    f = mf(m)
    Nn = int(SR / f)
    x = np.zeros(int(d * SR), np.float32)
    x[:Nn] = lp(white(Nn), 2500, 1)
    a = np.zeros(Nn + 2)
    a[0] = 1; a[Nn] = -g / 2; a[Nn + 1] = -g / 2
    y = signal.lfilter([1], a, x).astype(np.float32)
    return norm(fade(y, 0, 1.0), 0.5)


def heartbeat(t0, t1, bpm0, bpm1, g0, g1):
    t = t0
    while t < t1:
        p = (t - t0) / max(t1 - t0, 1e-6)
        bpm = bpm0 + (bpm1 - bpm0) * p
        gd = g0 + (g1 - g0) * p
        put(mus, thump(0.32, 85, 40), t, gd)
        put(mus, thump(0.28, 75, 38, 0.7), t + 0.27, gd - 3)
        t += 60.0 / bpm


def arp(chord, t0, beats, bpm, vel=0.28, g=0.0, pattern=(0, 2, 3, 1, 2, 3, 1, 2)):
    step = 60.0 / bpm / 2
    for b in range(int(beats * 2)):
        idx = pattern[b % len(pattern)]
        m = chord[idx % len(chord)] + (12 if idx >= len(chord) else 0)
        put(mus, piano(m, 2.2, vel * (1.0 if b % 4 == 0 else 0.8)), t0 + b * step, g, pan=((b % 3) - 1) * 0.25)


def phrase(notes, t0, bpm, vel=0.4, g=0.0, pan=0.0):
    sec = 60.0 / bpm
    for beat, m, d in notes:
        put(mus, piano(m, max(d * sec * 1.5, 1.5), vel), t0 + beat * sec, g, pan)


THEME_MAJ = [(0, 66, 1), (1, 69, 1), (2, 71, 1.5), (3.5, 69, .5), (4, 66, 1), (5, 64, 1), (6, 62, 2)]
THEME_MIN = [(0, 65, 1), (1, 69, 1), (2, 70, 1.5), (3.5, 69, .5), (4, 65, 1), (5, 64, 1), (6, 62, 2)]


def P(key, off=0.0):
    return CLIP[key]["P"] + off


def E(key):
    return CLIP[key]["P"] + CLIP[key]["pic_len"]


def sect(ms, t0, t1, **kw):
    put(mus, pad(ms, t1 - t0, **kw), t0, 0.0)


def seg_start(typ):
    return next(s["start"] for s in TL["segments"] if s["type"] == typ)


def progression(chords, t0, t1, bar, vel=0.26, g=0.0, with_pad=True, arpeggio=True, bpm=88, pad_bright=1000):
    t = t0
    i = 0
    while t < t1 - 0.5:
        ch = chords[i % len(chords)]
        d = min(bar, t1 - t)
        if with_pad:
            put(mus, pad(ch, d + 1.2, pad_bright, 1.2, 1.5), t, -6)
        if arpeggio:
            arp([c_ + 0 for c_ in ch], t, d * bpm / 60.0, bpm, vel, g)
        t += bar
        i += 1


# --- SC01 cold open
ttl = seg_start("title")
put(mus, drone(38, ttl - 0.5, 3, 1.8), 0, -20)
put(mus, drone(45, ttl - 0.5, 4, 1.8), 0, -26)
heartbeat(P("1A", 1.0), P("1E", 2.0), 52, 62, -30, -21)
for tn, m in [(3.0, 50), (9.0, 53), (14.5, 45), (19.5, 50)]:
    put(mus, piano(m, 4.0, 0.35), tn, -17)
phrase(THEME_MIN, P("1F", 0.8), 52, 0.32, -15)
put(mus, pad([50, 57, 62, 65], 6.0, 900, 1.5, 3.0), ttl - 0.8, -12)
# --- SC02/SC03 college (warm D major)
progression([[50, 57, 62, 66], [47, 54, 59, 62], [43, 55, 59, 62], [45, 57, 61, 64]], P("2D", -0.6), E("3F") + 0.8, 5.45, 0.30, -14)
phrase(THEME_MAJ, P("3B", 0.5), 66, 0.34, -13)
phrase(THEME_MAJ, P("3F", 0.4), 60, 0.36, -13)
# --- SC04 rope
sect([47, 54, 59, 62], P("4A", -0.4), P("4C", 2.0), bright=900)
t_a, t_b = P("4C", 0.5), E("4D") + 0.5
tt_ = t_a
while tt_ < t_b:
    p_ = (tt_ - t_a) / (t_b - t_a)
    put(mus, thump(0.22, 120, 60), tt_, -34 + 12 * p_)
    tt_ += 0.625 - 0.12 * p_
put(mus, pad([47, 54, 59, 66], 6.0, 1300, 1.8, 1.5), P("4D", 0.0), -9)
phrase(THEME_MAJ, P("4F1", 0.6), 62, 0.32, -14)
put(mus, pad([43, 50, 55, 62], 9.0, 1000, 0.8, 3.0), P("4G", 0.2), -9)
# --- SC05 neighbours: warm then menace
progression([[50, 57, 60, 64], [43, 55, 59, 62], [45, 57, 60, 64], [48, 55, 60, 64]], P("5A3", -0.5), P("PK3", -0.2), 6.3, 0.26, -15, bpm=76)
# --- SC07 ring (tender)
sect([47, 54, 59, 66], P("7C", -0.5), E("7E2") + 1.0, bright=1000)
phrase(THEME_MAJ, P("7C0", 0.3), 56, 0.38, -12)
put(mus, pad([62, 66, 69, 74], 8.0, 1400, 2.5, 2.5), P("7E2", 0.0), -10)
# --- SC08 parapet
put(mus, drone(38, E("8L") - P("8A") + 1.0, 3.0, 2.5), P("8A"), -21)
put(mus, drone(45, E("8K1R2") + 0.5 - P("8A"), 3.0, 0.6), P("8A"), -27)
heartbeat(P("8C1R", 0.3), P("8K1R2", -0.4), 62, 86, -30, -19)
for tn in (P("8C1R", 1.0), P("8F3", 2.0)):
    put(mus, piano(37, 5.0, 0.4), tn, -19)
put(mus, pad([38, 50, 53, 57], 7.0, 700, 2.5, 3.0), P("8K1R2", 3.8), -13)
phrase([(0, 50, 2), (3, 53, 2), (6, 50, 3)], P("8L", 1.0), 50, 0.3, -17)
# --- SC09 morning
put(mus, pad([43, 50, 55, 58], E("9C5a") - P("9C1", 0.5), 700, 2.0, 2.0), P("9C1", 0.5), -14)
phrase([(0, 65, 2), (3, 62, 3), (7, 63, 2), (10, 62, 4)], P("9C2", 0.5), 58, 0.28, -16)
# --- SC10 breakup: NO synthetic score under the dialogue (v12, user); the song enters after her last word
# --- SC11 finale
# --- end card
# end card: no synthetic pad (v13): the episode ends on the song

# reverb on the score
irn = int(2.6 * SR)
tir = np.arange(irn) / SR
ir = np.stack([white(irn) * np.exp(-tir * 6.9 / 2.6), white(irn) * np.exp(-tir * 6.9 / 2.6)], 1)
ir = np.stack([lp(ir[:, 0], 5500), lp(ir[:, 1], 5500)], 1)
ir *= 0.045
wet = signal.oaconvolve(mus, ir, mode="full", axes=0)[:N].astype(np.float32)
mus = mus * 0.8 + wet * 0.55

# level the score: RMS over its active parts to about -30 dBFS (it sits well under dialogue)
act = np.abs(mus).max(axis=1) > 1e-4
rms = float(np.sqrt(np.mean(mus[act] ** 2))) if act.any() else 1.0
mus *= db(-30) / max(rms, 1e-9)

# ------------------------------------------------ Rehan theme (user-supplied, 2026-11-21)
import soundfile as sf
RW = R / "EP1_CUT/_work/wicked_sunny_48k.wav"
if not RW.exists():
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(R.parent.parent / "assets/music/wicked_sunny.mp3"), "-ar", str(SR), "-ac", "2", str(RW)], check=True)
rt, _ = sf.read(str(RW), dtype="float32")
if rt.ndim == 1:
    rt = np.stack([rt, rt], 1)
rt = rt[int(0.15 * SR):]  # drop the very first ticks
def rehan_bus(t0, t1, fade_in=1.6, fade_out=2.2, xf=2.0):
    n = int((t1 - t0) * SR)
    out_ = np.zeros((n, 2), np.float32)
    L = len(rt); xn = int(xf * SR)
    pos = 0
    first = True
    while pos < n:
        seg = rt.copy()
        if not first:
            seg[:xn] *= np.linspace(0, 1, xn)[:, None]
        seg[-xn:] *= np.linspace(1, 0, xn)[:, None] if pos + L < n else 1.0
        m = min(len(seg), n - pos)
        out_[pos:pos + m] += seg[:m]
        pos += L - xn
        first = False
    fi, fo = int(fade_in * SR), int(fade_out * SR)
    out_[:fi] *= np.linspace(0, 1, fi)[:, None]
    out_[-fo:] *= np.linspace(1, 0, fo)[:, None]
    return out_
reh = Z()
# v13 (user): the theme plays ONLY while Rehan is on screen: PK3 (balcony, his face) and 5F..5I3 (cylinder to handshake); off during Daadi/Subhan/Samreen scenes
THEME_ON = [("PK3", "PK3"), ("5F", "5I3")]
_thl = []
for _a, _b in THEME_ON:
    _t0, _t1 = P(_a, 0.0), E(_b)
    _seg = rehan_bus(_t0, _t1 + 0.1, fade_in=0.4, fade_out=0.5, xf=1.0)
    put(reh, _seg, _t0, 0.0)
    _thl.append((_a, _b, round(_t0, 2), round(_t1, 2)))
print("THEME_ON", _thl, flush=True)
_act = np.abs(reh).max(axis=1) > 1e-4
_r = float(np.sqrt(np.mean(reh[_act] ** 2)))
reh *= db(-25) / max(_r, 1e-9)

# slap foley at contact (env SLAP="SHOT:seconds")
_sl = os.environ.get("SLAP")
if _sl:
    _k, _t = _sl.split(":"); put(fx, palm_slap(), CLIP[_k]["P"] + float(_t) - CLIP[_k]["pic_in"] + CLIP[_k]["lead"], -3)
# ------------------------------------------------ breakup song (user-supplied, 2026-11-24): from 10G to the end of the sad-walk montage
SONG = R / "EP1_CUT/_work/bedardeya_48k.wav"
if not SONG.exists():
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(R.parent.parent / "assets/music/saiyaara_cover_user_supplied.mp4"), "-ar", str(SR), "-ac", "2", str(SONG)], check=True)
sg, _ = sf.read(str(SONG), dtype="float32")
sg = sg[int(float(os.environ.get("SONG_OFFSET", "0")) * SR):]  # v13: Saiyaara cover from its start (soft intro then full vocal at ~10 s)
S0, S1 = E(os.environ.get("SONG_AFTER", "10S4R")) + float(os.environ.get("SONG_GAP", "0.5")), E("SAD9") + 1.5
_n = int((S1 - S0) * SR)
_seg = sg[:_n].copy()
_fi, _fo = int(2.5 * SR), int(4.5 * SR)
_seg[:_fi] *= np.linspace(0, 1, _fi)[:, None]
_seg[-_fo:] *= np.linspace(1, 0, _fo)[:, None]
_r = float(np.sqrt(np.mean(_seg ** 2)))
song = Z()
put(song, _seg * (db(-20) / max(_r, 1e-9)), S0, 0.0)
print("song", round(S0, 1), "->", round(S1, 1), flush=True)

# ------------------------------------------------ mix
amb_d = amb * db(4) * duck_curve(5)[:, None]
mus_d = (mus + reh + song) * duck_curve(10)[:, None]
mix = dlg + amb_d + fx + mus_d
peak = float(np.abs(mix).max())
print("mix peak", round(peak, 3), flush=True)
if peak > 0.95:
    mix *= 0.95 / peak
for name, b in [("dialogue", dlg), ("dialogue_unbeeped", dlg + dlg_delta), ("ambience", amb), ("foley_fx", fx), ("music", mus), ("rehan_theme", reh), ("song_bedardeya", song), ("mix_prenorm", mix)]:
    sf.write(STEMS / f"{name}.wav", b[: int(TOTAL * SR)], SR, subtype="PCM_24")

# final loudness (two-pass) and mux
wavin = STEMS / "mix_prenorm.wav"
p1 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(wavin), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
j = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S).group(0))
ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
final = R / f"EP1_CUT/EP1_{VER}.mp4"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(W / "picture.mp4"), "-i", str(wavin), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-af", ln + ",aresample=48000", "-c:a", "aac", "-b:a", "224k", "-movflags", "+faststart", "-shortest", str(final)], check=True)
print("done", final, "loudness before", j["input_i"], "LUFS")
