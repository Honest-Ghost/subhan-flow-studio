"""Median f0 (librosa pyin), spectral centroid and speech span for clip audio.
Usage: python tools/voice_measure.py CLIP.mp4 [CLIP2.mp4 ...]   (needs ffmpeg + librosa; installs nothing)
Speech frames = frames above -35 dB of the clip's peak RMS and voiced by pyin.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import librosa
import numpy as np


def measure(path):
    with tempfile.TemporaryDirectory() as td:
        wav = Path(td) / "a.wav"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path, "-vn", "-ac", "1", "-ar", "22050", str(wav)], check=True)
        y, sr = librosa.load(wav, sr=22050)
    f0, voiced, _ = librosa.pyin(y, fmin=70, fmax=420, sr=sr, frame_length=2048)
    rms = librosa.feature.rms(y=y, frame_length=2048, hop_length=512)[0]
    n = min(len(f0), len(rms))
    f0, voiced, rms = f0[:n], voiced[:n], rms[:n]
    loud = rms > rms.max() * 10 ** (-35 / 20)
    sel = voiced & loud & ~np.isnan(f0)
    cent = librosa.feature.spectral_centroid(y=y, sr=sr, n_fft=2048, hop_length=512)[0][:n]
    t = librosa.frames_to_time(np.arange(n), sr=sr, hop_length=512)
    if sel.sum() < 5:
        return dict(clip=Path(path).name, voiced_frames=int(sel.sum()))
    return dict(clip=Path(path).name, f0_median=round(float(np.median(f0[sel])), 1),
                f0_p10=round(float(np.percentile(f0[sel], 10)), 1), f0_p90=round(float(np.percentile(f0[sel], 90)), 1),
                centroid_median=round(float(np.median(cent[sel])), 0),
                speech_from=round(float(t[sel][0]), 2), speech_to=round(float(t[sel][-1]), 2), voiced_frames=int(sel.sum()))


if __name__ == "__main__":
    for p in sys.argv[1:]:
        print(measure(p))
