r"""Reconcile a Flow account's video library with the local project (run after EVERY batch).
Lists every video in the open Flow project (flow_assets) and flags:
  - orphans: library videos whose title is NOT a renamed 'S01E01_...-scene-NN' item (Flow's own auto title, e.g. 'Man nods and speaks'),
    which usually means the Studio marked the job failed/timed out although Flow finished a tile, so nothing was downloaded;
  - missing locally: renamed library videos (S01E01_epX_batchNN-scene-NN) that have no scene-NN.mp4 under flow-mcp-out.
With --download it fetches each orphan one by one into flow-mcp-out/S01E01_orphan_NN (failed tiles have no Download item and are skipped).
Usage: python -X utf8 tools/reconcile_flow.py [--port 8788] [--home ~/.flow-mcp-B] [--download]
Never deletes anything in Flow, never touches watermarks."""
import argparse, glob, json, os, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import flowb

ap = argparse.ArgumentParser()
ap.add_argument("--port", default="8788")
ap.add_argument("--home", default=str(Path.home() / ".flow-mcp-B"))
ap.add_argument("--download", action="store_true")
a = ap.parse_args()
OUT = Path(os.environ.get("FLOW_MCP_OUT", str(Path.home() / "flow-mcp-out")))

assets = flowb.call("assets", {}, port=a.port, home=a.home, timeout=400)
vids = [x["name"] for x in assets if x.get("kind") == "video"]
have = {(d.name, f.stem) for d in OUT.glob("S01E01_*") for f in d.glob("scene-*.mp4")}
renamed = re.compile(r"^(S01E01_.+)-scene-(\d+)$")
orph, missing = [], []
for v in vids:
    m = renamed.match(v)
    if m:
        if (m.group(1), "scene-" + m.group(2)) not in have:
            missing.append(v)
    else:
        orph.append(v)
print(f"library videos: {len(vids)}; renamed: {len(vids) - len(orph)}; auto-titled (possible orphans): {len(orph)}; renamed but not local: {len(missing)}")
for v in orph:
    print("ORPHAN?", v)
for v in missing:
    print("NOT LOCAL", v)
if a.download:
    for i, t in enumerate(orph, 1):
        r = flowb.call("download", {"project": f"S01E01_orphan_{i:02d}", "assets": [t], "quality": "original"}, port=a.port, home=a.home, timeout=400)
        print(i, t, "->", ("downloaded " + str(r.get("files"))) if "files" in r else "no downloadable media (failed tile): " + str(r.get("body", ""))[:90])
