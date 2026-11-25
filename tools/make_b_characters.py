import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import flowb
R = Path(__file__).resolve().parent.parent.parent / "ACCOUNT_B_PACK"
spec = json.loads((R / "B_CHARACTERS.json").read_text(encoding="utf-8"))
only = sys.argv[1:]
for x in spec:
    if only and x["flow_character"] not in only: continue
    img = str(R / x["image"])
    print("creating", x["flow_character"], x["voice_preset"], flush=True)
    r = flowb.call("character", {"name": x["flow_character"], "image": img, "voice": x["voice_preset"]}, timeout=1200)
    print(json.dumps(r, ensure_ascii=False)[:400], flush=True)
