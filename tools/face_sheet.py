"""Side-by-side face crops: the locked look on the left, then the best-matching face of that character in 4 frames of a clip.
Usage: python tools/face_sheet.py OUT.png CLIP.mp4 LOOK.jpeg [LABEL]
The best match per frame is picked by SFace, but the point is the crops: judge by eye (SFace misses subtle drift).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import face_score as fs  # noqa: E402


def crop(img, box, pad=0.45, size=320):
    x, y, w, h = box
    cx, cy = x + w / 2, y + h / 2
    s = max(w, h) * (1 + pad)
    x0, y0 = int(max(0, cx - s / 2)), int(max(0, cy - s / 2))
    x1, y1 = int(min(img.shape[1], cx + s / 2)), int(min(img.shape[0], cy + s / 2))
    c = img[y0:y1, x0:x1]
    return cv2.resize(c, (size, size)) if c.size else np.zeros((size, size, 3), np.uint8)


def main():
    out, clip, look = sys.argv[1:4]
    label = sys.argv[4] if len(sys.argv) > 4 else ""
    det, rec = fs.load()
    pimg = cv2.imread(look)
    pf = fs.faces(det, rec, pimg)
    if not pf:
        sys.exit("no face in look")
    pfeats = [p[0] for p in pf[:2]]
    tiles = [cv2.putText(crop(pimg, pf[0][1]), "LOCKED LOOK", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", clip], capture_output=True, text=True).stdout.strip() or 8)
    with tempfile.TemporaryDirectory() as td:
        for k, frac in enumerate((0.15, 0.4, 0.65, 0.9)):
            f = Path(td) / f"{k}.png"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(dur * frac), "-i", clip, "-frames:v", "1", str(f)], check=True)
            img = cv2.imread(str(f))
            best, bsc = None, -1
            for feat, box, _ in fs.faces(det, rec, img):
                sc = max(fs.cos(rec, feat, p) for p in pfeats)
                if sc > bsc:
                    best, bsc = box, sc
            t = crop(img, best) if best is not None else np.zeros((320, 320, 3), np.uint8)
            tiles.append(cv2.putText(t, f"{int(frac * 100)}%  {bsc:.2f}", (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2))
    sheet = np.hstack(tiles)
    if label:
        cv2.putText(sheet, label, (8, 310), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    cv2.imwrite(out, sheet)
    print(out)


if __name__ == "__main__":
    main()
