"""Make first-frame stills (0 credits) for V004 shots through Flow's Agent mode (parallel batch), using the approved look references.
Usage: python tools/submit_frames_v004.py PROJECT SHOT [SHOT ...]    (max 50 shots)
Face references: approved look stills in characters/looks/ (Subhan plaid/26, Samreen loose/bun/27) or Flow characters for the rest.
Output: C:\\Users\\Irfan\\flow-mcp-out\\PROJECT\\scene-NN.* in the order given. Review each against the pick (tools/face_gate.py, tools/face_score.py).
"""
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLAN = {x["shot"]: x for x in json.loads((ROOT / "episodes/S01E01/FRAME_PLAN_V003.json").read_text(encoding="utf-8"))}
CAST = {x["shot"]: x["cast"] for x in json.loads((ROOT / "episodes/S01E01/FLOW_SHOTLIST_V004.json").read_text(encoding="utf-8"))}
L = ROOT / "characters" / "looks"
REFS = {  # name -> image (local file or asset:)
    "SUBHAN_LAB": "asset:SUBHAN_COLLEGE", "SAMREEN_LAB": "asset:SAMREEN_COLLEGE",
    "SUBHAN_PLAID": str(L / "CAND_SUBHAN_COLLEGE_PLAID_v1.jpeg"), "SUBHAN_26": str(L / "CAND_SUBHAN_26_v2.jpeg"),
    "SAMREEN_LOOSE": str(L / "CAND_SAMREEN_COLLEGE_LOOSE_v1.jpeg"), "SAMREEN_BUN": str(L / "CAND_SAMREEN_COLLEGE_TRACK_v1.jpeg"),
    "SAMREEN_27": str(L / "CAND_SAMREEN_27_v1.jpeg"),
    "REHAN": "asset:REHAN", "REHAN_PAST": "asset:REHAN_PAST", "AMMI": "asset:AMMI", "SHERA": "asset:SHERA", "SIDDIQUI": "asset:SIDDIQUI",
}


def names_for(shot, cast):
    sc = int(re.match(r"\d+", shot).group())
    out = []
    for c in cast:
        if c.startswith("SUBHAN"):
            out.append("SUBHAN_PLAID" if sc == 3 else "SUBHAN_LAB" if sc <= 4 else "SUBHAN_26")
        elif c.startswith("SAMREEN"):
            out.append("SAMREEN_LOOSE" if sc == 3 else "SAMREEN_BUN" if sc == 4 and shot not in ("4B",) else "SAMREEN_LAB" if sc <= 4 else "SAMREEN_27")
        elif c == "REHAN_PAST":
            out.append("REHAN_PAST")
        elif c.startswith("REHAN"):
            out.append("REHAN")
        elif c in ("AMMI", "SHERA", "SIDDIQUI"):
            out.append(c)
    seen = []
    for n in out:
        if n not in seen:
            seen.append(n)
    return seen[:3]


def main():
    project, *ids = sys.argv[1:]
    scenes, scene_refs = [], []
    for s in ids:
        p = PLAN[s]
        n = names_for(s, CAST[s])
        if not n:  # plan has no cast list: infer from refs names
            n = []
        scenes.append(p["frame_prompt"] + " Use the attached reference images for each named person's exact face; change nothing about their faces.")
        scene_refs.append(n)
    used = sorted({n for r in scene_refs for n in r})
    refs = [{"image": REFS[n], "name": n} for n in used]
    token = (Path(os.environ.get("FLOW_MCP_HOME") or (Path.home() / ".flow-mcp")) / "token").read_text().strip()
    body = {"project": project, "scenes": scenes, "references": refs, "scene_references": scene_refs, "aspect_ratio": "16:9"}
    req = urllib.request.Request("http://127.0.0.1:" + os.environ.get("FLOW_MCP_PORT", "8787") + "/api/agent", method="POST", data=json.dumps(body).encode(),
                                 headers={"content-type": "application/json", "x-flow-token": token})
    print(json.dumps(json.loads(urllib.request.urlopen(req, timeout=120).read()), indent=1)[:1500])
    for s, n in zip(ids, scene_refs):
        print(s, n)


if __name__ == "__main__":
    main()
