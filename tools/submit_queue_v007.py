r"""Submit shots from episodes/S01E01/FLOW_QUEUE_V008_ACCOUNT_B.json (prompt passed verbatim, Devanagari lines intact).
Usage: python -X utf8 tools/submit_queue_v007.py PROJECT SHOT [SHOT ...]   (account B: set FLOW_MCP_PORT=8788 FLOW_MCP_HOME=C:\Users\Irfan\.flow-mcp-B first)
First frame = the local still named in the queue, looked up in renders/S01E01/frames_v0*/ (account A machine) or ACCOUNT_B_PACK/stills/.
Each clip: Veo 3.1 Lite, 10 credits, max_credits 10. Only run after Claude has logged the balance and the user/coordinator said go."""
import glob, json, os, sys, urllib.request
from pathlib import Path
R = Path(__file__).resolve().parent.parent
Q = {x["shot"]: x for x in json.loads((R / ("episodes/S01E01/" + os.environ.get("QUEUE", "FLOW_QUEUE_V008_ACCOUNT_B.json"))).read_text(encoding="utf-8"))}
# Veo 3.1 Lite has no duration picker (fixed 8 s, 10 credits): give every clip a timed beat plan instead (user 2026-11-19)
TIMING = (" Timing: the action and any spoken line finish by about 6.5 seconds, then the frame settles into a calm held pose for the rest of the clip; "
          "nothing is cut off mid-word or mid-gesture; the clip opens exactly as in the first frame (same pose, screen direction and light).")
def find(name):
    n = Path(name).name
    for pat in (str(R / "renders/S01E01/frames_v0*" / n), str(R.parent / "ACCOUNT_B_PACK/stills" / n)):
        g = glob.glob(pat)
        if g: return g[0]
project, *ids = sys.argv[1:]
scenes = []
for s in ids:
    fr = find(Q[s]["still"])
    if not fr: print("NO FRAME", s); continue
    scenes.append({"type": "video", "model": "Veo 3.1 - Lite", "max_credits": 10, "retries": 1, "aspect_ratio": "16:9", "first_frame": fr, "prompt": Q[s]["prompt"] + TIMING + os.environ.get("EXTRA", "")})
    print(s, "->", fr)
if scenes:
    token = (Path(os.environ.get("FLOW_MCP_HOME") or (Path.home() / ".flow-mcp")) / "token").read_text().strip()
    req = urllib.request.Request("http://127.0.0.1:" + os.environ.get("FLOW_MCP_PORT", "8787") + "/api/generate", method="POST",
                                 data=json.dumps({"project": project, "scenes": scenes}).encode(), headers={"content-type": "application/json", "x-flow-token": token})
    for j in json.loads(urllib.request.urlopen(req, timeout=60).read()).get("jobs", []): print(j["id"], j["status"], j["scene"])
