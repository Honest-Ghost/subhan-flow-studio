"""Copy a finished clip into renders/S01E01/clips_en/, score its faces (SFace) against the locked refs of the named characters,
and write a contact sheet. Usage:
  python tools/review_clip.py SRC.mp4 NAME [subhan_college|subhan_26] [samreen_college|samreen_27] [rehan|rehan_past] [ammi] [shera] [siddiqui]
Prints the best score per character per frame; threshold 0.45 (clip frames). Transcript check is done separately (flow_transcribe).
"""
import shutil
import subprocess
import sys
from pathlib import Path

import cv2

sys.path.insert(0, str(Path(__file__).resolve().parent))
import face_score as fs  # noqa: E402

R = Path(__file__).resolve().parent.parent
REF = {
    "subhan_college": R / "characters/college/CHAR_SUBHAN_COLLEGE_REF_V001_PICK.png",
    "subhan_26": R / "characters/looks/CAND_SUBHAN_26_v2.jpeg",
    "samreen_college": R / "characters/college/CHAR_SAMREEN_COLLEGE_REF_V001_PICK.png",
    "samreen_27": R / "characters/looks/CAND_SAMREEN_27_v1.jpeg",
    "rehan": R / "characters/rehan/CHAR_REHAN_PRESENT_REF_V001.png",
    "rehan_past": R / "characters/rehan/CHAR_REHAN_PAST_REF_V001.png",
    "ammi": R / "characters/support/CHAR_AMMI_REF_V001.png",
    "shera": R / "characters/support/CHAR_SHERA_REF_V001.png",
    "siddiqui": R / "characters/support/CHAR_SIDDIQUI_REF_V001.png",
}


def main():
    src, name, *chars = sys.argv[1:]
    out = R / "renders/S01E01/checks/review_contacts"
    out.mkdir(parents=True, exist_ok=True)
    dst = out / f"{name}.mp4"
    shutil.copy(src, dst)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(dst), "-vf", "fps=1,scale=480:-1,tile=4x2", "-frames:v", "1",
                    str(out / f"{name}_contact.png")], check=True)
    det, rec = fs.load()
    fr = fs.frames(dst)
    verdict = []
    for c in chars:
        pf = [x[0] for x in fs.faces(det, rec, cv2.imread(str(REF[c])))[:2]]
        scores = []
        for tag, img in fr:
            fl = fs.faces(det, rec, img)
            scores.append(max([max(fs.cos(rec, f[0], p) for p in pf) for f in fl] or [0]))
        print(f"{name}\t{c}\t" + " / ".join(f"{s:.2f}" for s in scores), "PASS" if min(scores) >= 0.45 else "CHECK (<0.45)")
        verdict.append(min(scores))
    print("contact sheet:", out / f"{name}_contact.png")


if __name__ == "__main__":
    main()
