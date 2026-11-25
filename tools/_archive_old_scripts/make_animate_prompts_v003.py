"""Animation prompts for V003 clips (first-frame mode). The frame carries the faces and costumes,
so the Characters block is dropped; staging, action, dialogue (verbatim), camera and the
no-text negatives are kept. Writes episodes/S01E01/ANIMATE_PLAN_V003.json.
Run: python -I tools/make_animate_prompts_v003.py
"""
import json
import re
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
    shots = json.loads((EP / "FLOW_SHOTLIST_V003.json").read_text(encoding="utf-8"))
    plan = [{"shot": x["shot"], "scene": x["scene"], "edit_seconds": x["edit_seconds"],
             "speaker": x["speaker"], "status": x["status"], "animate_prompt": animate_prompt(x["prompt"])}
            for x in shots]
    (EP / "ANIMATE_PLAN_V003.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(plan))


if __name__ == "__main__":
    main()
