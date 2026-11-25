"""Submit FLOW_SHOTLIST_V004 clips to the local flow-mcp queue (same HTTP API the MCP tools use).
Usage: python tools/submit_v004.py PROJECT SHOT [SHOT ...]
Each shot is animated on Veo 3.1 Lite (10 credits, max_credits 10) from its newest non-rejected first-frame still in
renders/S01E01/frames_v0*/ (or the frame named in the shot list). Prints job ids; clips land in C:\\Users\\Irfan\\flow-mcp-out\\PROJECT\\scene-NN.mp4
in the order given. Nothing is submitted if a shot has no frame.
"""
import glob
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from animate_prompt_v004 import animate_prompt  # noqa: E402

SHOTS = {x["shot"]: x for x in json.loads((ROOT / "episodes/S01E01/FLOW_SHOTLIST_V004.json").read_text(encoding="utf-8"))}
SHOTS.update({x["shot"]: x for x in json.loads((ROOT / "episodes/S01E01/FLOW_SHOTLIST_V005.json").read_text(encoding="utf-8")) if x.get("kind") == "new"})  # merged V005 lines win
if os.environ.get("V006"):  # Hindi prompts (Devanagari lines) from FLOW_SHOTLIST_V006
    for _x in json.loads((ROOT / "episodes/S01E01/FLOW_SHOTLIST_V006.json").read_text(encoding="utf-8")):
        if _x.get("prompt_hi"):
            _p = _x["prompt_hi"]
            SHOTS[_x["shot"]] = dict(_x, prompt=_p, _final=_p.startswith("Animate this exact frame"))
OVERRIDE = {  # shots where the V003 'approved' frame is the right one or lives outside frames_v0*
    "2D": "renders/S01E01/frames_v001/2D_F_v001.png", "2E1": "renders/S01E01/frames_v001/2E1_F_v001.png",
    "2E2": "renders/S01E01/frames_v001/2E2_F_v001.png",
}


def frame_for(shot):
    if shot in OVERRIDE:
        return str((ROOT / OVERRIDE[shot]))
    c = []
    for f in glob.glob(str(ROOT / "renders/S01E01/frames_v0*" / f"{shot}_F_v*")):
        n = Path(f).name
        if "REJECTED" in n or "HOLD" in n:
            continue
        m = re.search(r"_v(\d+)", n)
        c.append((int(m.group(1)), f))
    return sorted(c)[-1][1] if c else None


REHAN_V = "a deep, slow male bass-baritone, polite on the surface, speaks clear Indian English with a light Delhi accent, natural pace"
SAM_V = "a clear warm female alto, precise and controlled, speaks clear Indian English with a light Delhi accent, natural pace"
INJECT = {  # shots that were silent inserts or need a merged line: dialogue sentence inserted before 'Camera:'
    "6D": (" Dialogue: the broad-shouldered bearded man in the off-white kurta-pyjama (Rehan) is the ONLY person speaking, in a male voice, "
           + REHAN_V + ', and says: "Make it six. They are paying." Acting: eyes on the CCTV monitors, bored and cold, a slow look at the '
           "bottom-right screen showing a woman's door; natural lip movement matching each English word."),
}


def with_inject(shot, p):
    if shot == "8A":  # no readable on-screen text in generated video
        import re as _re
        p = _re.sub(r"on screen: '[^']*'", "the screen glows with a new message (no readable text)", p)
    if shot not in INJECT:
        return p
    i = p.find(" Camera:")
    return (p[:i] + INJECT[shot] + p[i:]) if i >= 0 else p + INJECT[shot]


def main():
    project, *ids = sys.argv[1:]
    scenes, missing = [], []
    for s in ids:
        fr = frame_for(s)
        if not fr:
            missing.append(s)
            continue
        scenes.append({"type": "video", "model": "Veo 3.1 - Lite", "max_credits": 10, "retries": 1, "aspect_ratio": "16:9",
                       "first_frame": fr, "prompt": (SHOTS[s]["prompt"] if SHOTS[s].get("_final") else with_inject(s, animate_prompt(SHOTS[s]["prompt"]))) + os.environ.get("EXTRA", "")})
        print(s, "->", fr)
    if missing:
        print("NO FRAME for:", missing)
    if not scenes:
        return
    token = (Path(os.environ.get("FLOW_MCP_HOME") or (Path.home() / ".flow-mcp")) / "token").read_text().strip()
    req = urllib.request.Request("http://127.0.0.1:" + os.environ.get("FLOW_MCP_PORT", "8787") + "/api/generate", method="POST",
                                 data=json.dumps({"project": project, "scenes": scenes}).encode(),
                                 headers={"content-type": "application/json", "x-flow-token": token})
    out = json.loads(urllib.request.urlopen(req, timeout=60).read())
    for j in out.get("jobs", []):
        print(j["id"], j["status"], j["scene"])


if __name__ == "__main__":
    main()
