"""QA gate (added 2026-11-25): vocal/music bleed in a clip's own audio.
Flags clips with a SUSTAINED tonal sound (a held pitch or drone >= 1.0 s, spectral flatness < 0.02, level above -42 dBFS) which usually means Flow added
background score, humming or singing. Run on every generated clip before it enters the cut.
Usage: python -X utf8 tools/audio_bleed_check.py CLIP.mp4 [CLIP2.mp4 ...]"""
import subprocess, sys, tempfile, os
import numpy as np, librosa
def check(path):
    with tempfile.TemporaryDirectory() as d:
        w = os.path.join(d, "a.wav")
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-ac", "1", "-ar", "16000", w])
        if r.returncode or not os.path.exists(w): return None
        y, sr = librosa.load(w, sr=16000)
    if len(y) < 8000: return None
    hop = 160
    fl = librosa.feature.spectral_flatness(y=y, n_fft=1024, hop_length=hop)[0]
    rms = librosa.feature.rms(y=y, frame_length=1024, hop_length=hop)[0]
    db = 20 * np.log10(np.maximum(rms, 1e-7))
    tonal = (fl < 0.02) & (db > -42)
    # longest run of tonal frames
    best = cur = 0
    for t in tonal:
        cur = cur + 1 if t else 0
        best = max(best, cur)
    return best * hop / sr, float(np.mean(tonal))
if __name__ == "__main__":
    for p in sys.argv[1:]:
        r = check(p)
        if r is None: print(os.path.basename(p), "no audio"); continue
        flag = "FLAG possible music/humming/singing bleed" if r[0] >= 1.0 else "ok"
        print(os.path.basename(p), "longest tonal run %.2fs, tonal fraction %.2f" % r, flag)
