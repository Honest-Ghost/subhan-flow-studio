"""Rough median voice pitch per time window, to check speaker gender in a clip (no numpy needed).
Usage: python -I tools/voice_pitch.py clip.mp4 [start end]
Male speech is typically about 85-160 Hz, female about 165-280 Hz.
"""
import array
import statistics
import subprocess
import sys

SR = 8000


def pcm(path, start=None, end=None):
    cmd = ["ffmpeg", "-loglevel", "error"]
    if start is not None:
        cmd += ["-ss", str(start), "-to", str(end)]
    cmd += ["-i", path, "-vn", "-ac", "1", "-ar", str(SR), "-af", "highpass=f=70,lowpass=f=1000", "-f", "s16le", "-"]
    return array.array("h", subprocess.run(cmd, capture_output=True, check=True).stdout)


def frame_pitch(x):
    n = len(x)
    energy = sum(v * v for v in x) / n
    if energy < 2.0e5:  # silence / background
        return None
    best, best_lag = 0.0, 0
    for lag in range(SR // 400, SR // 70):  # 70-400 Hz
        s = 0
        for i in range(0, n - lag, 2):
            s += x[i] * x[i + lag]
        if s > best:
            best, best_lag = s, lag
    norm = sum(v * v for v in x[: n - best_lag : 2]) or 1
    return SR / best_lag if best_lag and best / norm > 0.45 else None


def main():
    path = sys.argv[1]
    start, end = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (None, None)
    x = pcm(path, start, end)
    win = int(0.04 * SR)
    pitches = [p for i in range(0, len(x) - win, win) if (p := frame_pitch(x[i:i + win]))]
    if not pitches:
        print("no voiced frames")
        return
    med = statistics.median(pitches)
    print(f"voiced frames {len(pitches)}, median pitch {med:.0f} Hz ->",
          "male range" if med < 160 else ("female range" if med > 170 else "ambiguous"))


if __name__ == "__main__":
    main()
