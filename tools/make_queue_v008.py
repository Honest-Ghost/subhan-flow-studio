"""Account-B queue V008 (user 2026-11-19: all still shots into motion, all English clips into Hindi, two fixes). Devanagari lines, English instructions.
Builds on FLOW_QUEUE_V007 (stills) and adds the 9 English->Hindi redos and the 5C2 / 4E fixes. Writes FLOW_QUEUE_V008_ACCOUNT_B.json/.md + refreshes ACCOUNT_B_PACK."""
import json, re, shutil
from pathlib import Path
R = Path(__file__).resolve().parent.parent
E = R / "episodes/S01E01"
def L(f): return {x["shot"]: x for x in json.loads((E / f).read_text(encoding="utf-8"))}
v6 = L("FLOW_SHOTLIST_V006.json")
q7 = {x["shot"]: x for x in json.loads((E / "FLOW_QUEUE_V007_ACCOUNT_B.json").read_text(encoding="utf-8"))}
HI = "natural colloquial Delhi Hindi (native Delhi speaker, everyday Hindustani, not formal, not an English accent)"
PAT = re.compile(r'speaks clear Indian English with a light Delhi accent, natural pace, and says: "[^"]*"')

def hindi(shot, line):
    p = v6[shot]["prompt"]
    p2, n = PAT.subn(f'speaks {HI}, and says exactly this Hindi line written in Devanagari: "{line}"', p)
    assert n == 1, (shot, n)
    return p2.replace("matching each English word", "matching each Hindi syllable").replace("English word", "Hindi syllable")

EN2HI = [  # shot, still, line (Devanagari), note
 ("4F1", "stills/4F1_F_v101.jpeg", "ऊपर डर नहीं लगता?", "Hindi take on the older frame drifted Subhan's face once: if it drifts again use a framing that hides it, never dub"),
 ("4G", "stills/4G_F_v101.jpeg", "रस्सी पे डर नहीं लगता। ... ज़मीन पे लोगों से लगता है।", "previous Hindi take drifted Samreen's face"),
 ("5C3", "stills/5C3_F_v002.png", "एक बार! एक बार भूला था। चार साल पहले।", ""),
 ("5F", "stills/5F_F_v001.png", "पता था। सुबह से आपका डब्बा ख़ाली बज रहा था, आंटी।", "later frames drifted a little in the English take"),
 ("5G2", "stills/5G2_F_v001.png", "आंटी, और एक बात। हॉस्पिटल का पिछला बिल मैंने क्लियर कर दिया है। आप टेंशन मत लो।", ""),
 ("5I3", "stills/5I3_F_v101.jpeg", "मैं यहीं रहता हूँ। हमेशा से।", ""),
 ("5J2", "stills/5J2_F_v101.jpeg", "हाँ। सब यही कहते हैं।", "close-up of Samreen"),
]
q4 = ("Animate this exact frame as one continuous 8-second live-action shot; keep the sports hall, the crowd, the judges and the announcer exactly as in the frame. Cinematic Indian web-series drama, 35mm, natural daylight. "
      "Action: at an inter-college rope-climbing competition the announcer behind the table lifts his microphone and announces the next competitor. "
      f'Dialogue: the cheerful man in the plain shirt holding the microphone at the table (the announcer) is the ONLY person speaking, in a male voice, a loud, cheerful stadium announcer, {HI}, and says exactly this Hindi line written in Devanagari: "अब अगली प्रतियोगी... समरीन!" '
      "Acting: warm showman energy, natural lip movement matching each Hindi syllable; the judges listen silently. Camera: medium-wide, slow push-in toward the announcer. "
      "No subtitles, no captions, no on-screen text, no lower thirds, no letters anywhere in frame, no burned-in dialogue text, no watermark, no logos, no music score (diegetic sound only), no extra fingers, no face drift, no superhero costume, no bindi, no tilak, no sindoor, no joined-palm namaste gesture, no religious marks or temple imagery.")
q7["4A"].update(still="stills/4A_F_v104_ANNOUNCER.jpeg", prompt=q4, why_failed_on_A="the empty-hall version failed at Flow generically four times (not charged); NEW composition: the announcer visible at the table (the Samreen-at-the-rope version also failed), never reworded around a block")
q = list(q7.values())
for s, still, line, note in EN2HI:
    q.append(dict(priority=2, shot=s, beat=v6[s].get("scene", s), line_devanagari=line, still=still, prompt=hindi(s, line), cost=10, why_failed_on_A="English-speech clip to be redone in Hindi (user: no dubbing)" + (("; " + note) if note else "")))
# 7C and 6D: handle explicitly
q.append(dict(priority=2, shot="7C", beat="Roof at dusk: the ring in tissue", line_devanagari="दो साल। फिर मैं अम्मी से बात करूँगा। प्रॉपर। अभी के लिए... ये।", still="stills/7C_F_v101.jpeg",
              prompt=hindi("7C", "दो साल। फिर मैं अम्मी से बात करूँगा। प्रॉपर। अभी के लिए... ये।"), cost=10, why_failed_on_A="English-speech clip to be redone in Hindi"))
p6 = v6["6D"]["prompt"]
i = p6.find(" Camera:")
d6 = (' Dialogue: the broad-shouldered bearded man in the off-white kurta-pyjama (Rehan) is the ONLY person speaking, in a male voice, a deep, slow male bass-baritone, polite on the surface, '
      f'speaks {HI}, and says exactly this Hindi line written in Devanagari: "चार नहीं, छह गार्ड रखो। पैसा वो दे रहे हैं।" Acting: eyes on the CCTV monitors, bored and cold, a slow look at the '
      "bottom-right screen showing a woman's door; natural lip movement matching each Hindi syllable.")
q.append(dict(priority=2, shot="6D", beat="Rehan at the CCTV wall", line_devanagari="चार नहीं, छह गार्ड रखो। पैसा वो दे रहे हैं।", still="stills/6D_F_v101.jpeg",
              prompt=(p6[:i] + d6 + p6[i:]) if i >= 0 else p6 + d6, cost=10, why_failed_on_A="English-speech clip to be redone in Hindi"))
# fixes
p5 = v6["5C2"]["prompt_hi"]
q.append(dict(priority=3, shot="5C2", beat="Samreen: 'he forgets the sugar in the chai' (FIX: in the last take Ammi's lips moved)", line_devanagari="अम्मी, ये चाय में चीनी डालना भूल जाता है।", still="stills/5C2_F_v002.png",
              prompt=p5 + " Staging for this take: ONLY Samreen's lips move and only she speaks; Ammi listens with her mouth closed and does not speak, the line is not hers.",
              cost=10, why_failed_on_A="Ammi spoke Samreen's line (user review 2026-11-19)"))
p4 = json.loads(next(l for l in [(E / "FLOW_SHOTLIST_V006.json").read_text(encoding="utf-8")]))
x4 = next(x for x in p4 if x["shot"] == "4E")
q.append(dict(priority=3, shot="4E", beat="The spiral drop, applause (FIX: Samreen's face changed)", line_devanagari="", still="stills/4E_F_v103.jpeg",
              prompt=x4["prompt"] + " Keep Samreen's face exactly as in the first frame throughout, no face change when she spins or turns.", cost=10,
              why_failed_on_A="Samreen's face changed (user review); re-roll once from the locked-look first frame, else a framing that keeps her face small/back-lit but consistent"))
b11 = v6["11B"]["prompt_hi"]
pre = b11[:b11.find(" Action:")]
TAIL = (" No subtitles, no captions, no on-screen text, no lower thirds, no letters anywhere in frame, no burned-in dialogue text, no watermark, no logos, "
        "no music score (diegetic sound only), no extra fingers, no face drift, no superhero costume, no bindi, no tilak, no sindoor, no joined-palm namaste gesture, no religious marks or temple imagery.")
q.append(dict(priority=1, shot="11A", beat="USER-CHOSEN (option C): Rehan alone on the SC08 terrace at night, phone in hand, walks to the service opening and steps down a metal step onto the ledge", line_devanagari="",
              still="stills/11A_F_v102_MATCH.jpeg",
              prompt=pre + " Action: Rehan leans on the inside of the terrace wall, the phone glowing in his hand as he listens to a voice note with a calm unreadable half-smile. He pockets the phone, turns and walks unhurriedly along the inside of the wall toward the water tank on the left, and steps calmly out of frame behind the tank's edge through a small service opening, the way he has done many times. The camera does not move except for a very slow push-in; the outside ledge below the wall stays empty and visible. No dialogue. Camera: same fixed side angle as the first frame, wide, static with a very slow push-in." + TAIL,
              cost=10, why_failed_on_A="new beat 11A (user option C, 2026-11-19); first frame generated for free (frames_v017_11A)"))
q.append(dict(priority=1, shot="11C", beat="USER-CHOSEN (option C): slow pull-back reveals the ledge a metre below the parapet; he stands there safely", line_devanagari="",
              still="stills/11C_F_v101.jpeg",
              prompt=pre + " Action: A wide, calm establishing view of the outside of the terrace wall at night: a wide concrete service ledge, about one metre below the top of the wall, with the water-tank pipes running along it and a metal step at one end. Rehan stands on the broad ledge relaxed, hands in his pockets, looking out at the city lights with a small private smile, clearly safe. The camera slowly pulls back and rises to show the full width of the ledge, the wall and the terrace above. No dialogue. Camera: slow pull-back from medium to wide, side angle, the ledge clearly visible, no one near any danger." + TAIL,
              cost=10, why_failed_on_A="new beat 11C (user option C, 2026-11-19); first frame is the last frame of the 11B clip"))

d9 = {x["shot"]: x for x in json.loads((E / "FLOW_SHOTLIST_V006.json").read_text(encoding="utf-8"))}["9A"]
p9 = d9["prompt_hi"].replace("मुबारक हो, समरीन! रेहान ने बताया। रिश्ता पक्का!", "मुबारक हो, समरीन! रेहान ने बताया। रिश्ता पक्का! वाह... किस्मत हो तो ऐसी, पैसे वाला लड़का मिल गया।")
p9 = p9.replace("Acting: bright and chatty, clapping once, milk can in hand;", "Acting: sly and sweetly gossipy, a smile that does not reach her eyes, a knowing sideways glance at the other women; she does NOT join her palms and does not clap; milk can in the other woman's frame is not hers;")
p9 += " Staging: only Mrs. Siddiqui speaks; Samreen stands silent with her lips closed, shocked and uncomfortable, her face clearly visible; the other neighbours murmur without words and do NOT join their palms (greet with a nod or hand on chest if at all). No bindi, no tilak, no sindoor, no joined-palm namaste gesture."
q.append(dict(priority=2, shot="9A", beat="Dairy: Mrs. Siddiqui congratulates Samreen with a gold-digger gossip line (user-instructed 2026-11-19); re-roll also removes the joined palms", line_devanagari="मुबारक हो, समरीन! रेहान ने बताया। रिश्ता पक्का! वाह... किस्मत हो तो ऐसी, पैसे वाला लड़का मिल गया।", still="stills/9A_F_v101.jpeg", prompt=p9, cost=10, why_failed_on_A="replaces 9A: neighbours joined palms (cultural rule) and the new gossip line"))

# audio-failure retries (Flow said "Audio generation failed"): simpler audio instructions, no music/diegetic-sound wording, no crowd-sound cues
for _x in q:
    if _x["shot"] in ("3D", "7E1"):
        _x["prompt"] = _x["prompt"].replace("no music score (diegetic sound only), ", "").replace("no burned-in dialogue text, no watermark, no logos, ", "")
        _x["why_failed_on_A"] += "; B: 'Audio generation failed' x2, retry with simplified audio instructions"

for _x in q:  # user 2026-11-19: Ammi is now Samreen's DAADI (about 70); spoken अम्मी/आंटी -> दादी
    for _k in ("prompt", "line_devanagari", "beat", "why_failed_on_A"):
        _v = _x.get(_k) or ""
        for _a, _b in (("Indian Muslim woman, 57", "Indian Muslim woman, about 70"), ("AMMI", "DAADI"), ("Ammi", "Daadi"), ("अम्मी", "दादी"), ("आंटी", "दादी"), ("Aunty", "Daadi")):
            _v = _v.replace(_a, _b)
        _x[_k] = _v

for _x in q:  # cultural rule 12d: every prompt carries the negative line
    if "bindi" not in _x["prompt"].lower() and _x["prompt"].startswith(("Cinematic", "Animate")):
        _x["prompt"] += " No bindi, no tilak, no sindoor, no joined-palm namaste gesture, no religious marks or temple imagery."

for _x in q:  # policy hygiene: no full names / titles in prompt text (names live in the story docs and on the image board only)
    import re as _re
    _x["prompt"] = _re.sub(r"(?i)\(?mrs\.? siddiqui\)?", "(the neighbour)", _x["prompt"])
    _x["prompt"] = (_x["prompt"].replace("(Mrs. Siddiqui)", "(the neighbour)").replace("Mrs. Siddiqui", "the neighbour")
                    .replace("समरीन फ़ातिमा", "समरीन"))
    if _x["shot"] == "4A":
        _x["line_devanagari"] = "अब अगली प्रतियोगी... समरीन!"

for _x in q:  # single-speaker 9C: Ammi alone (who-speaks rule 12e); Samreen's silent reaction is cut from existing frames in the edit
    if _x["shot"] == "9C":
        _x["still"] = "stills/9C_F_v103_AMMI.jpeg"
        _x["prompt"] = _x["prompt"].replace(" Staging", " Staging", 1) + " Only Ammi is in the frame, alone on the diwan with the plate of laddoos; no other person is visible. She speaks to someone just out of frame to her left; her lips move with every word."
        _x["why_failed_on_A"] = "SINGLE-SPEAKER method (Ammi alone) after the two-person takes mixed up who speaks"

for _x in q:  # 7E1 two-word line (user 2026-11-19)
    if _x["shot"] == "7E1":
        _x["prompt"] = _x["prompt"].replace('written in Devanagari: "वादा?"', 'written in Devanagari: "सच्ची... प्रॉमिस?"')
        _x["prompt"] = _x["prompt"].replace("quiet, eyes shining, a tiny hopeful question", "bright, wide-eyed and excited, a happy hopeful question, not teasing")
        _x["line_devanagari"] = "सच्ची... प्रॉमिस?"
        _x["beat"] = "Samreen, excited: 'Sachchi... promise?'"
# 7E2 redo (user 2026-11-19 3:49 PM): Subhan answers "हाँ, प्रॉमिस।" (replaces the title word said three times)
_d7 = {x["shot"]: x for x in json.loads((E / "FLOW_SHOTLIST_V006.json").read_text(encoding="utf-8"))}["7E2"]
_p7 = _d7["prompt_hi"].replace("no music score (diegetic sound only), ", "").replace("no burned-in dialogue text, no watermark, no logos, ", "").replace('"वादा।"', '"हाँ, प्रॉमिस।"')
_p7 += " No bindi, no tilak, no sindoor, no joined-palm namaste gesture, no religious marks or temple imagery."
# audio-failure retry (Flow: "Audio generation failed" x2 on the first 7E2): compact prompt, dialogue only, no extra sound cues
_i7 = _p7.find(" Setting:")
_p7 = (_p7[:_i7] + " Setting: Samreen's family rooftop at dusk, laundry lines, an old air cooler, potted plants. "
       "Action: Subhan nods warmly and answers her. Dialogue: Subhan is the ONLY person speaking, in a warm young male voice, natural colloquial Delhi Hindi, and says exactly this Hindi line written in Devanagari: \"हाँ, प्रॉमिस... पक्का।\" "
       "Camera: medium close-up on Subhan, facing the camera, lips clearly visible, very slow push-in. Only Subhan is in the frame. "
       "No subtitles, no captions, no on-screen text, no bindi, no tilak, no joined-palm namaste gesture.")
_p7 = _p7.replace('"वादा।"', '"हाँ, प्रॉमिस।"').replace("soft and certain, eyes on hers, a small nod", "warm and certain, a happy small nod, eyes on hers")
q.append(dict(priority=1, shot="7E2", beat="Subhan: 'Haan, promise... pakka.' (replaces 'Waada' said three times)", line_devanagari="हाँ, प्रॉमिस... पक्का।", still="stills/7E2_F_v102_FACEON.jpeg", prompt=_p7, cost=10,
              why_failed_on_A="user story change 2026-11-19: new line; the old take said वादा three times"))

for _x in q:  # 9C improved line (user 2026-11-19)
    if _x["shot"] == "9C":
        _x["prompt"] = _x["prompt"].replace("रेहान सुबह आया था। कह रहा था तुमने हाँ कर दी। बेटा... सुभान?", "रेहान सुबह आया था, लड्डू लाया था। कह रहा था तुमने हाँ कर दी। बेटा... और सुभान?")
        _x["line_devanagari"] = "रेहान सुबह आया था, लड्डू लाया था। कह रहा था तुमने हाँ कर दी। बेटा... और सुभान?"

for _x in q:  # 9C rebuilt as a clean single-speaker prompt (Ammi alone, improved line)
    if _x["shot"] == "9C":
        _x["prompt"] = ("Animate this exact frame as one continuous 8-second live-action shot; keep Ammi, her face, her clothes and the room exactly as in the frame. Cinematic Indian web-series drama, 35mm, warm tube-light grade. "
            "Characters: AMMI: Indian Muslim woman, 57, frail and thin, soft wrinkled face, grey hair under a light cotton dupatta, reading glasses on a cord, a dialysis bandage on the forearm. "
            "Setting: a small old drawing room with a diwan, framed Quranic calligraphy and a medicine shelf, daylight. "
            "Action: Ammi sits alone on the diwan with a plate of laddoos on her lap, looking up at someone just out of frame to her left, confused and tender; when she reaches the last words she gives a small dry cough. "
            "Dialogue: Ammi is the ONLY person speaking, in a soft, frail, warm older woman's voice, gentle and unhurried, natural colloquial Delhi Hindi (native Delhi speaker, everyday Hindustani, not formal, not an English accent), and says exactly this Hindi line written in Devanagari: \"रेहान सुबह आया था, लड्डू लाया था। कह रहा था तुमने हाँ कर दी। बेटा... और सुभान?\" "
            "Acting: hesitant, searching, one hand on the plate; natural lip movement matching each Hindi syllable. Camera: medium close-up, very slow push-in, her face clearly visible. Only Ammi is in the frame. "
            "No subtitles, no captions, no on-screen text, no lower thirds, no letters anywhere in frame, no extra fingers, no face drift, no bindi, no tilak, no sindoor, no joined-palm namaste gesture, no religious marks or temple imagery.")
# --- Scene 9 rewrite (user 2026-11-19): Daadi and Samreen exchange as single-speaker clips 9C1..9C5
q = [x for x in q if x["shot"] != "9C"]
_SET = "Setting: a small old drawing room with a diwan, framed Quranic calligraphy and a medicine shelf, daylight. "
_NEG = (" No subtitles, no captions, no on-screen text, no lower thirds, no letters anywhere in frame, no extra fingers, no face drift, no bindi, no tilak, no sindoor, "
        "no joined-palm namaste gesture, no religious marks or temple imagery.")
_VOICE_D = "in a soft, frail, warm older woman's voice, gentle and unhurried, natural colloquial Delhi Hindi (native Delhi speaker, everyday Hindustani, not formal, not an English accent)"
_VOICE_S = "in a clear female voice, controlled and flat, natural colloquial Delhi Hindi (native Delhi speaker, everyday Hindustani, not formal, not an English accent)"
_DCH = ("Characters: DAADI: Indian Muslim woman, about 70, frail and thin, soft wrinkled face, grey hair under a light cotton dupatta, reading glasses on a cord, a dialysis bandage on the forearm. ")
_SCH = ("Characters: SAMREEN: Indian woman, 27, soft oval face, fair-to-wheatish complexion, full cheeks, very long wavy black hair with a centre parting, brown almond-shaped eyes, small mole high on the forehead on her right side, small gold hoop earrings, a little tired around the eyes, dusty-rose cotton salwar kameez with a dupatta. ")
def _daadi(shot, line, action, pri=2, note=""):
    return dict(priority=pri, shot=shot, beat=note or "Daadi alone", line_devanagari=line, still="stills/9C_F_v103_AMMI.jpeg", cost=10,
        why_failed_on_A="scene 9 rewrite (user 2026-11-19); single speaker", prompt=("Animate this exact frame as one continuous 8-second live-action shot; keep Daadi, her face, clothes and the room exactly as in the frame. Cinematic Indian web-series drama, 35mm, warm tube-light grade. "
        + _DCH + _SET + "Action: " + action + ((" Dialogue: Daadi is the ONLY person speaking, " + _VOICE_D + ', and says exactly this Hindi line written in Devanagari: "%s" ' % line) if line else " No dialogue: nobody speaks in this clip, there are no words at all; the only sound is one small dry cough and quiet room tone. ")
        + "Camera: medium close-up, very slow push-in, her face clearly visible. Only Daadi is in the frame." + _NEG))
def _samreen(shot, line, action):
    return dict(priority=2, shot=shot, beat="Samreen alone (forced lie)", line_devanagari=line, still="stills/9C2_F_v101_SAMREEN.jpeg", cost=10,
        why_failed_on_A="scene 9 rewrite (user 2026-11-19); a forced lie: flat, hollow, eyes down, hands tight on her dupatta, a flicker of pain; first frame to be generated (free) from the locked Samreen 27 look",
        prompt=("Animate this exact frame as one continuous 8-second live-action shot; keep Samreen, her face, clothes and the room exactly as in the frame. Cinematic Indian web-series drama, 35mm, warm tube-light grade. "
        + _SCH + _SET + "Action: " + action + ' Dialogue: Samreen is the ONLY person speaking, ' + _VOICE_S + ', and says exactly this Hindi line written in Devanagari: "%s" ' % line
        + "Acting: a forced lie, flat and hollow, eyes down, hands tight on her dupatta, a flicker of pain; natural lip movement matching each Hindi syllable. She says the line exactly once and then stays silent, no extra words. Camera: medium close-up, her face clearly visible, slow push-in. Only Samreen is in the frame. The video contains no subtitles, no captions and no text overlay of any kind; the speech is heard only." + _NEG))
q.append(dict(priority=1, shot="9C1", beat="Daadi alone: Rehan came this morning (trimmed from the existing clip 9C_HI_r3_v001_AMMI_ALONE.mp4, 0-5.1 s): NO new credits", line_devanagari="रेहान सुबह आया था, लड्डू लाया था। कह रहा था तुमने हाँ कर दी।",
              still="(existing clip, trimmed)", prompt="DONE: clips/9C1_HI_r2_v001.mp4", cost=0, why_failed_on_A="trim of the Daadi-alone take"))
q.append(_samreen("9C2", "हाँ, मैं उसके साथ ज़्यादा ख़ुश रहूँगी।", "Samreen sits on the diwan, hands tight on her dupatta, eyes down on her lap, then says the line without looking up."))
q.append(dict(priority=1, shot="9C3", beat="Daadi alone: 'And Subhan?' (trimmed from the same clip, 6.0-8.0 s): NO new credits", line_devanagari="और सुभान?",
              still="(existing clip, trimmed)", prompt="DONE: clips/9C3_HI_r2_v001.mp4", cost=0, why_failed_on_A="trim of the Daadi-alone take"))
q.append(_samreen("9C4", "वो ग़रीब अपना ख़याल तो रख नहीं सकता। मेरी ज़रूरतें कैसे पूरी करेगा?", "Samreen, eyes down and hollow, says the line; on the last word a flicker of pain crosses her face and she swallows."))
q.append(_daadi("9C5", "", "Daadi listens, then gives a small dry cough and looks down; she says nothing; the room falls silent.", pri=2, note="Daadi coughs, then silence (no speech)"))
# 8L redo: the existing clip has Rehan saying "आंटी को कल बताएँगे"; the character is now Daadi
_v8 = {x["shot"]: x for x in json.loads((E / "FLOW_SHOTLIST_V006.json").read_text(encoding="utf-8"))}["8L"]
_p8 = _v8["prompt_hi"].replace("आंटी", "दादी").replace("AMMI", "DAADI").replace("Ammi", "Daadi").replace("Aunty", "Daadi") + _NEG
q.append(dict(priority=3, shot="8L", beat="Rehan, calm: 'we'll tell Daadi tomorrow' (Daadi rename: the old clip says Aunty)", line_devanagari="दादी को कल बताएँगे। साथ में।",
              still="stills/8L_F_v101.jpeg", prompt=_p8, cost=10, why_failed_on_A="rename redo (user 2026-11-19): spoken word changes from आंटी to दादी"))
# 9A single-speaker rebuild (who-speaks rule; user gossip line 2026-11-19): the neighbour alone; silent neighbour cutaways come from the existing 9A clip in the edit
q = [x for x in q if x["shot"] != "9A"]
_L9A = "मुबारक हो, समरीन! रेहान ने बताया। रिश्ता पक्का! वाह... किस्मत हो तो ऐसी, पैसे वाला लड़का मिल गया।"
q.append(dict(priority=2, shot="9A", beat="Dairy lane: the neighbour alone congratulates Samreen with the gossip line (single speaker; silent neighbour cutaways in the edit)", line_devanagari=_L9A,
              still="stills/9A_F_v102_SOLO.jpeg", cost=10, why_failed_on_A="replaces 9A: neighbours joined palms (cultural rule) and the new gossip line; one speaker per clip",
              prompt=("Animate this exact frame as one continuous 8-second live-action shot; keep the woman, her face, clothes and the dairy lane exactly as in the frame. Cinematic Indian web-series drama, 35mm, natural morning light. "
                      "Characters: a brisk, chatty middle-aged neighbour woman in a printed salwar suit with a dupatta over her head. Setting: a narrow dairy lane with steel milk cans and a weighing scale, brick walls, a few neighbours far behind. "
                      "Action: she leans slightly forward toward someone just out of frame and speaks with a sly, sweetly gossipy smile that does not reach her eyes, a knowing sideways glance. "
                      "Dialogue: she is the ONLY person speaking, in a brisk, chatty middle-aged woman's voice, natural colloquial Delhi Hindi (native Delhi speaker, everyday Hindustani, not formal, not an English accent), and says exactly this Hindi line written in Devanagari: \"" + _L9A + "\" "
                      "Camera: medium close-up, slow push-in, her face clearly visible. Only she is in the frame. No subtitles, no captions, no on-screen text, no bindi, no tilak, no sindoor, no joined-palm namaste gesture, no religious marks.")))

# 1E recreate (user 2026-11-19 7:36 PM): angry street-natural Delhi line, Rehan only, on screen
_L1E = "मर्द है तो सामने आ, भोसड़ीके!"
q = [x for x in q if x["shot"] != "1E"]
q.append(dict(priority=1, shot="1E", beat="Rehan, angry, calls out the intruder (user line change 2026-11-19)", line_devanagari=_L1E, still="stills/1E_F_v004.png", cost=10,
              why_failed_on_A="recreate: the first Hindi take sounded stiff; the line is now street-natural and angry",
              prompt=("Animate this exact frame as one continuous 8-second live-action shot; keep Rehan, his face, his white vest, the staircase and the dark room exactly as in the frame. Cinematic Indian web-series drama, 35mm, low-key night light. "
                      "Characters: REHAN: Indian man, 34, fit athletic build, close-trimmed full black beard, short black hair side-parted, a thin silver chain at the throat, shadows under the eyes, wearing a white vest. Setting: his dark drawing room at night, the switched-off television flickers with grey static. "
                      "Action: Rehan stares into the dark room, his jaw tight, then barks the line toward the TV. Dialogue: Rehan is the ONLY person speaking, in a deep male voice, angry and rough, street-natural Delhi Hindi (native Delhi speaker, everyday Hindustani, not formal, not an English accent), and says exactly this Hindi line written in Devanagari: \"" + _L1E + "\" "
                      "Acting: cold fury, a sharp breath, then silence; natural lip movement matching each Hindi syllable. Camera: medium close-up, slow push-in, his face clearly visible. Only Rehan is in the frame. "
                      "No subtitles, no captions, no on-screen text, no extra fingers, no face drift, no bindi, no tilak, no joined-palm namaste gesture.")))
q.sort(key=lambda z: (z["priority"], z["shot"]))
(E / "FLOW_QUEUE_V008_ACCOUNT_B.json").write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")
tot = sum(x["cost"] for x in q)
md = ["# EP1 fill queue for account B (V008)", "", f"All still-only shots into motion, all English-speech clips into Hindi (no dubbing), plus fixes. Devanagari lines inside prompts, English instructions. Total **{tot} credits** if everything is rolled (Veo 3.1 Lite, 10 each).",
      "Priority 1 = story jumps / still shots; 2 = English to Hindi; 3 = fixes. Account A is spending its 38 on 5A, 8A, 4A first.", "",
      "| Pri | Shot | Beat | Line (Devanagari) | Still | Cr | Note |", "|---|---|---|---|---|---|---|"]
for x in q:
    md.append(f"| {x['priority']} | {x['shot']} | {x['beat']} | {x['line_devanagari']} | `{x['still']}` | {x['cost']} | {x['why_failed_on_A']} |")
(E / "FLOW_QUEUE_V008_ACCOUNT_B.md").write_text("\n".join(md), encoding="utf-8")
print(len(q), "entries", tot, "credits")
