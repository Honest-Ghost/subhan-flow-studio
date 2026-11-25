"""Derive first-frame still prompts (and which reference images to attach) for every V003 shot.
Writes episodes/S01E01/FRAME_PLAN_V003.json. Prompts come from the V003 clip prompt: same characters,
set, staging and action, but frozen at the opening moment and with the dialogue turned into mouth states.
Run: python -I tools/make_frame_prompts_v003.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EP = ROOT / "episodes" / "S01E01"
REFS = {  # cast key -> (reference name used in Flow agent composer, file)
    "SUBHAN_COLLEGE": ("Subhan college", "characters/college/CHAR_SUBHAN_COLLEGE_REF_V001_PICK.png"),
    "SAMREEN_COLLEGE": ("Samreen college", "characters/college/CHAR_SAMREEN_COLLEGE_REF_V001_PICK.png"),
    "SUBHAN_NOIDA": ("Subhan 26", "characters/support/CHAR_SUBHAN_NOIDA_REF_V001.png"),
    "SAMREEN_PRE": ("Samreen 27", "characters/support/CHAR_SAMREEN_PRE_REF_V001.png"),
    "REHAN_PRESENT": ("Rehan 34", "characters/rehan/CHAR_REHAN_PRESENT_REF_V001.png"),
    "REHAN_PAST": ("Rehan 30", "characters/rehan/CHAR_REHAN_PAST_REF_V001.png"),
    "AMMI": ("Ammi", "characters/support/CHAR_AMMI_REF_V001.png"),
    "SHERA": ("Shera", "characters/support/CHAR_SHERA_REF_V001.png"),
    "SIDDIQUI": ("Mrs Siddiqui", "characters/support/CHAR_SIDDIQUI_REF_V001.png"),
}
NEG = ("Photorealistic 35mm cinema still, natural colour grade, realistic skin texture. "
       "No subtitles, no captions, no on-screen text, no letters anywhere in frame{exc}, no logos, no watermark text.")


def frame_prompt(x):
    p = x["prompt"]
    body = p.split(" No subtitles", 1)[0]
    style, rest = body.split("Characters: ", 1)
    m = re.search(r" Dialogue: (.*?) Camera: (.*)$", rest)
    if m:
        pre, dialogue, camera = rest[: m.start()], m.group(1), m.group(2)
    else:
        pre, camera = rest.split(" Camera: ", 1)
        dialogue = ""
    mouths = ""
    if dialogue:
        sp = re.search(r"^(?:the |An |an |Ammi's )?(.*?) is the ONLY person speaking", dialogue)
        if sp:
            mouths = f" Mouth state: {sp.group(1)} has lips just parting to speak; every other person has lips closed."
        else:
            mouths = " Mouth state: every person on screen has lips closed (the voice is off-screen)."
    needs_text = bool(re.search(r"\b(reads|text|caption|screen shows|message|notification|merit list|chat)\b", pre, re.I))
    exc = " except the exact insert text described above, spelled correctly" if needs_text else ""
    return (f"Opening frame (a single still image) of shot {x['shot']} of a cinematic live-action Indian web series. "
            f"Characters: {pre.strip()} Freeze the very first moment of this action.{mouths} "
            f"Camera and framing: {camera.strip()} " + NEG.format(exc=exc))


def main():
    shots = json.loads((EP / "FLOW_SHOTLIST_V003.json").read_text(encoding="utf-8"))
    plan = []
    for x in shots:
        refs = [REFS[c] for c in x["cast"] if c in REFS]
        plan.append({
            "shot": x["shot"], "scene": x["scene"], "status": x["status"],
            "approved_first_frame": x.get("approved_first_frame"),
            "refs": [{"name": n, "image": str(ROOT / f).replace("/", "\\")} for n, f in refs],
            "frame_prompt": frame_prompt(x),
        })
    (EP / "FRAME_PLAN_V003.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(plan), "shots;", sum(1 for p in plan if not p["approved_first_frame"]), "frames to make")


if __name__ == "__main__":
    main()
