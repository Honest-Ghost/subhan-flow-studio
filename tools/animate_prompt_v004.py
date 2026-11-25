"""Print the first-frame animation prompt for shots of FLOW_SHOTLIST_V004 (Characters block dropped; the frame carries faces).
Usage: python -I tools/animate_prompt_v004.py 2E1 [2E2 ...]   (add --all to write ANIMATE_PLAN_V004.json)
"""
import json
import sys
from pathlib import Path

EP = Path(__file__).resolve().parent.parent / "episodes" / "S01E01"
PREFIX = ("Animate this exact frame as one continuous 8-second live-action shot; keep every face, hairstyle, "
          "costume, prop and the set exactly as in the frame. Cinematic Indian web-series drama, 35mm, natural colour grade. ")
NEG_ADD = " No duplicated props, no extra people appearing, no face drift."


def animate_prompt(p):
    i = p.find(" Staging: ")
    if i < 0:
        i = p.find(" Action: ")
    return PREFIX + p[i + 1:].strip() + NEG_ADD


def main():
    shots = {x["shot"]: x for x in json.loads((EP / "FLOW_SHOTLIST_V004.json").read_text(encoding="utf-8"))}
    if "--all" in sys.argv:
        plan = [{"shot": s, "status": x["status"], "speaker": x["speaker"], "animate_prompt": animate_prompt(x["prompt"])}
                for s, x in shots.items()]
        (EP / "ANIMATE_PLAN_V004.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
        print(len(plan))
        return
    for s in sys.argv[1:]:
        print(f"--- {s}\n{animate_prompt(shots[s]['prompt'])}\n")


if __name__ == "__main__":
    main()
