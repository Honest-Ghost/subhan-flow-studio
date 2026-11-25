"""Face gate: put the locked pick and one or more candidate stills side by side at the same height.
Usage: python -I tools/face_gate.py OUT.png PICK.png CAND1.jpeg [CAND2.jpeg ...]
Every first-frame still is compared with its look reference before approval (eyes, nose, jaw, ears, mole).
"""
import sys
from PIL import Image

def main():
    out, *files = sys.argv[1:]
    ims = [Image.open(f).convert("RGB") for f in files]
    h = 700
    ims = [im.resize((int(im.width * h / im.height), h)) for im in ims]
    sheet = Image.new("RGB", (sum(i.width for i in ims) + 10 * (len(ims) - 1), h), (30, 30, 30))
    x = 0
    for im in ims:
        sheet.paste(im, (x, 0)); x += im.width + 10
    sheet.save(out)
    print(out, sheet.size)

if __name__ == "__main__":
    main()
