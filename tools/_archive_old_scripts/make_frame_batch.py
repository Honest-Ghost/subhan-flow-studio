"""Compact first-frame requests for remaining V003 shots, as flow_generate JSON.
Face references use Flow characters (no upload) where they exist; supporting cast uses local sheets.
Usage: python -I tools/make_frame_batch.py 5H1 5I1 ...   (prints JSON list)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHOTS = {x["shot"]: x for x in json.loads((ROOT / "episodes/S01E01/FLOW_SHOTLIST_V003.json").read_text(encoding="utf-8"))}
SUP = str(ROOT / "characters" / "support").replace("/", "\\")
REF = {
    "SUBHAN_NOIDA": "asset:SUBHAN_COLLEGE", "SAMREEN_PRE": "asset:SAMREEN_COLLEGE",
    "SUBHAN_COLLEGE": "asset:SUBHAN_COLLEGE", "SAMREEN_COLLEGE": "asset:SAMREEN_COLLEGE",
    "REHAN_PAST": "asset:REHAN_PAST", "REHAN_PRESENT": "asset:REHAN",
    "AMMI": SUP + "\\CHAR_AMMI_REF_V001.png", "SHERA": SUP + "\\CHAR_SHERA_REF_V001.png",
    "SIDDIQUI": SUP + "\\CHAR_SIDDIQUI_REF_V001.png",
}
LOOK = {
    "SUBHAN_NOIDA": "Subhan looks 26 (same face as the Subhan reference, curly hair, light stubble, light-blue office shirt with ID lanyard)",
    "SAMREEN_PRE": "Samreen looks 27, youthful, the SAME face as the Samreen reference with no ageing (long loose wavy black hair, centre parting, small gold hoops, ONE small mole high on her forehead on her own right side, no bindi, muted pastel salwar kameez with dupatta)",
    "REHAN_PAST": "Rehan looks 30 (same face as the REHAN_PAST reference: fit, broad-shouldered, close-trimmed full black beard, side-parted hair, no grey, off-white kurta, gold watch on the left wrist)",
    "REHAN_PRESENT": "Rehan looks 34 (same face as the REHAN reference, slight grey at the temples)",
    "AMMI": "Ammi (frail, 57, cream dupatta over grey hair, glasses on a cord, dialysis bandage on her left forearm)",
    "SHERA": "Shera (39, ex-army, thick dark moustache, dark grey security-company uniform shirt)",
    "SIDDIQUI": "Mrs. Siddiqui (about 54, printed maroon-and-mustard salwar suit, brown cardigan, dupatta)",
}
NEG = "Photorealistic 35mm cinema still, natural colour grade. No subtitles, no captions, no on-screen text, no letters anywhere in frame{exc}, no logos."


def req(sid):
    x = SHOTS[sid]
    p = x["prompt"]
    setting = re.search(r"Setting: (.*?)(?= Staging: | Action: )", p)
    staging = re.search(r"Staging: (.*?)(?= Action: )", p)
    action = re.search(r"Action: (.*?)(?= Dialogue: | Camera: )", p)
    camera = re.search(r"Camera: (.*?)(?= No subtitles)", p)
    speaker = re.search(r"Dialogue: (?:the |An |an )?(.*?) is the ONLY person speaking", p)
    act = re.sub(r" \(Only the line below is spoken in this clip\.\)", "", action.group(1) if action else "")
    looks = "; ".join(LOOK[c] for c in x["cast"] if c in LOOK)
    mouth = (f" Mouth state: {speaker.group(1)} has lips just parting to speak; everyone else lips closed." if speaker
             else " Everyone's lips closed.")
    needs_text = bool(re.search(r"\b(text|message|chat|reads|screen)\b", act, re.I))
    exc = " except the exact phone/insert text described, spelled correctly" if needs_text else ""
    prompt = (f"Opening frame (single still) of shot {sid}. Setting: {setting.group(1) if setting else ''} "
              + (f"Staging: {staging.group(1)} " if staging else "")
              + f"Characters: {looks}. Action, frozen at its first moment: {act}{mouth} "
              + f"Camera: {camera.group(1) if camera else ''} " + NEG.format(exc=exc))
    refs = []
    for c in x["cast"]:
        r = REF.get(c)
        if r and r not in refs:
            refs.append(r)
    return {"type": "image", "aspect_ratio": "16:9", "reference_images": refs[:3], "prompt": prompt}


if __name__ == "__main__":
    print(json.dumps([req(s) for s in sys.argv[1:]], ensure_ascii=False))
