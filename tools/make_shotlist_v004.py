"""Build S01E01 FLOW_SHOTLIST_V004 (ENGLISH) from V003 + episodes/S01E01/screenplay_v3_english.md.

Same shots, order and scene structure as V003. Only the spoken line, the voice descriptor and an
acting direction change in each dialogue prompt. V003 is untouched.
Rules kept from V002/V003: one speaker per clip, speaker named by look and screen side, silent-listener
lines, strong no-text negative. New in V004: Flow-preset voice descriptor (docs/bible/VOICE_LOCK_V2.md),
acting line per clip, per-look Flow characters, FACE GATE flag, redo status for approved clips that speak Hindi.
Run: python -I tools/make_shotlist_v004.py
"""
import json
import re
from pathlib import Path

EP = Path(__file__).resolve().parent.parent / "episodes" / "S01E01"
V003 = json.loads((EP / "FLOW_SHOTLIST_V003.json").read_text(encoding="utf-8"))

TAIL = "speaks clear Indian English with a light Delhi accent, natural pace"
VOICE = {  # verbatim descriptors, docs/bible/VOICE_LOCK_V2.md
    "Subhan": "a warm, slightly husky young male baritone, playful and soft, " + TAIL,
    "Samreen": "a clear warm female alto, precise and controlled, " + TAIL,
    "Rehan": "a deep, slow male bass-baritone, polite on the surface, " + TAIL,
    "Ammi": "a soft, frail, warm older woman's voice, gentle and unhurried, " + TAIL,
    "Ammi (Voice Note)": "a soft, frail, warm older woman's voice, gentle and unhurried, slightly distorted like a phone voice note, " + TAIL,
    "Shera": "a clipped, steady male baritone, ex-army, few words, speaks clear Indian English with a light North-Indian hill accent, natural pace",
    "Siddiqui": "a brisk, chatty middle-aged woman's voice, neighbourly and a little nosy, " + TAIL,
    "Commentator": "a loud, cheerful male stadium announcer, speaks clear Indian English, natural pace",
}
GENDER = {"Subhan": "male", "Samreen": "female", "Rehan": "male", "Ammi": "female", "Ammi (Voice Note)": "female",
          "Shera": "male", "Siddiqui": "female", "Commentator": "male"}

# shot: (English line, acting direction)
E = {
 "1D": ("Who's there?", "head turns slowly toward the TV, eyes narrow, jaw set, one held breath, cold and controlled"),
 "1E": ("Come out and face me.", "low, calm and dangerous, rod raised, eyes locked on the dark TV, a slow blink"),
 "2D": ("Your feedback loop is backwards. The sensor says full, but your valve isn't listening.", "dry and matter-of-fact, eyes on her notebook, a flicker of amusement at the corner of her mouth"),
 "2E1": ("The valve has an attitude problem.", "sheepish half-grin, eyes on his wet shoes, a small shrug"),
 "2E2": ("No. The valve's engineer has a problem.", "deadpan, quick, a suppressed smile, eyes stay on the notebook"),
 "2F": ("Where's your fail-safe? If pressure rises, the system must shut itself down. Otherwise... this.", "looks up at him at last, pen pointing at his shoes, patient and exact, a tiny pause before 'this'"),
 "2G": ("You're the machine doctor.", "awed and teasing, eyes wide, watching her pin move, a soft laugh in the voice"),
 "3A1": ("Is this tea, or hot water with a guilty tea leaf?", "grimaces at the cup, playful, eyebrows up, mock-serious"),
 "3A2": ("It's bland because you forgot the sugar.", "teasing, takes the papad back, head tilt, quick amused breath"),
 "4A": ("Next participant... from Chemical Engineering... Samreen Fatima!", "booming and cheerful, stadium announcer rhythm, a short beat before her name"),
 "4B": ("Go, machine doctor!", "grinning, on his feet, phone raised, proud and loud but not shrill"),
 "4F1": ("Aren't you scared up there?", "curious and gentle, handing her a cold drink, eyes on her bandaged hands"),
 "4F2": ("Not of the rope.", "tired, honest half-smile, eyes on her bandage, quiet"),
 "4G": ("Of people on the ground.", "a soft truth, eyes drifting away, then she leans her head on his shoulder"),
 "5B1": ("Subhan, beta! Dropping her again? Come in. Have some chai before you go.", "beaming, warm, a hand waving them inside, frail but happy"),
 "5C2": ("Ammi, he forgets the sugar in the chai.", "teasing, tilts her head toward him, eyes flick to him then back to Ammi, a small amused breath"),
 "5C3": ("Once! I forgot it once. Four years ago.", "protesting, laughing, hand on chest, mock-offended"),
 "5E": ("Ammi, the cylinder is empty.", "casual, a little embarrassed, lifting the empty gas can"),
 "5F": ("I knew. Your gas has sounded empty since morning, Aunty.", "easy and polite, the cylinder on his shoulder, a friendly smile that never reaches the eyes"),
 "5G2": ("Aunty, one more thing. I've cleared the last hospital bill. Don't worry about it.", "gentle, kind on the surface, a soft pat on her hand, calm and slow"),
 "5H1": ("Did we ask you to?", "guarded, jaw tight, eyes on him, politely sharp"),
 "5H2": ("I'm your neighbour. Do I need to be asked?", "smiling, warm and slow, an easy shrug, eyes unmoving"),
 "5I1": ("You're... Subhan? The software guy?", "a long friendly empty look, head slightly tilted, studying him"),
 "5I2": ("Yes. And you?", "polite, offering a hand, open and a little puzzled"),
 "5I3": ("I live right here. Always have.", "holding the handshake a beat too long, smile steady, voice soft"),
 "5J1": ("Good man.", "rubbing his hand, easy and unsuspecting"),
 "5J2": ("Yes. Everyone says that.", "not looking at him, flat and quiet, eyes on the gate"),
 "6A1": ("We got the Okhla warehouse contract, boss. Four guards. Two carry licensed guns.", "standing straight, brisk, reporting, file in hand"),
 "6A2": ("Make it six. They're paying.", "eyes on the monitors, bored and cold, no look at Shera"),
 "7A": ("Two years. Just two. Your M.Tech, my promotion. Then I'll talk to Ammi. Properly. With a box of sweets.", "hopeful and warm, a boyish grin, eyes on her, hands animated"),
 "7C": ("For now. The real one comes later.", "shy, unwrapping the ring from tissue, hands slightly shaky"),
 "7D1": ("It'll spin right off my finger.", "soft laugh, studying the ring, tender"),
 "7D2": ("Then... wear it around your neck.", "a gentle smile, quiet and sure"),
 "7E1": ("Waada?", "quiet, eyes shining, a tiny hopeful question"),
 "7E2": ("Waada.", "soft and certain, eyes on hers, a small nod"),
 "8B": ("The reports?", "tense, careful, hand out for the envelope, eyes searching his face"),
 "8C1": ("The doctor says we must talk about a transplant. Within a year. It will cost a lot.", "grave and slow, handing over the reports, sympathetic mask"),
 "8C2": ("We'll manage.", "firm, chin up, trying to hold steady"),
 "8D1": ("\"We\"? You and the software guy? His salary can't cover one month of Aunty's medicine.", "a thin cold smile, stepping closer, voice low and even"),
 "8E": ("I want to marry you, Samreen.", "intimate and slow, eyes on her, no emotion except possession"),
 "8F1": ("Rehan bhai...", "stunned, a small step back, voice thin"),
 "8F2": ("Bhai?", "flinching as if slapped, a stiff breath"),
 "8F3": ("I love Subhan. We're getting married. Don't say this again.", "steady and clear, eyes locked on his, voice quiet but unshakeable"),
 "8G1": ("Three years I've paid for your mother's dialysis. Gas, electricity, groceries. And I'm bhai?", "a short hurt laugh, voice cracking with controlled anger"),
 "8G2": ("We never asked you to.", "quiet, shaken, stands her ground"),
 "8H": ("You never had to ask. Because I was there.", "standing on the parapet, calm, almost gentle, back to the drop"),
 "8I1": ("Rehan! Are you mad? Come down!", "panic rising, hands out, voice cracking"),
 "8I2": ("Say yes. Or look down. Your choice.", "leaning out slightly, eerily calm, a half-smile"),
 "8J1": ("Please. Please come down, we'll talk.", "begging, tears, hands trembling"),
 "8J2": ("I can't live without you, Samreen.", "soft and sad, eyes on her, voice almost broken"),
 "8K1": ("Okay! Okay... Yes.", "gasping, eyes shut, voice breaking"),
 "8K2": ("What?", "a quiet single breath, eyes sharp"),
 "8K3": ("Yes. Now come down.", "crying, whispering, defeated"),
 "8L": ("We'll tell Aunty tomorrow. Together.", "calm, smoothing the envelope, almost kind"),
 "9A": ("Congratulations, Samreen! Rehan told me. The rishta is fixed!", "bright and chatty, clapping once, milk can in hand"),
 "9B2": ("And so nice. A boy from our own lane. Who can trust outsiders?", "knowing nod, lowering her voice as if sharing gossip"),
 "9C": ("Rehan came this morning. He said you agreed. Beta... Subhan?", "soft, hesitant, hand on laddoo plate, searching her face"),
 "9D": ("Rehan is a good boy. He'll take care of everything.", "weak and warm, holding her hand, a deep cough after"),
 "10A1": ("What happened? Is Ammi okay?", "worried, quick steps, two teas in hand, smile fading"),
 "10B1": ("I can't marry you.", "eyes down, voice flat and tight, hands clasped"),
 "10B2": ("What do you mean?", "a laugh that dies, searching her face"),
 "10C1": ("I mean... not now. Not ever.", "barely audible, looking at the ground"),
 "10C2": ("Is it money? The transplant? I'll take a loan, Samreen, my office will...", "rushing, pleading, hands open"),
 "10D1": ("It's not about money.", "firm and quiet, eyes on the tomb, shoulders tight"),
 "10D3": ("I don't love you, Subhan.", "eyes on the tomb, flat, controlled voice, a swallowed breath"),
 "10E": ("Just once. Look me in the eyes and say it.", "very quiet, setting the tea down slowly, eyes searching"),
 "10F1": ("Rehan. Did Rehan say something? Do something?", "dawning suspicion, voice low and urgent"),
 "10F2": ("No.", "eyes down, one stiff word"),
 "10G": ("There is no \"we.\"", "unhooking the ring, voice breaking only on the last word"),
 "10H1": ("Samreen. Please.", "raw, a half step toward her, voice thin"),
 "10H2": ("Don't look for me.", "walking away without turning, trembling, quiet"),
 "11A": ("Beta, Samreen has agreed, thank God...", "a tired, happy older woman recording a voice note, small laugh"),
}

# shots whose approved V003 clip speaks Hindi and must be remade in English (one re-roll max)
REDO_SPOKEN = {"1E", "2D", "2E1", "2E2", "2F", "2G", "3A1", "3A2", "4B", "4F1", "4F2", "4G", "5B1"}
# approved non-dialogue clips whose FACE failed the audit (FACE_AUDIT_V001): need a gated new still
REDO_FACE = {"3B", "3F"}
# approved non-dialogue clips (PRODUCTION_LOG) that stay valid
KEPT_CLIPS = {"1A": "1A_v001.mp4", "1B": "1B_v001.mp4", "1C": "1C_v002.mp4", "1F": "1F_v001.mp4",
              "4C": "4C_v001.mp4", "4D": "4D_v001.mp4", "4E": "4E_v002.mp4"}
SPLIT = {"7A": ["Two years. Just two. Your M.Tech, my promotion.", "Then I'll talk to Ammi. Properly. With a box of sweets."],
         "8C1": ["The doctor says we must talk about a transplant. Within a year.", "It will cost a lot."]}
SAME_IN_ENGLISH ={"7E1", "7E2", "8F1"}  # line unchanged, but status follows the clip's own approval

LOOK = {  # per-look Flow characters (created after the face gate passes)
    "SAMREEN_COLLEGE": {"3": "SAMREEN_COLLEGE_LOOSE", "4": "SAMREEN_COLLEGE_TRACK"},
}


def scene_no(shot):
    m = re.match(r"(\d+)", shot)
    return int(m.group(1))


def look_chars(x):
    n = scene_no(x["shot"])
    out = []
    for c in x["flow_characters"]:
        if c == "SAMREEN_COLLEGE":
            if n == 3 and x["shot"] != "3F":
                c = "SAMREEN_COLLEGE_LOOSE"
            elif x["shot"] in ("4F1", "4F2", "4G"):
                c = "SAMREEN_COLLEGE_TRACK"
            elif x["shot"] == "3F":
                c = "SAMREEN_COLLEGE_HOME"
        elif c == "SUBHAN_COLLEGE" and n == 3:
            c = "SUBHAN_COLLEGE_PLAID"
        elif c == "SAMREEN" and n >= 5:
            c = "SAMREEN_27"
        elif c == "SUBHAN" and n >= 5:
            c = "SUBHAN_26"
        out.append(c)
    return out


DIAL_RE = re.compile(r"Dialogue: (?P<who>.*?) is the ONLY person speaking in a (?P<g>male|female) voice, .*?and says:? (?:exactly this[^:]*:? )?\"(?P<line>[^\"]*|.*?)\"(?= (The |Camera:|\())", re.S)


def rebuild(x):
    sp = x["speaker"]
    p = x["prompt"]
    line, act = E[x["shot"]]
    i = p.find("Dialogue: ")
    j = p.find(" Camera:", i)
    seg = p[i:j]
    if " is the ONLY person speaking" not in seg:  # off-screen voice (4A commentator, 11A voice note)
        q_open = seg.index('"')
        m = re.search(r'" (?=The |the )', seg[q_open + 1:])
        listeners = seg[q_open + 1 + m.start() + 2:].strip()
        who = "An off-screen male stadium announcer's voice over a crackly hall PA" if sp == "Commentator" else \
              "Ammi's voice, heard from a phone voice note (nobody on screen moves their lips)"
        new = (f"Dialogue: {who}, in a {GENDER[sp]} voice, {VOICE[sp]}, says: \"{line}\" Acting: {act}. {listeners}").strip()
        return p[:i] + new + p[j:], line, act
    # who = description up to ' is the ONLY person speaking'
    who = seg[len("Dialogue: "):seg.index(" is the ONLY person speaking")]
    # silent-listener sentences = everything after the first closing quote of the line
    q1 = seg.index('says')
    q_open = seg.index('"', q1)
    q_close = seg.rindex('"', 0, len(seg))
    # the spoken line is the first quoted span; find its end as the first '" ' followed by 'The '
    m = re.search(r'" (?=The |the )', seg[q_open + 1:])
    tail_start = q_open + 1 + m.start() + 2 if m else len(seg)
    listeners = seg[tail_start:].strip()
    g = GENDER[sp]
    new = (f"Dialogue: {who} is the ONLY person speaking, in a {g} voice, {VOICE[sp]}, and says: \"{line}\" "
           f"Acting: {act}; natural lip movement matching each English word. {listeners}").strip()
    p2 = p[:i] + new + p[j:]
    return p2, line, act


def main():
    out = []
    for x in V003:
        y = dict(x)
        y["from_v003"] = x["shot"]
        y["flow_characters_v003"] = x["flow_characters"]
        y["flow_characters"] = look_chars(x)
        y["face_gate"] = bool(set(y["flow_characters"]) & {"SAMREEN_COLLEGE_LOOSE", "SAMREEN_COLLEGE_TRACK", "SAMREEN_COLLEGE_HOME",
                                                           "SAMREEN_27", "SUBHAN_COLLEGE_PLAID", "SUBHAN_26"})
        y.pop("dialogue_devanagari", None)
        old_roman = y.pop("dialogue_roman", None)
        if y["speaker"]:
            y["prompt"], y["dialogue_english"], y["acting"] = rebuild(x)
            y["dialogue_hinglish_v3"] = old_roman
            y["voice_descriptor"] = VOICE[x["speaker"]]
            if x["shot"] in SPLIT:
                y["split_into_two_clips"] = SPLIT[x["shot"]]  # line too long for one lip window: make as a + b from the same frame
        st = x["status"]
        if x["shot"] in REDO_SPOKEN:
            y["status"] = "REDO IN ENGLISH (old Hindi clip kept as archive)"
            y["archived_clip_v003"] = x.get("approved_clip")
            y.pop("approved_clip", None)
        elif x["shot"] in REDO_FACE:
            y["status"] = "REDO (face failed audit): new gated still, then clip (decision for user: 20 credits max)"
        elif "APPROVED" in st or x["shot"] in KEPT_CLIPS:
            y["status"] = "APPROVED (kept)"
            if x["shot"] in KEPT_CLIPS:
                y["approved_clip"] = f"renders/S01E01/clips_v001/{KEPT_CLIPS[x['shot']]}"
        else:
            y["status"] = "to make: gated frame first, then animate"
        out.append(y)
    (EP / "FLOW_SHOTLIST_V004.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    n_redo = sum(1 for y in out if y["status"].startswith("REDO IN ENGLISH"))
    n_new = sum(1 for y in out if y["status"].startswith("to make"))
    n_face = sum(1 for y in out if y["status"].startswith("REDO (face"))
    n_keep = sum(1 for y in out if y["status"] == "APPROVED (kept)")
    md = ["# S01E01 — Flow/Veo shot list V004 (ENGLISH)", "",
          f"**{len(out)} clips: {n_keep} approved and kept (no Hindi speech), {n_redo} approved Hindi clips to remake in English, {n_face} face-fix redos, {n_new} still to make.** "
          "Built by `tools/make_shotlist_v004.py` from V003 and `screenplay_v3_english.md`. V003 untouched.", "",
          "Rules: one speaker per clip; speaker named by look and screen side; silent listeners keep lips closed; strong no-text negative; "
          "per-line acting direction; verbatim voice descriptor per character (`docs/bible/VOICE_LOCK_V2.md`); "
          "**face gate**: every first-frame still is compared side by side with the approved look reference before use; "
          "one age per prompt.", "",
          f"Cost (Lite 10 each, one re-roll max): redo {n_redo} = {n_redo*10}; face redos {n_face} = {n_face*10}; new {n_new} = {n_new*10}; "
          f"total {10*(n_redo+n_face+n_new)} (about {round(12*(n_redo+n_face+n_new))} with 20% re-rolls).", ""]
    scene = None
    for y in out:
        if y["scene"] != scene:
            scene = y["scene"]
            md += [f"## {scene}", ""]
        md += [f"### {y['shot']} · edit {y['edit_seconds']}s · speaker: {y['speaker'] or '—'} · Flow characters: {', '.join(y['flow_characters'])} · face gate: {'YES' if y['face_gate'] else 'no'} · {y['status']}",
               ""]
        if y["speaker"]:
            md += [f"**Line:** \"{y['dialogue_english']}\"  ·  *(v3 Hinglish: {y['dialogue_hinglish_v3']})*", ""]
        md += ["```", y["prompt"], "```", ""]
    (EP / "FLOW_SHOTLIST_V004.md").write_text("\n".join(md), encoding="utf-8")
    print(len(out), "clips; keep", n_keep, "redo spoken", n_redo, "redo face", n_face, "new", n_new)
    longl = [(y["shot"], len(y["dialogue_english"].split())) for y in out if y.get("dialogue_english") and len(y["dialogue_english"].split()) > 16]
    print("lines over 16 words:", longl)


if __name__ == "__main__":
    main()
