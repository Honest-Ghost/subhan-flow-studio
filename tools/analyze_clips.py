"""Speech windows per FINAL_FOR_REVIEW clip (librosa pyin on 16 kHz mono) -> renders/S01E01/EP1_CUT/analysis.json"""
import json, re, subprocess, sys, tempfile
from pathlib import Path
import numpy as np, librosa
R = Path(__file__).resolve().parent.parent / "renders/S01E01"
out = {}
for f in sorted((R / "FINAL_FOR_REVIEW").glob("[0-9][0-9]_*.mp4")):
    m = re.match(r"^(\d+)_(CARD_[A-Z0-9]+|PK[0-9][HR]?|SAD[0-9]+[A-Z]?|[0-9]+[A-Za-z0-9]*)_(.+)\.mp4$", f.name)
    num, shot, tag = m.groups()
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout)
    rec = dict(file=f.name, shot=shot, tag=tag, dur=round(d, 2), speech=[])
    speechy = ("HINDI" in tag) and ("NO_SPEECH" not in tag)
    if speechy:
        with tempfile.TemporaryDirectory() as td:
            w = Path(td) / "a.wav"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(f), "-ac", "1", "-ar", "16000", str(w)], check=True)
            y, sr = librosa.load(w, sr=16000)
        f0, vf, _ = librosa.pyin(y, fmin=70, fmax=420, sr=sr, frame_length=1024, hop_length=320)
        rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=320)[0][: len(vf)]
        thr = max(np.percentile(rms, 90) * 0.18, 1e-4)
        act = vf & (rms > thr)
        t = np.arange(len(act)) * 320 / sr
        segs, s0, last = [], None, None
        for ti, a in zip(t, act):
            if a:
                if s0 is None:
                    s0 = ti
                last = ti
            elif s0 is not None and ti - last > 0.5:
                segs.append([round(s0, 2), round(last + 0.1, 2)]); s0 = None
        if s0 is not None:
            segs.append([round(s0, 2), round(last + 0.1, 2)])
        rec["speech"] = [s for s in segs if s[1] - s[0] > 0.25]
    out[f"{num}_{shot}"] = rec
    print(f"{num} {shot:9s} dur {rec['dur']:5.2f} speech {rec['speech']}", flush=True)
(R / "EP1_CUT").mkdir(exist_ok=True)
(R / "EP1_CUT/analysis.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
