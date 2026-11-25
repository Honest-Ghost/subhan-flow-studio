"""QA gate (2026-11-25): is a spoken line SUNG? Reports, per clip (or a time window of a file):
 - words per second from the supplied word count (speech rate: normal Hindi speech is about 3-5 syl/s; < 1.6 words/s is slow/drawled)
 - sustained-pitch plateaus: runs >= 0.35 s where f0 stays within 0.6 semitone (held notes) and their share of voiced time
 - f0 range (semitones, p10-p90)
Heuristic: many/long plateaus + slow rate = sung-like. Confirm by ear.
Usage: python -X utf8 tools/melody_check.py FILE NWORDS [START END]"""
import subprocess, sys, os, tempfile
import numpy as np, librosa
def run(path, nwords, t0=None, t1=None):
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, "a.wav")
        cmd = ["ffmpeg", "-loglevel", "error", "-y"] + (["-ss", str(t0), "-t", str(t1 - t0)] if t0 is not None else []) + ["-i", path, "-ac", "1", "-ar", "16000", w]
        subprocess.run(cmd, check=True)
        y, sr = librosa.load(w, sr=16000)
    hop = 160
    f0, vf, _ = librosa.pyin(y, fmin=70, fmax=500, sr=sr, frame_length=1024, hop_length=hop)
    st = 12 * np.log2(f0 / 100.0)
    ok = ~np.isnan(st)
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0][:len(st)]
    active = rms > 0.01
    sp = np.where(active & ok)[0]
    if len(sp) < 20: return None
    speech_dur = (sp[-1] - sp[0]) * hop / sr
    plateaus, cur = [], 0
    for i in range(len(st) - 1):
        if ok[i] and ok[i + 1] and abs(st[i + 1] - st[i]) < 0.15: cur += 1
        else:
            if cur: plateaus.append(cur)
            cur = 0
    runs = []
    i = 0
    n = len(st)
    while i < n:
        if not ok[i]: i += 1; continue
        j = i
        while j + 1 < n and ok[j + 1] and abs(st[j + 1] - np.nanmedian(st[i:j + 1])) < 0.6: j += 1
        if (j - i + 1) * hop / sr >= 0.35: runs.append((j - i + 1) * hop / sr)
        i = j + 1
    voiced = ok.sum() * hop / sr
    return dict(speech_s=round(speech_dur, 2), words_per_s=round(nwords / max(speech_dur, 0.1), 2), plateaus=len(runs),
                plateau_share=round(sum(runs) / max(voiced, 0.1), 2), longest=round(max(runs), 2) if runs else 0,
                f0_range_st=round(float(np.nanpercentile(st[ok], 90) - np.nanpercentile(st[ok], 10)), 1))
if __name__ == "__main__":
    a = sys.argv
    r = run(a[1], int(a[2]), float(a[3]) if len(a) > 3 else None, float(a[4]) if len(a) > 4 else None)
    print(os.path.basename(a[1]), r)
