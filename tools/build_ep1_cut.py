r"""Build the EP1 release cut from renders/S01E01/FINAL_FOR_REVIEW into renders/S01E01/EP1_CUT/EP1_v1.mp4 (+ EDL).
Steps: per-clip prep (1280x720, 25 fps, mild grade, loudness gain), per-scene assembly with 120 ms video+audio crossfades,
a synthetic room-tone bed per scene, a low drone under cards, a synthetic cough at 9C5b, scene joins (fade through black at cards,
0.5 s dissolve at place changes), title and end cards, a final two-pass loudnorm. No music (song slots stay clean), no downloads.
Watermarks are untouched: no crop, no vignette, no grain.
Run: python -X utf8 tools/build_ep1_cut.py"""
import json, re, subprocess, sys
from pathlib import Path

R = Path(__file__).resolve().parent.parent / "renders/S01E01"
SRC = R / "FINAL_FOR_REVIEW"
OUT = R / "EP1_CUT"
W = OUT / "_work"
W.mkdir(parents=True, exist_ok=True)
FF = ["ffmpeg", "-y", "-loglevel", "error", "-nostats"]
XD = 0.12      # within-scene crossfade (video + audio)
DISS = 0.5     # place-change dissolve
FADE = 0.4     # fade through black at cards
SPEECH_LUFS, AMB_LUFS = -16.0, -27.0
TRIM = {"09_2E2": 7.25}  # first line only (the take repeats it from 7.46 s)
GRADE = {"35_7C": ",colorbalance=rs=0.05:gs=0.01:bs=-0.06"}  # warm the cool dusk to match 7E1/7E2


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        print(" ".join(map(str, cmd))[:300]); print(r.stderr[-1500:]); sys.exit(1)
    return r


def dur(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]).stdout.strip())


def lufs(f):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
    return float(m[-1]) if m else -70.0


# ---------- segments in story order ----------
files = sorted(SRC.glob("[0-9][0-9]_*.mp4"))
items = []
for f in files:
    m = re.match(r"^(\d+)_(CARD_[A-Z0-9]+|[0-9]+[A-Za-z0-9]*)_(.+)\.mp4$", f.name)
    num, shot, tag = m.groups()
    card = shot.startswith("CARD_")
    scene = None if card else int(re.match(r"\d+", shot).group())
    speech = ("HINDI" in tag) and ("NO_SPEECH" not in tag)
    items.append(dict(file=f, key=f"{num}_{shot}", shot=shot, tag=tag, card=card, scene=scene, speech=speech))

segs = []  # [{'type': 'scene'|'card', 'items': [...], 'scene': n}]
for it in items:
    if it["card"]:
        segs.append(dict(type="card", items=[it], scene=None))
    elif segs and segs[-1]["type"] == "scene" and segs[-1]["scene"] == it["scene"]:
        segs[-1]["items"].append(it)
    else:
        segs.append(dict(type="scene", items=[it], scene=it["scene"]))

# ---------- synthetic sound ----------
def synth():
    def mk(name, args):
        p = W / name
        if not p.exists():
            run(FF + args + [str(p)])
        return p
    beds = {
        "indoor": mk("bed_indoor.wav", ["-f", "lavfi", "-i", "anoisesrc=d=200:c=brown:a=0.5:r=48000", "-af", "lowpass=f=500,highpass=f=40,volume=-27dB,aformat=channel_layouts=stereo"]),
        "outdoor": mk("bed_outdoor.wav", ["-f", "lavfi", "-i", "anoisesrc=d=200:c=pink:a=0.5:r=48000", "-af", "bandpass=f=1200:w=2,tremolo=f=0.15:d=0.5,volume=-31dB,aformat=channel_layouts=stereo"]),
        "night": mk("bed_night.wav", ["-f", "lavfi", "-i", "anoisesrc=d=200:c=pink:a=0.5:r=48000", "-af", "bandpass=f=500:w=2,tremolo=f=0.2:d=0.6,volume=-30dB,aformat=channel_layouts=stereo"]),
    }
    drone = mk("drone.wav", ["-f", "lavfi", "-i", "sine=f=55:d=6:r=48000", "-f", "lavfi", "-i", "sine=f=82.4:d=6:r=48000", "-filter_complex",
                             "[0][1]amix=inputs=2:normalize=0,lowpass=f=300,volume=-24dB,afade=t=in:d=1.2,afade=t=out:st=2.2:d=1.6,aformat=channel_layouts=stereo"])
    cough = mk("cough.wav", ["-f", "lavfi", "-i", "anoisesrc=d=0.16:c=pink:a=0.9:r=48000", "-f", "lavfi", "-i", "anoisesrc=d=0.26:c=pink:a=0.8:r=48000", "-filter_complex",
                             "[0]highpass=f=250,lowpass=f=2800,afade=t=in:d=0.01,afade=t=out:st=0.09:d=0.07[a];[1]highpass=f=180,lowpass=f=2200,afade=t=in:d=0.02,afade=t=out:st=0.14:d=0.12,adelay=280|280[b];"
                             "[a][b]amix=inputs=2:normalize=0,volume=-13dB,aformat=channel_layouts=stereo"])
    return beds, drone, cough


beds, drone, cough = synth()
BED = {1: "indoor", 2: "indoor", 3: "outdoor", 4: "indoor", 5: "indoor", 6: "indoor", 7: "outdoor", 8: "night", 9: "indoor", 10: "outdoor", 11: "night"}

# ---------- prep each clip ----------
log = []
for it in items:
    f = it["file"]
    pf = W / f"p_{it['key']}.mp4"
    it["prep"] = pf
    if it["card"]:
        gain = 0.0
    else:
        L = lufs(f)
        tgt = SPEECH_LUFS if it["speech"] else AMB_LUFS
        gain = max(-14.0, min(12.0, tgt - L)) if L > -60 else 0.0
        it["lufs_raw"] = round(L, 1)
    it["gain"] = round(gain, 1)
    extra = ""
    for k, v in GRADE.items():
        if it["key"].startswith(k):
            extra = v
    cmd = FF + ["-i", str(f)]
    if it["key"][:6] in TRIM:
        cmd += ["-t", str(TRIM[it["key"][:6]])]
    cmd += ["-vf", f"scale=1280:720:flags=lanczos,fps=25,eq=contrast=1.02:saturation=1.03{extra},format=yuv420p",
            "-af", f"volume={gain}dB,alimiter=limit=0.9,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo",
            "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", str(pf)]
    if not pf.exists():
        run(cmd)
    it["dur"] = dur(pf)
    print("prep", it["key"], "gain", it["gain"], "dur", round(it["dur"], 2), flush=True)

# 9C5b: add the synthetic cough at 0.6 s
for it in items:
    if it["shot"] == "9C5b":
        pf = it["prep"]
        pc = W / "p_9C5b_cough.mp4"
        run(FF + ["-i", str(pf), "-i", str(cough), "-filter_complex", "[1]adelay=600|600[c];[0:a][c]amix=inputs=2:duration=first:normalize=0[a]",
                  "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(pc)])
        it["prep"] = pc

# ---------- build each scene ----------
def chain(paths, durs, d, out, bed=None, drone_under=False):
    """xfade/acrossfade chain of clips, optionally with a room-tone bed or a drone mixed under."""
    n = len(paths)
    inputs = []
    for p in paths:
        inputs += ["-i", str(p)]
    fc = []
    if n == 1:
        v, a = "[0:v]", "[0:a]"
        total = durs[0]
    else:
        v, a = "[0:v]", "[0:a]"
        acc = durs[0]
        for i in range(1, n):
            off = acc - d
            fc.append(f"{v}[{i}:v]xfade=transition=fade:duration={d}:offset={off:.3f}[v{i}]")
            fc.append(f"{a}[{i}:a]acrossfade=d={d}:c1=tri:c2=tri[a{i}]")
            v, a = f"[v{i}]", f"[a{i}]"
            acc = off + durs[i]
        total = acc
    extra_in = []
    if bed:
        extra_in = ["-stream_loop", "-1", "-i", str(bed)]
        idx = n
        fc.append(f"[{idx}:a]atrim=0:{total:.3f},afade=t=in:d=0.8,afade=t=out:st={max(total-0.8,0):.3f}:d=0.8[bd]")
        fc.append(f"{a}[bd]amix=inputs=2:duration=first:normalize=0[am]")
        a = "[am]"
    if drone_under:
        extra_in = ["-i", str(drone_under)]
        idx = n
        fc.append(f"[{idx}:a]atrim=0:{total:.3f}[dr]")
        fc.append(f"{a}[dr]amix=inputs=2:duration=first:normalize=0[am]")
        a = "[am]"
    if not fc:
        cmd = FF + inputs + ["-map", "0:v", "-map", "0:a"]
    else:
        cmd = FF + inputs + extra_in + ["-filter_complex", ";".join(fc), "-map", v if v.startswith("[v") else "0:v", "-map", a]
    cmd += ["-c:v", "libx264", "-crf", "14", "-preset", "fast", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", str(out)]
    run(cmd)
    return total


seg_files = []
for si, sg in enumerate(segs):
    out = W / f"seg_{si:02d}.mp4"
    paths = [i["prep"] for i in sg["items"]]
    durs = [dur(p) for p in paths]
    if sg["type"] == "card":
        total = chain(paths, durs, XD, out, drone_under=drone)
    else:
        total = chain(paths, durs, XD, out, bed=beds[BED[sg["scene"]]])
    sg["file"] = out
    sg["dur"] = dur(out)
    sg["cum"] = []
    t = 0.0
    for i, it in enumerate(sg["items"]):
        sg["cum"].append((it["key"], round(t, 2)))
        t += durs[i] - XD
    print("scene seg", si, sg["type"], sg["scene"], round(sg["dur"], 1), flush=True)
    # title card after the cold open (scene 1)
    seg_files.append(sg)
    if sg["type"] == "scene" and sg["scene"] == 1:
        tp = W / "p_title.mp4"
        run(FF + ["-loop", "1", "-framerate", "25", "-t", "3.6", "-i", str(W / "title.png"), "-i", str(drone), "-filter_complex",
                  "[0:v]scale=1280:720,format=yuv420p,zoompan=z='1+0.0004*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=25,fade=t=in:st=0:d=0.8,fade=t=out:st=2.8:d=0.8[v];[1:a]atrim=0:3.6,aformat=channel_layouts=stereo[a]",
                  "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "14", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(tp)])
        seg_files.append(dict(type="title", file=tp, dur=dur(tp), items=[dict(key="TITLE")], cum=[("TITLE", 0.0)], scene=None))

# end card
ep = W / "p_end.mp4"
run(FF + ["-loop", "1", "-framerate", "25", "-t", "4.0", "-i", str(W / "end.png"), "-i", str(drone), "-filter_complex",
          "[0:v]scale=1280:720,format=yuv420p,zoompan=z='1+0.0004*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=25,fade=t=in:st=0:d=0.8,fade=t=out:st=3.0:d=1.0[v];[1:a]atrim=0:4.0,afade=t=out:st=3:d=1,aformat=channel_layouts=stereo[a]",
          "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "14", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", str(ep)])
seg_files.append(dict(type="end", file=ep, dur=dur(ep), items=[dict(key="END")], cum=[("END", 0.0)], scene=None))

# ---------- join segments ----------
def kind(a, b):
    ta, tb = a["type"], b["type"]
    if ta in ("card", "title", "end") or tb in ("card", "title", "end"):
        return "fade"
    return "dissolve"


inputs, fc = [], []
for sg in seg_files:
    inputs += ["-i", str(sg["file"])]
# apply fades through black around cards by trimming with fade filters on the scene sides
vlab, alab = [], []
for i, sg in enumerate(seg_files):
    prev_k = kind(seg_files[i - 1], sg) if i > 0 else None
    next_k = kind(sg, seg_files[i + 1]) if i < len(seg_files) - 1 else None
    vf, af = f"[{i}:v]", f"[{i}:a]"
    chain_v = []
    chain_a = []
    if sg["type"] == "scene":
        if prev_k == "fade":
            chain_v.append(f"fade=t=in:st=0:d={FADE}")
            chain_a.append(f"afade=t=in:d={FADE}")
        if next_k == "fade":
            chain_v.append(f"fade=t=out:st={sg['dur']-FADE:.3f}:d={FADE}")
            chain_a.append(f"afade=t=out:st={sg['dur']-FADE:.3f}:d={FADE}")
    chain_v.append("fps=25")
    chain_v.append("settb=1/25")
    fc.append(f"{vf}{','.join(chain_v)}[sv{i}]")
    fc.append(f"{af}{','.join(chain_a) if chain_a else 'anull'}[sa{i}]")
v, a = "[sv0]", "[sa0]"
acc = seg_files[0]["dur"]
starts = [0.0]
for i in range(1, len(seg_files)):
    k = kind(seg_files[i - 1], seg_files[i])
    if k == "dissolve":
        off = acc - DISS
        fc.append(f"{v}[sv{i}]xfade=transition=fade:duration={DISS}:offset={off:.3f},fps=25,settb=1/25[jv{i}]")
        fc.append(f"{a}[sa{i}]acrossfade=d={DISS}:c1=tri:c2=tri[ja{i}]")
        acc = off + seg_files[i]["dur"]
        starts.append(off)
    else:
        fc.append(f"{v}[sv{i}]concat=n=2:v=1:a=0,fps=25,settb=1/25[jv{i}]")
        fc.append(f"{a}[sa{i}]concat=n=2:v=0:a=1[ja{i}]")
        starts.append(acc)
        acc += seg_files[i]["dur"]
    v, a = f"[jv{i}]", f"[ja{i}]"
joined = W / "joined.mp4"
print("joining", len(seg_files), "segments, expected", round(acc, 1), "s", flush=True)
run(FF + inputs + ["-filter_complex", ";".join(fc), "-map", v, "-map", a, "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p",
                   "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", str(joined)])

# ---------- final loudness (two-pass) ----------
p1 = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(joined), "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
j = json.loads(re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", p1.stderr, re.S).group(0))
final = OUT / "EP1_v1.mp4"
ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
run(FF + ["-i", str(joined), "-c:v", "copy", "-af", ln + ",aresample=48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(final)])
print("loudness before", j["input_i"], "LUFS ->", "-16 target; file", final, round(dur(final), 1), "s")

# ---------- EDL ----------
rows = ["# EP1_v1 cuts list (final timeline)", "", "| time | segment | clip | note |", "|---|---|---|---|"]
for sg, st in zip(seg_files, starts):
    for key, t in sg["cum"]:
        T = st + t
        mm, ss = int(T // 60), T % 60
        it = next((x for x in items if x["key"] == key), None)
        note = ""
        if it:
            note = f"gain {it['gain']} dB" + (", speech" if it["speech"] else "")
        rows.append(f"| {mm:02d}:{ss:05.2f} | {sg['type']}{'' if sg['scene'] is None else ' SC' + str(sg['scene'])} | {key} | {note} |")
rows += ["", f"Runtime {dur(final)/60:.2f} min. Loudness before final pass: {j['input_i']} LUFS, true peak {j['input_tp']} dB; final target -16 LUFS / -1.5 dBTP.",
         "Joins: scene to card = 0.4 s fade through black; scene to scene (place change) = 0.5 s dissolve; inside scenes 0.12 s video+audio crossfades.",
         "Added sound: synthetic room-tone bed per scene, a low drone under cards, a synthetic cough at 9C5b (0.6 s). No music, no downloads."]
(OUT / "EP1_v1_cuts_list.md").write_text("\n".join(rows), encoding="utf-8")
print("done")
