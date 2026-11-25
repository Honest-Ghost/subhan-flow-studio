"""v5 (user 2026-11-21): elegant English first-name lower-thirds on a character's first appearance (edit-added graphic; the no-text rule applies to generated clips only).
Usage: EPVER=v5 python tools/overlay_names.py   -> moves _v5/picture.mp4 to picture_raw.mp4 and writes the captioned picture.mp4 (timeline.json is unchanged)."""
import json, os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = Path(__file__).resolve().parent.parent / "renders/S01E01"
VER = os.environ.get("EPVER", "v5")
W = R / f"EP1_CUT/_{VER}"
TL = json.loads((W / "timeline.json").read_text(encoding="utf-8"))
CL = {c["shot"]: c for c in TL["clips"]}
# (shot, clip-relative start, duration, text, x fraction of the frame width, y fraction)
# (shot, clip-relative start, duration, text, x fraction, y fraction, size px at 720p, anchor)
CAPS = [("1X2", 1.0, 3.5, "SAMREEN", 0.06, 0.84, 40, "left"),
        ("1X2", 1.0, 3.5, "REHAN", 0.94, 0.84, 40, "right"),
        ("2D", 1.0, 3.5, "SUBHAN", 0.07, 0.86, 40, "left"),
        ("2D", 1.0, 3.5, "SAMREEN", 0.93, 0.86, 40, "right"),
        ("5B1", 0.9, 3.5, "DAADI", 0.07, 0.86, 40, "left"),
        ("9A", 0.8, 3.5, "MRS. SIDDIQUI", 0.07, 0.86, 40, "left"),
        ("1X2", 0.3, 5.0, "TODAY  ·  NOVEMBER 2026", 0.05, 0.06, 32, "left")]
FONT = r"C:/Windows/Fonts/bahnschrift.ttf"
FONT_FALLBACK = r"C:/Windows/Fonts/segoeuib.ttf"
SS = 3  # supersampling: drawn at 3x, downscaled with LANCZOS for crisp edges
def load(size):
    try:
        f = ImageFont.truetype(FONT, size * SS)
        try: f.set_variation_by_name("Bold Condensed")
        except Exception:
            try: f.set_variation_by_name("SemiBold Condensed")
            except Exception: pass
        return f
    except Exception:
        return ImageFont.truetype(FONT_FALLBACK, size * SS)
def spaced_width(d, text, font, sp):
    return sum(d.textlength(c, font=font) + sp for c in text) - sp
def draw_spaced(d, xy, text, font, fill, sp, stroke=0, stroke_fill=None):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)
        x += d.textlength(ch, font=font) + sp
def make(text, xf, yf, path, size, anchor="left"):
    """English-only overlay, white text, soft dark shadow + outline + a subtle gradient band behind it; safe margins >= 5% of the frame."""
    W_, H_ = 1280 * SS, 720 * SS
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0))
    f = load(size)
    d = ImageDraw.Draw(im)
    sp = int(size * 0.12 * SS)
    tw = spaced_width(d, text, f, sp)
    th = size * SS
    mx = int(0.05 * W_); my = int(0.05 * H_)
    x = int(xf * W_)
    y = int(yf * H_)
    if anchor == "right": x = x - int(tw)
    x = max(mx, min(x, W_ - mx - int(tw)))
    y = max(my, min(y, H_ - my - th))
    # soft gradient band behind the text
    band = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); bd = ImageDraw.Draw(band)
    pad = int(th * 0.9)
    bx0, bx1 = x - pad, x + int(tw) + pad; by0, by1 = y - int(th * 0.55), y + int(th * 1.55)
    for i in range(int(by1 - by0)):
        a = int(150 * (1 - abs((i - (by1 - by0) / 2) / ((by1 - by0) / 2))) ** 1.2)
        bd.line([(bx0, by0 + i), (bx1, by0 + i)], fill=(0, 0, 0, a))
    band = band.filter(ImageFilter.GaussianBlur(int(th * 0.35)))
    im.alpha_composite(band)
    sh = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
    draw_spaced(sd, (x + 3 * SS, y + 3 * SS), text, f, (0, 0, 0, 230), sp, stroke=2 * SS, stroke_fill=(0, 0, 0, 230))
    sh = sh.filter(ImageFilter.GaussianBlur(2 * SS)); im.alpha_composite(sh)
    d = ImageDraw.Draw(im)
    draw_spaced(d, (x, y), text, f, (255, 255, 255, 255), sp, stroke=int(1.2 * SS), stroke_fill=(0, 0, 0, 255))
    im = im.resize((1280, 720), Image.LANCZOS)
    im.save(path)
pic = W / "picture.mp4"
raw = W / "picture_raw.mp4"
if not raw.exists():
    pic.rename(raw)
inputs = ["-i", str(raw)]
fc, last = [], "[0:v]"
for i, (shot, rel, d_, text, xf, yf, size, anchor) in enumerate(CAPS, 1):
    c = CL[shot]
    t0 = c["P"] + c["lead"] + (rel - c["pic_in"])
    png = W / f"cap_{i}.png"
    make(text, xf, yf, png, size, anchor)
    inputs += ["-loop", "1", "-framerate", "25", "-t", f"{d_ + 0.1:.2f}", "-i", str(png)]
    fc.append(f"[{i}:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st={d_ - 0.3:.2f}:d=0.3:alpha=1,setpts=PTS+{t0:.3f}/TB[c{i}]")
    fc.append(f"{last}[c{i}]overlay=eof_action=pass:repeatlast=0[o{i}]")
    last = f"[o{i}]"
    print("caption", text, "at", round(t0, 2), "s")
r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(fc), "-map", last, "-an", "-c:v", "libx264", "-crf", "16", "-preset", "medium",
                    "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(pic)], capture_output=True, text=True)
if r.returncode:
    print(r.stderr[-1500:]); raw.rename(pic) if not pic.exists() else None; sys.exit(1)
print("done", pic)
