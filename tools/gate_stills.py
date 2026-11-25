"""Gate a batch of first-frame stills: SFace score of each named character in the still vs its approved look, plus a contact sheet.
Usage: python tools/gate_stills.py FOLDER SHOT [SHOT ...]   (scene-01 is the first SHOT, etc.; threshold 0.45 for in-scene faces)
Writes FOLDER_gate.png next to renders/S01E01/frames_gate/. Visual review of the sheet is still required.
"""
import glob
import sys
from pathlib import Path

import cv2
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import face_score as fs  # noqa: E402

R = Path(__file__).resolve().parent.parent
REFS = {
    "SAMREEN_LOOSE": "characters/looks/CAND_SAMREEN_COLLEGE_LOOSE_v1.jpeg", "SAMREEN_BUN": "characters/looks/CAND_SAMREEN_COLLEGE_TRACK_v1.jpeg",
    "SAMREEN_27": "characters/looks/CAND_SAMREEN_27_v1.jpeg", "SUBHAN_PLAID": "characters/looks/CAND_SUBHAN_COLLEGE_PLAID_v1.jpeg",
    "SUBHAN_26": "characters/looks/CAND_SUBHAN_26_v2.jpeg", "SUBHAN_LAB": "characters/college/CHAR_SUBHAN_COLLEGE_REF_V001_PICK.png",
    "SAMREEN_LAB": "characters/college/CHAR_SAMREEN_COLLEGE_REF_V001_PICK.png", "REHAN_PAST": "characters/rehan/CHAR_REHAN_PAST_REF_V001.png",
    "REHAN": "characters/rehan/CHAR_REHAN_PRESENT_REF_V001.png", "AMMI": "characters/support/CHAR_AMMI_REF_V001.png",
    "SIDDIQUI": "characters/support/CHAR_SIDDIQUI_REF_V001.png",
}
USE = {
    "3A2": ["SAMREEN_LOOSE", "SUBHAN_PLAID"], "4F1": ["SAMREEN_BUN", "SUBHAN_LAB"], "4G": ["SAMREEN_BUN", "SUBHAN_LAB"],
    "5I3": ["REHAN_PAST", "SUBHAN_26"], "5J2": ["SAMREEN_27", "SUBHAN_26"], "6D": ["REHAN_PAST"], "7C": ["SAMREEN_27", "SUBHAN_26"],
    "7E1": ["SAMREEN_27", "SUBHAN_26"], "7E2": ["SAMREEN_27", "SUBHAN_26"], "8E": ["REHAN_PAST", "SAMREEN_27"],
    "8F3": ["SAMREEN_27", "REHAN_PAST"], "8H": ["REHAN_PAST", "SAMREEN_27"], "8K1": ["SAMREEN_27", "REHAN_PAST"], "8L": ["REHAN_PAST", "SAMREEN_27"],
    "9A": ["SIDDIQUI", "SAMREEN_27"], "9C": ["AMMI", "SAMREEN_27"], "10D3": ["SAMREEN_27", "SUBHAN_26"], "10E": ["SAMREEN_27", "SUBHAN_26"],
    "10G": ["SAMREEN_27", "SUBHAN_26"], "10I": ["SUBHAN_26"], "11B": ["REHAN_PAST"],
}


def main():
    folder, *shots = sys.argv[1:]
    det, rec = fs.load()
    rf = {}
    tiles = []
    for i, s in enumerate(shots, 1):
        g = glob.glob(str(Path(folder) / f"scene-{i:02d}.*"))
        if not g:
            print(s, "missing")
            continue
        img = cv2.imread(g[0])
        fl = fs.faces(det, rec, img)
        out = []
        for n in USE.get(s, []):
            if n not in rf:
                rf[n] = [x[0] for x in fs.faces(det, rec, cv2.imread(str(R / REFS[n])))[:2]]
            sc = max([max(fs.cos(rec, x[0], p) for p in rf[n]) for x in fl] or [0])
            out.append(f"{n}={sc:.2f}{'' if sc >= 0.45 else ' LOW'}")
        print(s, Path(g[0]).name, f"faces={len(fl)}", " ".join(out))
        im = Image.open(g[0]).convert("RGB").resize((480, 270))
        ImageDraw.Draw(im).text((6, 6), f"{s} " + " ".join(out), fill=(255, 255, 0))
        tiles.append(im)
    if tiles:
        cols = 4
        rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new("RGB", (480 * cols, 270 * rows), (20, 20, 20))
        for k, t in enumerate(tiles):
            sheet.paste(t, ((k % cols) * 480, (k // cols) * 270))
        out = R / "renders/S01E01/frames_gate"
        out.mkdir(parents=True, exist_ok=True)
        p = out / (Path(folder).name + "_gate.png")
        sheet.save(p)
        print("sheet:", p)


if __name__ == "__main__":
    main()
