"""Face similarity heuristic: OpenCV YuNet (detector) + SFace (recogniser, cosine similarity), models from
tools/face_models/ (official OpenCV Zoo downloads, see docs/ASSET_MANIFEST.md).
It is a similarity heuristic for AI-generated faces, NOT proof of identity. Use with visual review.

Usage:
  python tools/face_score.py PICK.png CAND [CAND ...]        # score each face found in each CAND against the pick's front face
  CAND may be an image or a video (a mid-frame, and 25% / 75% frames, are scored).
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import cv2
import numpy as np

M = Path(__file__).resolve().parent / "face_models"


def load():
    det = cv2.FaceDetectorYN.create(str(M / "face_detection_yunet_2023mar.onnx"), "", (320, 320), 0.6, 0.3, 5000)
    rec = cv2.FaceRecognizerSF.create(str(M / "face_recognition_sface_2021dec.onnx"), "")
    return det, rec


def faces(det, rec, img):
    h, w = img.shape[:2]
    det.setInputSize((w, h))
    _, f = det.detect(img)
    out = []
    if f is None:
        return out
    for row in f:
        feat = rec.feature(rec.alignCrop(img, row))
        out.append((feat, row[:4].astype(int), float(row[-1])))
    out.sort(key=lambda t: t[1][2] * t[1][3], reverse=True)  # largest first
    return out


def cos(rec, a, b):
    return float(rec.match(a, b, cv2.FaceRecognizerSF_FR_COSINE))


def frames(path):
    p = str(path)
    if p.lower().endswith((".mp4", ".mov", ".webm")):
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                   capture_output=True, text=True).stdout.strip() or 8)
        res = []
        with tempfile.TemporaryDirectory() as td:
            for frac in (0.25, 0.5, 0.75):
                o = Path(td) / f"f{int(frac*100)}.png"
                subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(dur * frac), "-i", p, "-frames:v", "1", str(o)], check=True)
                res.append((f"{int(frac*100)}%", cv2.imread(str(o))))
        return res
    return [("img", cv2.imread(p))]


def main():
    det, rec = load()
    pick = faces(det, rec, cv2.imread(sys.argv[1]))
    if not pick:
        sys.exit("no face in pick")
    pf = pick[0][0]
    # a pick sheet has a front view (left) and a 3/4 view: use both and take the best
    pfs = [x[0] for x in pick[:2]]
    for c in sys.argv[2:]:
        for tag, img in frames(c):
            fs = faces(det, rec, img)
            sc = [max(cos(rec, f[0], p) for p in pfs) for f in fs]
            print(f"{Path(c).name}\t{tag}\tfaces={len(fs)}\t" + "\t".join(f"{s:.3f}" for s in sc))


if __name__ == "__main__":
    main()
