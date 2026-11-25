"""Build S01E01 FLOW_SHOTLIST_V003 (crisp 12-15 min cut) from V002, following screenplay_v2_crisp.md.

All V002 rules carry over, because prompts are taken from V002: one speaker per clip, look-based
speaker naming, silent-listener lines, the strong no-text negative, college/Rehan character IDs.
`edit_seconds` is the planned on-screen length (4-8 s). Veo 3.1 always renders 8 s, so the cost is per clip.
Run: python -I tools/make_shotlist_v003.py
"""
import json
from pathlib import Path

EP = Path(__file__).resolve().parent.parent / "episodes" / "S01E01"
V002 = {x["shot"]: x for x in json.loads((EP / "FLOW_SHOTLIST_V002.json").read_text(encoding="utf-8"))}

REUSE = {  # approved in the frames-first test (account A, 2026-11-18)
    "2D": ("renders/S01E01/frames_v001/2D_F_v001.png", "renders/S01E01/facetest_v002/2D_v002.mp4"),
    "2E1": ("renders/S01E01/frames_v001/2E1_F_v001.png", "renders/S01E01/facetest_v002/2E1_v002.mp4"),
    "2E2": ("renders/S01E01/frames_v001/2E2_F_v001.png", "renders/S01E01/facetest_v002/2E2_v002.mp4"),
    "3A1": ("renders/S01E01/frames_v001/3A1_F_v001.png", "renders/S01E01/facetest_v002/3A1_v002.mp4"),
    "3A2": ("renders/S01E01/frames_v001/3A2_F_v002.png", "renders/S01E01/facetest_v002/3A2_v003.mp4"),
}

# (V002 shot id, edit seconds)  — order = cut order
KEEP = [
    # SC01 cold open
    ("1A", 6), ("1B", 5), ("1C", 5), ("1D", 7), ("1E", 5), ("1F", 6),
    # SC02 lab
    ("2D", 8), ("2E1", 6), ("2E2", 6), ("2F", 8), ("2G", 8),
    # SC03 montage
    ("3A1", 7), ("3A2", 6), ("3B", 5), ("3D", 4), ("3F", 4),
    # SC04 rassi
    ("4A", 6), ("4B", 4), ("4C", 6), ("4D", 6), ("4E", 5), ("4F1", 5), ("4F2", 5), ("4G", 8),
    # SC05 padosi
    ("5A", 6), ("5B1", 6), ("5C2", 5), ("5C3", 5), ("5D", 4), ("5E", 4), ("5F", 7), ("5G2", 7),
    ("5H1", 4), ("5H2", 5), ("5I1", 5), ("5I2", 4), ("5I3", 6), ("5J1", 4), ("5J2", 5),
    # SC06 monitor
    ("6A1", 7), ("6A2", 5), ("6C", 6), ("6D", 6),
    # SC07 ring
    ("7A", 8), ("7C", 6), ("7D1", 5), ("7D2", 4), ("7E1", 4), ("7E2", 4), ("7F", 5),
    # SC08 parapet
    ("8A", 6), ("8B", 6), ("8C1", 8), ("8C2", 4), ("8D1", 8), ("8E", 6), ("8F1", 4), ("8F2", 4),
    ("8F3", 8), ("8G1", 8), ("8G2", 4), ("8H", 8), ("8I1", 5), ("8I2", 6), ("8J1", 5), ("8J2", 5),
    ("8K1", 6), ("8K2", 4), ("8K3", 5), ("8L", 8),
    # SC09 rishta pakka
    ("9A", 6), ("9B2", 6), ("9C", 8), ("9D", 8),
    # SC10 breakup
    ("10A1", 6), ("10B1", 6), ("10B2", 4), ("10C1", 5), ("10C2", 7), ("10D1", 5), ("10D3", 6),
    ("10E", 8), ("10F1", 6), ("10F2", 4), ("10G", 6), ("10H1", 4), ("10H2", 5), ("10I", 8),
    # SC11 ledge
    ("11A", 8), ("11B", 8), ("11C", 5), ("11D", 6),
]

# dialogue changed in screenplay_v2_crisp.md
LINE_EDITS = {
    "8E": ('"Nahi. Main tumse shaadi karna chahta hoon, Samreen."', '"Main tumse shaadi karna chahta hoon, Samreen."'),
    "8J2": ('"Baat ho gayi. Main bina tumhare nahi jee sakta, Samreen. Ye drama nahi hai."',
            '"Main bina tumhare nahi jee sakta, Samreen."'),
}
CARDS_SECONDS = 45  # main title ~12 s, two time cards ~3 s each, end card ~5 s, credits ~22 s

def main():
    out = []
    for sid, secs in KEEP:
        secs = min(8, secs + 2)  # let shots breathe: Veo renders 8 s anyway, so this costs nothing extra
        x = dict(V002[sid])
        p = x["prompt"]
        if sid in LINE_EDITS:
            old, new = LINE_EDITS[sid]
            assert old in p, (sid, "line not found")
            p = p.replace(old, new)
        if "coverage" in p:  # the old split hint names the V002 coverage count; keep it generic
            import re
            p = re.sub(r" \(This clip is coverage \d+ of \d+ of the exchange: only the line below is spoken\.\)",
                       " (Only the line below is spoken in this clip.)", p)
        x.update(prompt=p, edit_seconds=secs, gen_seconds=8, from_v002=sid)
        x.pop("seconds", None)
        if sid in REUSE:
            x["approved_first_frame"], x["approved_clip"] = REUSE[sid]
            x["status"] = "APPROVED (reuse)"
        else:
            x["status"] = "to make: frame first, then animate"
        out.append(x)
    (EP / "FLOW_SHOTLIST_V003.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    total = sum(x["edit_seconds"] for x in out) + CARDS_SECONDS
    new = sum(1 for x in out if x["shot"] not in REUSE)
    md = ["# S01E01 — Flow/Veo shot list V003 (crisp cut)", "",
          f"**{len(out)} clips ({new} still to make, {len(out) - new} approved and reused). Estimated runtime {total // 60}:{total % 60:02d}** "
          f"(clip edit lengths + {CARDS_SECONDS} s of cards). Built from `screenplay_v2_crisp.md` by `tools/make_shotlist_v003.py`; prompts are taken from V002, so all V002 rules apply.",
          "", "Workflow per clip: free first-frame still → review → animate with `first_frame` (Veo renders 8 s; trim to `edit_seconds`).",
          f"Cost estimate for the {new} new clips: Veo 3.1 Lite {new * 10} credits (~{round(new * 10 * 1.2)} with 20% re-rolls); Veo 3.1 Fast {new * 20} (~{round(new * 20 * 1.2)}).", ""]
    scene = None
    for x in out:
        if x["scene"] != scene:
            scene = x["scene"]
            md += [f"## {scene}", ""]
        md += [f"### {x['shot']} · edit {x['edit_seconds']}s · speaker: {x['speaker'] or '—'} · Flow characters: {', '.join(x['flow_characters'])} · {x['status']}",
               "", "```", x["prompt"], "```", ""]
    (EP / "FLOW_SHOTLIST_V003.md").write_text("\n".join(md), encoding="utf-8")
    print(len(out), "clips;", new, "new; runtime", f"{total // 60}:{total % 60:02d}")

if __name__ == "__main__":
    main()
