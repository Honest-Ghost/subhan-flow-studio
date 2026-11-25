"""Builds the account-B queue for the remaining Ep1 gaps: every dialogue line in Devanagari, every instruction in English.
Writes episodes/S01E01/FLOW_QUEUE_V007_ACCOUNT_B.json + .md and refreshes ACCOUNT_B_PACK/B_QUEUE.json. Nothing is generated here."""
import json, re
from pathlib import Path
R = Path(__file__).resolve().parent.parent
def L(f): return {x["shot"]: x for x in json.loads((R / "episodes/S01E01" / f).read_text(encoding="utf-8"))}
v4, v6 = L("FLOW_SHOTLIST_V004.json"), L("FLOW_SHOTLIST_V006.json")
HI = "natural colloquial Delhi Hindi (native Delhi speaker, everyday Hindustani, not formal, not an English accent)"
TAIL = (" No subtitles, no captions, no on-screen text, no lower thirds, no letters anywhere in frame, no burned-in dialogue text, no watermark, no logos, "
        "no music score (diegetic sound only), no extra fingers, no face drift, no superhero costume, no bindi, no tilak, no sindoor, no joined-palm namaste gesture, no religious marks or temple imagery.")

def swap(p, a, b):
    i, j = p.find(a), p.find(b)
    assert i >= 0 and j > i, (a, b)
    return p[:i]


def with_action(p, action, camera):
    i = p.find(" Action:")
    return p[:i] + " Action: " + action + " Camera: " + camera + TAIL

q = []
A5 = ("Animate this exact frame as one continuous 8-second live-action shot; keep the lane, both houses, the cables and every detail exactly as in the frame. Cinematic Indian web-series drama, 35mm, warm golden-evening grade. "
      "Action: the evening lane breathes: kids far away playing cricket, a scooter putters slowly through the lane in the distance, steel milk cans, a curtain moves; on the balcony of the newer house the small distant man in the off-white kurta stays still, watching the lane. No dialogue. "
      "Camera: wide establishing shot, a very slow push-in down the lane. No subtitles, no captions, no on-screen text, no lower thirds, no letters anywhere in frame, no burned-in dialogue text, no watermark, no logos, no music score (diegetic sound only), no extra fingers, no face drift, no superhero costume, no bindi, no tilak, no sindoor, no joined-palm namaste gesture, no religious marks or temple imagery.")
# --- 5A: same composition, JPEG still (the PNG upload timed out twice on account A)
q.append(dict(priority=1, shot="5A", beat="Noor Gali establishing: two houses, Rehan's cameras, Shera board", line_devanagari="", still="stills/5A_F_v103.jpeg",
              prompt=A5, cost=10, why_failed_on_A="upload of the 1.3 MB PNG timed out twice; the JPEG (255 KB) is the same frame, upload it as is"))
# --- 8A: NEW composition (not a reworded copy): no medicine strips, no phone insert, no leaving-the-room sequence
a8 = with_action(v4["8A"]["prompt"],
    "A quiet night in the drawing room. Samreen sits on the diwan; her phone beside her lights up with a new message (the screen is only a soft glow, nothing readable). "
    "She looks across at Ammi asleep in front of the muted TV, hesitates, then picks up her dupatta and slowly stands.",
    "medium shot, static with a very slow push-in; keep both faces visible.")
q.append(dict(priority=1, shot="8A", beat="Samreen's phone lights up at night; she looks at sleeping Ammi and goes (message text added as an edit overlay)", line_devanagari="",
              still="stills/8A_F_v101.jpeg", prompt=a8, cost=10, why_failed_on_A="generic 'failed to generate' twice with the original prompt (medicine strips + phone insert), once more with a simplified one"))
# --- 7E1: Hindi version of Samreen's 'Waada?'
p = v6["7E1"]["prompt"]
p = p.replace('speaks clear Indian English with a light Delhi accent, natural pace, and says: "Waada?"',
              f'speaks {HI}, and says exactly this Hindi line written in Devanagari: "वादा?"').replace("matching each English word", "matching each Hindi syllable")
q.append(dict(priority=1, shot="7E1", beat="Samreen: 'Waada?'", line_devanagari="वादा?", still="stills/7E1_F_v103_ROOF.jpeg", prompt=p, cost=10,
              why_failed_on_A="failed at Flow twice (not charged)"))
# --- clips that already have a Devanagari prompt in V006
for s, pr, beat, why in [("9C", 2, "Ammi with laddoos: 'Rehan came this morning... Beta, Subhan?'", "now a still + push-in, needs Hindi voice"),
                         ("4A", 2, "Rope competition: announcer calls Samreen (empty hall)", "now a still; the old Flow take was policy-blocked, do not reword, use the empty-hall composition"),
                         ("8K1", 3, "Samreen, crying, grabs his wrist: 'Okay... yes' (re-roll only if the user rejects the older-looking face)", "crying close-up reads older than the locked look")]:
    x = v6[s]
    still = {"9C": "stills/9C_F_v101.jpeg", "4A": "stills/4A_F_v102_EMPTYHALL.jpeg", "8K1": "stills/8K1_F_v101.jpeg"}[s]
    q.append(dict(priority=pr, shot=s, beat=beat, line_devanagari=x.get("dialogue_devanagari", ""), still=still, prompt=x["prompt_hi"], cost=10, why_failed_on_A=why))
# --- silent shots that are currently stills
q.append(dict(priority=2, shot="10I", beat="The ring in the gravel; he sits alone (very wide, long hold)", line_devanagari="", still="stills/10I_F_v101.jpeg",
              prompt=v4["10I"]["prompt"], cost=10, why_failed_on_A="never generated; still + push-in used"))
p3 = v6["3D"]["prompt"]
i3, j3 = p3.find(" Action:"), p3.find(" Camera:")
p3 = (p3[:i3] + " Action: At the college notice board, Subhan reads the merit list, clutches his chest in mock dismay and groans, then bursts into a laugh; Samreen smiles shyly and keeps one hand resting on her own chest in a small shy gesture (hands NOT joined). The text on the notice board stays exactly as in the first frame, unchanged and still. No dialogue."
      + " Camera: two-shot with a very slow push-in, both faces clearly visible. No subtitles, no captions, no lower thirds, no burned-in dialogue text, no watermark, no logos, no music score (diegetic sound only), no extra fingers, no face drift, no superhero costume, no bindi, no tilak, no sindoor, no joined-palm namaste gesture, no religious marks or temple imagery. The printed notice on the board is part of the set and must not change.")
q.append(dict(priority=1, shot="3D", beat="Merit list: Subhan clutches his chest in mock dismay, Samreen smiles and joins her hands (the board shows the full names Samreen Fatima / Subhan ur Rehman)", line_devanagari="",
              still="stills/3D_F_v104_FIX.jpeg", prompt=p3, cost=10, why_failed_on_A="failed twice at Flow (generic, not charged); first frame is the original image with only the surnames corrected on the board"))
json.dump(q, open(R / "episodes/S01E01/FLOW_QUEUE_V007_ACCOUNT_B.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
total = sum(x["cost"] for x in q)
md = ["# EP1 fill queue for account B (V007)", "", "Every spoken line is **Devanagari inside the prompt**; every instruction is English. Roman Hinglish lives only in docs/STORY. First frames are local files in `ACCOUNT_B_PACK/stills/`.",
      f"Total if everything is rolled: **{total} credits** (Veo 3.1 Lite, 10 each, 8 s). Priority 1 = fixes story jumps; 2 = replaces stills that need a voice or motion; 3 = optional.", "",
      "| Pri | Shot | Beat | Line (Devanagari) | Still | Credits | Note |", "|---|---|---|---|---|---|---|"]
for x in sorted(q, key=lambda z: z["priority"]):
    md.append(f"| {x['priority']} | {x['shot']} | {x['beat']} | {x['line_devanagari']} | `{x['still']}` | {x['cost']} | {x['why_failed_on_A']} |")
md += ["", "Full prompts: `FLOW_QUEUE_V007_ACCOUNT_B.json` (field `prompt`). Submit with `V006=1 EXTRA=\"\" python tools/submit_v004.py ...` is NOT used for these; use `tools/submit_queue_v007.py` (reads the JSON, passes the prompt verbatim, first_frame from the still)."]
(R / "episodes/S01E01/FLOW_QUEUE_V007_ACCOUNT_B.md").write_text("\n".join(md), encoding="utf-8")
print(len(q), "entries,", total, "credits")
