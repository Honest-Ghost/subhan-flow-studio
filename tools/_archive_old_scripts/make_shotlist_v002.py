"""Build S01E01 FLOW_SHOTLIST_V002 (.json + .md) from V001 without touching V001.

V002 rules:
 (a) speaker named by look + screen position, not by name alone
 (b) every non-speaking on-screen person: "lips closed, not speaking"
 (c) max one speaker per clip; multi-speaker shots split into shot/reverse-shot (2E -> 2E1, 2E2)
 (d) strong no-text negative; quoted signage in the set turned into lettering-free props
 (e) dialogue lines copied verbatim
Run: python -I tools/make_shotlist_v002.py
"""
import json
import re
from pathlib import Path

EP = Path(__file__).resolve().parent.parent / "episodes" / "S01E01"
SRC = EP / "FLOW_SHOTLIST_V001.json"

NEG_OLD = "No subtitles, no on-screen text unless specified,"
NEG_NEW = ("No subtitles, no captions, no on-screen text, no lower thirds, no letters anywhere in frame{exc}, "
           "no burned-in dialogue text,")

BASE = {  # look-based handle for each character, era detail comes from the wardrobe clause
    "SUBHAN": "the curly-haired young man",
    "SAMREEN": "the young woman with long black hair",
    "REHAN": "the broad-shouldered bearded man",
    "AMMI": "the frail grey-haired older woman",
    "PROFESSOR MALHOTRA": "the older professor in half-moon glasses",
    "SHERA": "the moustached man in the grey security uniform",
    "MRS. SIDDIQUI": "the middle-aged woman in the printed salwar suit",
}
SPEAKER_KEY = {"Subhan": "SUBHAN", "Samreen": "SAMREEN", "Rehan": "REHAN", "Ammi": "AMMI",
               "Malhotra": "PROFESSOR MALHOTRA", "Shera": "SHERA", "Siddiqui": "MRS. SIDDIQUI"}
GENDER = {"SUBHAN": "male", "REHAN": "male", "PROFESSOR MALHOTRA": "male", "SHERA": "male",
          "SAMREEN": "female", "AMMI": "female", "MRS. SIDDIQUI": "female"}
OFFSCREEN = {"Commentator": "An off-screen male commentator's voice over a crackly hall PA",
             "Neighbour 2": "An older neighbour woman standing just off the edge of frame",
             "Ammi (Voice Note)": "Ammi's frail elderly female voice, heard from a phone voice note (nobody on screen moves their lips)"}
COLLEGE_CAST = {"SUBHAN_COLLEGE": "SUBHAN_COLLEGE", "SAMREEN_COLLEGE": "SAMREEN_COLLEGE"}


def split_prompt(p):
    pre, rest = p.split("Characters: ", 1)
    chars, rest = rest.split(" Setting: ", 1)
    setting, rest = rest.split(" Action: ", 1)
    m = re.search(r" Dialogue: | Camera: ", rest)
    action = rest[:m.start()] if m else rest
    rest = rest[m.start():] if m else ""
    dialogue = ""
    if rest.startswith(" Dialogue: "):
        dialogue, rest = rest[len(" Dialogue: "):].split(" Camera: ", 1)
    else:
        rest = rest[len(" Camera: "):]
    camera, neg = rest.split(" No subtitles", 1)
    return pre, chars, setting, action, dialogue, camera.strip(), "No subtitles" + neg


def parse_chars(block):
    out = {}
    for m in re.finditer(r"([A-Z][A-Z .]+?)(?: \(hand only\))?: (.*?)(?= [A-Z][A-Z .]+?(?: \(hand only\))?: |$)", block):
        out[m.group(1).strip()] = m.group(2).strip()
    return out


def handle(name, desc):
    base = BASE.get(name, "the " + name.lower())
    w = re.search(r"wearing (?:a |an )?([^,.]+)", desc)
    extra = ""
    if name == "SAMREEN" and "braid" in desc:
        base = "the young woman with a single long braid"
    if name == "SAMREEN" and "pinned up" in desc:
        base = "the young woman with her hair pinned up"
    if w:
        extra = " in the " + w.group(1).strip()
    return base + extra


def parse_dialogue(d):
    lines = re.findall(r'(\w[\w .()]*?) says: "(.*?)"', d)
    voices = dict(re.findall(r"(\w+) speaks (.*?)\.(?= [A-Z]|$)", d))
    return lines, voices


def clean_setting(s):
    return re.sub(r"(chart|poster|sign|banner|board|notice) '([^']+)'",
                  r"\1 showing a simple \2 diagram with no readable lettering", s)


def build():
    shots = json.loads(SRC.read_text(encoding="utf-8"))
    positions = {}  # scene -> {name: LEFT/RIGHT}
    out = []
    for s in shots:
        p0 = s["prompt"].replace("heavy-set and broad-shouldered, thick neck",
                                 "fit athletic build, broad shoulders, lean waist, angular face with sharp jawline")  # Rehan build locked 2026-11-18
        pre, chars, setting, action, dialogue, camera, neg = split_prompt(p0)
        cmap = parse_chars(chars)
        onscreen = [n for n in cmap if "hand only" not in chars.split(n + " ", 1)[-1][:12]]
        sc = positions.setdefault(s["scene"], {})
        leads = [n for n in onscreen if n in ("SUBHAN", "SAMREEN", "REHAN")]
        for n in leads:
            if n not in sc:
                used = [v for k, v in sc.items() if k in ("SUBHAN", "SAMREEN", "REHAN")]
                sc[n] = "LEFT" if "LEFT" not in used else ("RIGHT" if "RIGHT" not in used else "CENTRE")
        sc = dict(sc)  # per-shot copy: only leads keep a scene-wide screen side
        others = [n for n in onscreen if n not in sc]
        for i, n in enumerate(others):
            sc[n] = "CENTRE background" if leads else (["LEFT", "RIGHT"][i] if len(others) > 1 else "CENTRE")
        lines, voices = parse_dialogue(dialogue)
        needs_text = bool(re.search(r"\b(reads|text|caption|screen shows|message)\b", action, re.I))
        exc = " except the exact insert text described in the action" if needs_text else ""
        neg2 = neg.replace(NEG_OLD, NEG_NEW.format(exc=exc), 1)
        fc = [COLLEGE_CAST.get(c, None) for c in s["cast"]]
        flow_chars = sorted({x for x in fc if x}) or s["flow_characters"]
        if any(c in COLLEGE_CAST for c in s["cast"]):
            flow_chars = sorted({COLLEGE_CAST[c] for c in s["cast"] if c in COLLEGE_CAST})
        if "REHAN_PAST" in s["cast"]:
            flow_chars = sorted((set(flow_chars) - {"REHAN"}) | {"REHAN_PAST"})
        def who(n):
            return f"{handle(n, cmap[n])} on the {sc.get(n, 'CENTRE')} of frame ({n.title()})"
        staging = ("Staging: " + "; ".join(who(n) for n in onscreen) + ".") if len(onscreen) > 1 else ""
        groups = [[ln] for ln in lines] if len(lines) > 1 else [lines]
        for k, grp in enumerate(groups, 1):
            shot_id = s["shot"] + (str(k) if len(groups) > 1 else "")
            parts = [pre.rstrip(), "Characters: " + chars, "Setting: " + clean_setting(setting)]
            if staging:
                parts.append(staging)
            act = action.strip()
            if len(groups) > 1:
                act += f" (This clip is coverage {k} of {len(groups)} of the exchange: only the line below is spoken.)"
            parts.append("Action: " + act)
            dl = []
            speaker_key = None
            for spk, text in grp:
                key = SPEAKER_KEY.get(spk)
                if key and key in cmap:
                    speaker_key = key
                    v = voices.get(spk, "")
                    vtxt = f" in a {GENDER.get(key, '')} voice, {v}" if v else f" in a {GENDER.get(key, '')} voice"
                    dl.append(f"Dialogue: {who(key)} is the ONLY person speaking{vtxt}, and says: \"{text}\"")
                else:
                    src = OFFSCREEN.get(spk, f"An off-screen voice ({spk})")
                    dl.append(f"Dialogue: {src} says: \"{text}\"")
            for n in onscreen:
                if n != speaker_key and (grp or dialogue):
                    h = handle(n, cmap[n]); dl.append(f"{h[0].upper() + h[1:]} ({n.title()}) keeps lips closed and is not speaking.")
            if dl:
                parts.append(" ".join(dl))
            cam = camera
            if len(groups) > 1 and speaker_key:
                other = [n for n in onscreen if n != speaker_key]
                cam = (f"over-the-shoulder medium close-up favouring {handle(speaker_key, cmap[speaker_key])} on the "
                       f"{sc.get(speaker_key, 'CENTRE')} of frame, face to camera, lips clearly visible"
                       + (f"; {handle(other[0], cmap[other[0]])} soft in the foreground, mouth closed" if other else "")
                       + "; keep screen direction" + ("; handheld" if "handheld" in camera.lower() else "") + ".")
            parts.append("Camera: " + cam.rstrip(".") + ".")
            parts.append(neg2)
            out.append({
                "shot": shot_id, "from_v001": s["shot"], "scene": s["scene"],
                "seconds": 8 if len(groups) > 1 else s["seconds"],
                "cast": s["cast"], "flow_characters": flow_chars,
                "speaker": grp[0][0] if grp else None,
                "positions": {n.title(): sc[n] for n in onscreen if n in sc},
                "prompt": " ".join(p.strip() for p in parts),
            })
    return out


def main():
    out = build()
    (EP / "FLOW_SHOTLIST_V002.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    total = sum(x["seconds"] for x in out)
    md = [f"# S01E01 — Flow/Veo shot list V002", "",
          f"**{len(out)} clips, {total // 60}m{total % 60:02d}s raw.** Built from V001 by `tools/make_shotlist_v002.py`.",
          "Rules: one speaker per clip (multi-speaker shots split into shot/reverse-shot, e.g. 2E -> 2E1/2E2); "
          "speaker named by look and screen side; every other on-screen person has lips closed; "
          "strong no-text negative; dialogue verbatim. College shots attach Flow characters SUBHAN_COLLEGE / SAMREEN_COLLEGE.",
          "Preferred workflow: free first-frame still -> review -> animate with first_frame.", ""]
    scene = None
    for x in out:
        if x["scene"] != scene:
            scene = x["scene"]
            md += [f"## {scene}", ""]
        md += [f"### {x['shot']} · {x['seconds']}s · speaker: {x['speaker'] or '—'} · Flow characters: {', '.join(x['flow_characters'])}",
               "", "```", x["prompt"], "```", ""]
    (EP / "FLOW_SHOTLIST_V002.md").write_text("\n".join(md), encoding="utf-8")
    print(len(out), "clips,", total, "s")


if __name__ == "__main__":
    main()
