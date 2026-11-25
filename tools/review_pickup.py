r"""Review a silent pickup clip: copy to clips/, contact tile, face sheet(s) against the given look(s), stray-voice check.
Usage: python -X utf8 tools/review_pickup.py KEY SRC.mp4 LOOK_A.png[,LOOK_B.png]"""
import shutil, subprocess, sys
from pathlib import Path
import cv2
R = Path(__file__).resolve().parent.parent
key, src, looks = sys.argv[1], Path(sys.argv[2]), sys.argv[3].split(",")
dst = R / f"renders/S01E01/clips/{key}_NOSPEECH_r1_v001.mp4"
shutil.copy2(src, dst)
chk = R / "renders/S01E01/checks"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(dst), "-vf", "fps=0.65,scale=480:-1,tile=5x1", "-frames:v", "1", str(chk / f"{key}_tile.png")], check=True)
sheets = []
for i, look in enumerate(looks):
    out = chk / f"face_sheets/{key}_{i}.png"
    subprocess.run([sys.executable, "-X", "utf8", str(R / "tools/face_sheet.py"), str(out), str(dst), str(R / look), f"{key}_{i}"], capture_output=True)
    sheets.append(cv2.resize(cv2.imread(str(out)), (1600, 320)))
cv2.imwrite(str(chk / f"face_sheets/{key}_all.png"), cv2.vconcat(sheets))
v = subprocess.run([sys.executable, "-X", "utf8", str(R / "tools/voice_measure.py"), str(dst)], capture_output=True, text=True).stdout
print(key, [l for l in v.splitlines() if "f0_median" in l][-1][:200])
