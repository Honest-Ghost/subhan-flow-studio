r"""EP1 v2, part 1: picture edit + timeline.json.
Pacing model (per clip): hard cuts inside a scene; each clip has an out point (line end + a reaction hold), a J-cut lead for
dialogue that starts at once, a 0.7 s settle hold on the first frame at scene starts after a card/dissolve, a short freeze tail on the
last clip of a scene. Scene changes: 0.8 s dissolve; cards: fade through black. No zoom/crop/vignette/grain (watermarks untouched).
Outputs: renders/S01E01/EP1_CUT/_v2/picture.mp4 and timeline.json (clip positions for the audio build).
Run: python -X utf8 tools/build_ep1_v2_picture.py"""
import json, re, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent / "renders/S01E01"
SRC = R / "FINAL_FOR_REVIEW"
import os
VER = os.environ.get("EPVER", "v2")
W = R / f"EP1_CUT/_{VER}"
W.mkdir(parents=True, exist_ok=True)
FF = ["ffmpeg", "-y", "-loglevel", "error", "-nostats"]
AN = json.loads((R / "EP1_CUT/analysis.json").read_text(encoding="utf-8"))
LEAD, TAIL, JLEAD, DISS, FADE = 0.3, 0.3, 0.28, 0.8, 0.5

# out points (seconds of clip kept): line end plus reaction hold; varied on purpose
OUT = {"1A": 7.93, "1B": 6.8, "1C": 7.4, "1E": 6.6, "1F": 5.6,
       "2D": 6.6, "2E1": 6.6, "2E2": 6.9, "2F": 7.9, "2G": 6.2,
       "3A2": 7.2, "3B": 7.0, "3D": 6.5, "3F": 7.0,
       "4A": 6.4, "4B": 5.6, "4C": 7.4, "4D": 6.6, "4E": 4.62, "4F1": 5.4, "4G": 7.9,
       "5A": 7.93, "5B1": 7.0, "5C2": 7.9, "5C3": 7.6, "5F": 6.4, "5G2": 7.7, "5I1": 7.7, "5I3": 6.6, "5J2": 4.62, "6D": 7.0,
       "7C": 7.7, "7C0": 1.87, "7E1": 5.62, "7E2": 7.93,
       "8A": 7.5, "8C1": 6.4, "8E": 3.7, "8F3": 7.7, "8H": 6.9, "8K1": 7.4, "8L": 6.8,
       "9A": 7.93, "9C1": 4.95, "9C2": 7.93, "9C3": 1.93, "9C4": 6.9, "9C5a": 1.83, "9C5b": 2.12,
       "10D3": 7.93, "10E": 7.93, "10G": 7.93, "10I": 7.93,
       "11A": 7.4, "11B": 7.93, "11C": 7.93,
       "PK1H": 6.4, "5J1": 6.0, "PK1": 6.4, "PK2": 7.4, "PK3": 7.4, "PK4": 4.6, "PK5": 7.4, "PK6": 7.4, "PK7": 7.93, "SAD6": 15.7, "SAD7": 15.7, "SAD8": 15.7, "8C1R": 7.93, "8C2": 4.5, "8H1": 5.0, "8H2": 6.5, "8H0": 4.4, "8H3": 3.8, "8J2": 5.6, "8K1R2": 7.93, "8H4": 5.0, "SAD7R": 11.7, "PK4R": 3.0, "10U1R": 3.9, "10U2": 6.9, "10U3R": 6.4, "10U3F": 4.3, "10U3X": 3.8, "10U3Y": 4.9, "10U3Z": 5.3, "1X": 3.6, "1X2": 6.6, "12B": 7.4, "5A2": 7.93, "5A3": 7.93, "10U2R": 4.2, "10SA2": 4.4, "10SB3": 3.8, "10U1": 7.93, "10U2": 7.93, "10U3": 7.93, "10S3R": 7.93, "10S4R": 7.93, "10S1": 7.93, "10S2": 7.93, "10S3": 6.5, "10S4": 7.93, "10D3R": 7.93, "10R1": 5.0, "10ER": 7.93, "10R2": 6.0, "10GR": 7.93, "10R3": 6.5, "SAD11": 11.7, "SAD9": 15.7, "SAD10": 15.7, "8K1R": 7.6}
IN = {"8H2": 2.75, "8H3": 0.5, "10SA2": 3.0, "10R2": 2.2, "9C2": 0.9, "9C3": 0.75, "SAD8": 1.0}  # v5: head silences trimmed in the Daadi/Samreen exchange
GRADE = {  # mild scene looks: present-day cold open cooler/desaturated, college warmer, later neutral
    1: "eq=contrast=1.04:saturation=0.92:brightness=-0.01,colorbalance=bs=0.03:rs=-0.02",
    2: "eq=contrast=1.02:saturation=1.05,colorbalance=rs=0.02:bs=-0.02",
    3: "eq=contrast=1.02:saturation=1.05,colorbalance=rs=0.02:bs=-0.02",
    4: "eq=contrast=1.02:saturation=1.03",
    7: "eq=contrast=1.02:saturation=1.03,colorbalance=rs=0.04:gs=0.01:bs=-0.05",
    8: "eq=contrast=1.03:saturation=1.0",
    11: "eq=contrast=1.04:saturation=0.95,colorbalance=bs=0.02",
}
DEFAULT_GRADE = "eq=contrast=1.02:saturation=1.03"
# v5 (user 2026-11-21): the PAST (scenes 2-11) is a little duller and faded with a soft warm-sepia tint; the present (scene 1) keeps its grade
PAST = "eq=contrast=0.93:saturation=0.74:brightness=0.005,colorbalance=rs=0.035:gs=0.012:bs=-0.04:rm=0.02:bm=-0.025,curves=all='0/0.035 0.5/0.5 1/0.965'"


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(" ".join(map(str, cmd))[:400]); print(r.stderr[-1500:]); sys.exit(1)
    return r


def dur(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]).stdout.strip())


items = []
for f in sorted(SRC.glob("[0-9][0-9]_*.mp4")):
    m = re.match(r"^(\d+)_(CARD_[A-Z0-9]+|PK[0-9][HR]?|SAD[0-9]+[A-Z]?|[0-9]+[A-Za-z0-9]*)_(.+)\.mp4$", f.name)
    num, shot, tag = m.groups()
    card = shot.startswith("CARD_")
    SCENE_OF = {"PK4R": 8, "6D": 1, "PK1H": 3, "PK1": 3, "PK2": 4, "PK3": 5, "PK4": 8, "PK5": 9, "PK6": 10, "PK7": 10, "SAD6": 10, "SAD7": 10, "SAD8": 10, "SAD9": 10, "SAD10": 10, "SAD7R": 10, "SAD11": 10}
    scene = None if card else (SCENE_OF[shot] if shot in SCENE_OF else int(re.match(r"\d+", shot).group()))
    a = AN[f"{num}_{shot}"]
    speech = bool(a["speech"]) and ("HINDI" in tag) and ("NO_SPEECH" not in tag)
    items.append(dict(file=f, key=f"{num}_{shot}", shot=shot, tag=tag, card=card, scene=scene, speech=speech, dur=a["dur"], speech_win=a["speech"]))

segs = []
for it in items:
    if it["card"]:
        segs.append(dict(type="card", items=[it], scene=None))
    elif segs and segs[-1]["type"] == "scene" and segs[-1]["scene"] == it["scene"]:
        segs[-1]["items"].append(it)
    else:
        segs.append(dict(type="scene", items=[it], scene=it["scene"]))

# join kinds between consecutive segments (title card is inserted after scene 1)
order = []
for sg in segs:
    order.append(sg)
    if sg["type"] == "scene" and sg["scene"] == 1:
        order.append(dict(type="title", items=[], scene=None))
# v13: no end card; the episode ends on a plain fade to black
pass


def kind(a, b):
    return "fade" if (a["type"] != "scene" or b["type"] != "scene") else "dissolve"


# per-clip plan
for si, sg in enumerate(order):
    if sg["type"] != "scene":
        continue
    prev_k = kind(order[si - 1], sg) if si > 0 else None
    for ci, it in enumerate(sg["items"]):
        out = min(OUT[it["shot"]], it["dur"])
        first = ci == 0
        last = ci == len(sg["items"]) - 1
        it["out"] = out
        it["lead"] = LEAD if (first and prev_k in ("fade", "dissolve")) else 0.0
        sp0 = it["speech_win"][0][0] if it["speech_win"] else 9
        it["jlead"] = JLEAD if (it["speech"] and not first and sp0 < 0.4) else 0.0
        it["tail"] = TAIL if last else 0.0
        it["pic_in"] = IN.get(it["shot"], it["jlead"])
        it["pic_len"] = it["lead"] + (out - it["pic_in"]) + it["tail"]

# ---- prepare clips (video only, identical encode params) ----
for sg in order:
    for it in sg["items"]:
        if it["card"]:
            continue
        g = GRADE.get(it["scene"], DEFAULT_GRADE)
        if it["scene"] and it["scene"] >= 2:
            g = g + "," + PAST
        pf = W / f"v_{it['key']}.mp4"
        vf = f"scale=1280:720:flags=lanczos:in_range=auto:out_range=tv,fps=25,{g}"
        if it["key"].startswith("35_7C"):
            vf += ",colorbalance=rs=0.03:bs=-0.03"
        if it["lead"] > 0:
            vf += f",tpad=start_mode=clone:start_duration={it['lead']}"
        if it["tail"] > 0:
            vf += f",tpad=stop_mode=clone:stop_duration={it['tail']}"
        vf += ",format=yuv420p"
        cmd = FF + ["-ss", str(it["pic_in"]), "-t", f"{it['out'] - it['pic_in']:.3f}", "-i", str(it["file"]), "-an", "-vf", vf,
                    "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-g", "25", "-pix_fmt", "yuv420p", "-color_range", "tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(pf)]
        if not pf.exists():
            run(cmd)
        it["vfile"] = pf
        it["real_len"] = dur(pf)
        print("prep", it["key"], "pic_len", round(it["pic_len"], 2), "real", round(it["real_len"], 2), flush=True)

# ---- build segments (scenes by concat copy; cards, title, end as video) ----
sys.path.insert(0, str(Path(__file__).resolve().parent))
for si, sg in enumerate(order):
    out = W / f"seg_{si:02d}.mp4"
    sg["file"] = out
    if sg["type"] == "scene":
        lst = W / f"list_{si:02d}.txt"
        lst.write_text("\n".join(f"file '{it['vfile'].as_posix()}'" for it in sg["items"]), encoding="utf-8")
        run(FF + ["-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(out)])
    elif sg["type"] == "card":
        it = sg["items"][0]
        run(FF + ["-i", str(it["file"]), "-an", "-vf", "scale=1280:720,fps=25,format=yuv420p", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(out)])
    elif sg["type"] == "title":
        run(FF + ["-loop", "1", "-framerate", "25", "-t", "3.8", "-i", str(R / "EP1_CUT/_work/title.png"), "-vf",
                  "scale=1280:720,format=yuv420p,fade=t=in:st=0:d=0.9,fade=t=out:st=2.9:d=0.9", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(out)])
    else:
        run(FF + ["-loop", "1", "-framerate", "25", "-t", "4.4", "-i", str(R / "EP1_CUT/_work/end.png"), "-vf",
                  "scale=1280:720,format=yuv420p,fade=t=in:st=0:d=0.9,fade=t=out:st=3.2:d=1.2", "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", str(out)])
    sg["dur"] = dur(out)
    print("seg", si, sg["type"], sg["scene"], round(sg["dur"], 2), flush=True)

# ---- join ----
inputs, fc = [], []
for sg in order:
    inputs += ["-i", str(sg["file"])]
for i, sg in enumerate(order):
    pk = kind(order[i - 1], sg) if i > 0 else None
    nk = kind(sg, order[i + 1]) if i < len(order) - 1 else None
    ch = []
    if sg["type"] == "scene":
        if i == 0:
            ch.append("fade=t=in:st=0:d=1.2")
        elif pk == "fade":
            ch.append(f"fade=t=in:st=0:d={FADE}")
        if nk == "fade":
            ch.append(f"fade=t=out:st={sg['dur'] - FADE:.3f}:d={FADE}")
    if i == len(order) - 1:
        ch.append(f"fade=t=out:st={sg['dur'] - 1.6:.3f}:d=1.6")
    ch += ["fps=25", "settb=1/25"]
    fc.append(f"[{i}:v]{','.join(ch)}[s{i}]")
v = "[s0]"
acc = order[0]["dur"]
starts = [0.0]
for i in range(1, len(order)):
    k = kind(order[i - 1], order[i])
    if k == "dissolve":
        off = acc - DISS
        fc.append(f"{v}[s{i}]xfade=transition=fade:duration={DISS}:offset={off:.3f},fps=25,settb=1/25[j{i}]")
        starts.append(off)
        acc = off + order[i]["dur"]
    else:
        fc.append(f"{v}[s{i}]concat=n=2:v=1:a=0,fps=25,settb=1/25[j{i}]")
        starts.append(acc)
        acc += order[i]["dur"]
    v = f"[j{i}]"
pic = W / "picture.mp4"
print("join", len(order), "segments; expected", round(acc, 2), "s", flush=True)
run(FF + inputs + ["-filter_complex", ";".join(fc), "-map", v, "-an", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", str(pic)])

# ---- timeline.json ----
tl = dict(total=dur(pic), segments=[], clips=[])
for sg, st in zip(order, starts):
    rec = dict(type=sg["type"], scene=sg["scene"], start=round(st, 3), dur=round(sg["dur"], 3))
    tl["segments"].append(rec)
    p = st
    for it in sg["items"]:
        if it["card"]:
            tl["clips"].append(dict(key=it["key"], shot=it["shot"], card=True, P=round(p, 3), pic_len=round(sg["dur"], 3)))
            continue
        c = dict(key=it["key"], shot=it["shot"], file=str(it["file"]), scene=it["scene"], card=False, speech=it["speech"], speech_win=it["speech_win"],
                 P=round(p, 3), lead=it["lead"], pic_in=it["pic_in"], out=it["out"], tail=it["tail"], pic_len=round(it["real_len"], 3),
                 A=round(p + it["lead"] - it["pic_in"], 3))
        tl["clips"].append(c)
        p += it["real_len"]
(W / "timeline.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False), encoding="utf-8")
print("picture", pic, round(tl["total"], 1), "s", flush=True)
