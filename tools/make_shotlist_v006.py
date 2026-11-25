"""Build S01E01 FLOW_SHOTLIST_V006 (HINDI short cut) from V005 and episodes/S01E01/screenplay_v5_hindi_short.md.
Same 42 shots as V005. Each spoken line is given in Roman Hinglish and in Devanagari; in the Flow prompt the line is written in
Devanagari (Flow pronounces it properly) and every instruction to Flow stays in English. Also writes docs/EP1_DUBBING_TRIAGE.md data
(lines per shot for the later voiceover). V003/V004/V005 are untouched.
Run: python -I tools/make_shotlist_v006.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EP = ROOT / "episodes" / "S01E01"
V5 = json.loads((EP / "FLOW_SHOTLIST_V005.json").read_text(encoding="utf-8"))

HV = "natural colloquial Delhi Hindi (native Delhi speaker, everyday Hindustani, not formal, not an English accent)"
VOICE = {
    "Subhan": "a warm, slightly husky young male baritone, playful and soft, " + HV,
    "Samreen": "a clear warm female alto, precise and controlled, " + HV,
    "Rehan": "a deep, slow male bass-baritone, polite on the surface, " + HV,
    "Ammi": "a soft, frail, warm older woman's voice, gentle and unhurried, " + HV,
    "Siddiqui": "a brisk, chatty middle-aged woman's voice, neighbourly and a little nosy, " + HV,
    "Commentator": "a loud, cheerful male stadium announcer, " + HV,
}
GENDER = {"Subhan": "male", "Samreen": "female", "Rehan": "male", "Ammi": "female", "Siddiqui": "female", "Commentator": "male"}

# shot: (speaker, Roman Hinglish, Devanagari)
HI = {
 "1E": ("Rehan", "Mard hai toh saamne aa.", "मर्द है तो सामने आ।"),
 "2D": ("Samreen", "Feedback loop ulta laga hai. Sensor bol raha hai 'bhar gaya', aur tumhara valve sun hi nahi raha.", "फ़ीडबैक लूप उल्टा लगा है। सेंसर बोल रहा है 'भर गया', और तुम्हारा वाल्व सुन ही नहीं रहा।"),
 "2E1": ("Subhan", "Valve ka attitude problem hai.", "वाल्व का ऐटिट्यूड प्रॉब्लम है।"),
 "2E2": ("Samreen", "Nahi. Valve ke engineer ka problem hai.", "नहीं। वाल्व के इंजीनियर का प्रॉब्लम है।"),
 "2F": ("Samreen", "Aur fail-safe kahan hai? Agar pressure badhe, toh system ko khud band hona chahiye. Warna... ye.", "और फ़ेल-सेफ़ कहाँ है? अगर प्रेशर बढ़े, तो सिस्टम को ख़ुद बंद होना चाहिए। वरना... ये।"),
 "2G": ("Subhan", "Tum toh machine ki doctor ho.", "तुम तो मशीन की डॉक्टर हो।"),
 "3A2": ("Samreen", "Pheeki hai kyunki tum cheeni daalna bhool gaye.", "फीकी है क्योंकि तुम चीनी डालना भूल गए।"),
 "4A": ("Commentator", "Ab next participant... Chemical Engineering department se... Samreen Fatima!", "अब नेक्स्ट पार्टिसिपेंट... केमिकल इंजीनियरिंग डिपार्टमेंट से... समरीन फ़ातिमा!"),
 "4F1": ("Subhan", "Darr nahi lagta upar?", "डर नहीं लगता ऊपर?"),
 "4G": ("Samreen", "Rassi pe darr nahi lagta. ... Zameen pe logon se lagta hai.", "रस्सी पे डर नहीं लगता। ... ज़मीन पे लोगों से लगता है।"),
 "5B1": ("Ammi", "Subhan! Aaj phir chhodne aaya? Andar aa, beta. Chai pee ke jaana.", "सुभान! आज फिर छोड़ने आया? अंदर आ, बेटा। चाय पी के जाना।"),
 "5C2": ("Samreen", "Ammi, ye chai mein cheeni daalna bhool jaata hai.", "अम्मी, ये चाय में चीनी डालना भूल जाता है।"),
 "5C3": ("Subhan", "Ek baar! Ek baar bhoola tha. Chaar saal pehle.", "एक बार! एक बार भूला था। चार साल पहले।"),
 "5F": ("Rehan", "Pata tha. Subah se aapka dabba khaali baj raha tha, Aunty.", "पता था। सुबह से आपका डब्बा ख़ाली बज रहा था, आंटी।"),
 "5G2": ("Rehan", "Aunty, aur ek baat. Hospital ka pichhla bill maine clear kar diya hai. Aap tension mat lo.", "आंटी, और एक बात। हॉस्पिटल का पिछला बिल मैंने क्लियर कर दिया है। आप टेंशन मत लो।"),
 "5I3": ("Rehan", "Main yahin rehta hoon. Hamesha se.", "मैं यहीं रहता हूँ। हमेशा से।"),
 "5J2": ("Samreen", "Haan. Sab yahi kehte hain.", "हाँ। सब यही कहते हैं।"),
 "6D": ("Rehan", "Chhe rakh. Paisa woh de rahe hain.", "छह रख। पैसा वो दे रहे हैं।"),
 "7C": ("Subhan", "Do saal. Phir main Ammi se baat karunga. Proper. Abhi ke liye... ye.", "दो साल। फिर मैं अम्मी से बात करूँगा। प्रॉपर। अभी के लिए... ये।"),
 "7E1": ("Samreen", "Waada?", "वादा?"),
 "7E2": ("Subhan", "Waada.", "वादा।"),
 "8E": ("Rehan", "Main tumse shaadi karna chahta hoon, Samreen.", "मैं तुमसे शादी करना चाहता हूँ, समरीन।"),
 "8F3": ("Samreen", "Rehan bhai... main Subhan se pyaar karti hoon. Hum shaadi karne wale hain. Aap ye baat dobara mat kehna.", "रेहान भाई... मैं सुभान से प्यार करती हूँ। हम शादी करने वाले हैं। आप ये बात दोबारा मत कहना।"),
 "8H": ("Rehan", "Maangne ki zaroorat hi nahi padi na. Kyunki main tha. Haan bolo... ya neeche dekho.", "माँगने की ज़रूरत ही नहीं पड़ी ना। क्योंकि मैं था। हाँ बोलो... या नीचे देखो।"),
 "8K1": ("Samreen", "Theek hai! Theek hai... Haan.", "ठीक है! ठीक है... हाँ।"),
 "8L": ("Rehan", "Aunty ko kal batayenge. Saath mein.", "आंटी को कल बताएँगे। साथ में।"),
 "9A": ("Siddiqui", "Mubarak ho, Samreen! Rehan ne bataya. Rishta pakka!", "मुबारक हो, समरीन! रेहान ने बताया। रिश्ता पक्का!"),
 "9C": ("Ammi", "Rehan subah aaya tha. Bol raha tha tumne haan kar di. Beta... Subhan?", "रेहान सुबह आया था। बोल रहा था तुमने हाँ कर दी। बेटा... सुभान?"),
 "10D3": ("Samreen", "Main tumse shaadi nahi kar sakti. ... Main tumse pyaar nahi karti, Subhan.", "मैं तुमसे शादी नहीं कर सकती। ... मैं तुमसे प्यार नहीं करती, सुभान।"),
 "10E": ("Subhan", "Ek baar. Ek baar meri aankhon mein dekh ke bolo.", "एक बार। एक बार मेरी आँखों में देख के बोलो।"),
 "10G": ("Samreen", "Koi 'hum' nahi hai. ... Mujhe dhoondhna mat.", "कोई 'हम' नहीं है। ... मुझे ढूँढना मत।"),
 "11B": ("Ammi", "Beta, Samreen raazi hai, Allah ka shukr...", "बेटा, समरीन राज़ी है, अल्लाह का शुक्र..."),
}


# REVISION 2 (coordinator/user, 2026-11-18): shorter, plainer lines, English loanwords avoided where the story allows.
# The first-draft lines stay in HI_V1 and in the JSON (dialogue_devanagari_v1) for history.
HI_V1 = dict(HI)
HI.update({
 "5I1": ("Rehan", "Aap... Subhan? Software wale?", "आप... सुभान? सॉफ़्टवेयर वाले?"),
 "8C1": ("Rehan", "Doctor kehta hai transplant karna padega. Saal bhar mein. Bahut paisa lagega.", "डॉक्टर कहता है ट्रांसप्लांट करना पड़ेगा। साल भर में। बहुत पैसा लगेगा।"),
 "4B": ("Subhan", "Chalo, machine ki doctor!", "चलो, मशीन की डॉक्टर!"),
})
HI.update({
 "2E1": ("Subhan", "Is nal ka dimaag kharab hai.", "इस नल का दिमाग़ ख़राब है।"),
 "2E2": ("Samreen", "Nahi. Engineer ka dimaag kharab hai.", "नहीं। इंजीनियर का दिमाग़ ख़राब है।"),
 "2D": ("Samreen", "Tumhara loop ulta laga hai. Sensor bole 'bhar gaya', aur nal sunta hi nahi.", "तुम्हारा लूप उल्टा लगा है। सेंसर बोले 'भर गया', और नल सुनता ही नहीं।"),
 "2F": ("Samreen", "Fail-safe kahan hai? Pressure badhe, toh sab khud band hona chahiye. Warna... ye.", "फ़ेल-सेफ़ कहाँ है? प्रेशर बढ़े, तो सब ख़ुद बंद होना चाहिए। वरना... ये।"),
 "2G": ("Subhan", "Tum toh machine ki doctor ho.", "तुम तो मशीन की डॉक्टर हो।"),
 "3A2": ("Samreen", "Pheeki hai, tum cheeni daalna bhool gaye.", "फीकी है, तुम चीनी डालना भूल गए।"),
 "4A": ("Commentator", "Ab agli participant... Samreen Fatima!", "अब अगली प्रतियोगी... समरीन फ़ातिमा!"),
 "4F1": ("Subhan", "Upar darr nahi lagta?", "ऊपर डर नहीं लगता?"),
 "5B1": ("Ammi", "Subhan, beta! Aaj phir chhodne aaya? Andar aa, chai pee ke jaana.", "सुभान, बेटा! आज फिर छोड़ने आया? अंदर आ, चाय पी के जाना।"),
 "8F3": ("Samreen", "Rehan bhai... main Subhan se pyaar karti hoon. Hum shaadi karne wale hain.", "रेहान भाई... मैं सुभान से प्यार करती हूँ। हम शादी करने वाले हैं।"),
 "8H": ("Rehan", "Maangne ki zaroorat nahi padi. Kyunki main tha. Haan bolo... ya neeche dekho.", "माँगने की ज़रूरत नहीं पड़ी। क्योंकि मैं था। हाँ बोलो... या नीचे देखो।"),
 "9C": ("Ammi", "Rehan subah aaya tha. Keh raha tha tumne haan kar di. Beta... Subhan?", "रेहान सुबह आया था। कह रहा था तुमने हाँ कर दी। बेटा... सुभान?"),
 "11B": ("Ammi", "Beta, Samreen raazi hai, Allah ka shukr.", "बेटा, समरीन राज़ी है, अल्लाह का शुक्र।"),
})

# triage of the finished clips (English speech) — see docs/EP1_DUBBING_TRIAGE.md
TRIAGE = {
 "1A": "KEEP", "1B": "KEEP", "1C": "KEEP", "1F": "KEEP", "3B": "KEEP", "3F": "KEEP", "4C": "KEEP", "4D": "KEEP", "4E": "KEEP",
 "2D": "KEEP-AND-DUB", "5C3": "KEEP-AND-DUB", "5F": "KEEP-AND-DUB", "5G2": "KEEP-AND-DUB", "4F1": "KEEP-AND-DUB", "4G": "KEEP-AND-DUB",
 "5I3": "KEEP-AND-DUB", "6D": "KEEP-AND-DUB", "7C": "KEEP-AND-DUB", "7E1": "KEEP-AND-DUB (if it finishes)",
 "2E1": "REDO IN HINDI (close-up speaking face)", "2E2": "REDO IN HINDI (close-up speaking face)", "2F": "REDO IN HINDI (close-up speaking face)",
 "2G": "REDO IN HINDI (close-up + bindi flaw)", "5B1": "REDO IN HINDI (close-up speaking face)", "5J2": "REDO IN HINDI (close-up speaking face)",
 "3A2": "NEW IN HINDI (English take rejected)", "5C2": "NEW IN HINDI (English take rejected)",
}


def hindi_segment(shot, speaker, dev, who, act, listeners, offscreen=None):
    g = GENDER[speaker]
    if offscreen:
        return (f"Dialogue: {offscreen}, in a {g} voice, {VOICE[speaker]}, says exactly this Hindi line written in Devanagari: \"{dev}\" "
                f"Acting: {act}; natural lip movement matching each Hindi syllable. {listeners}").strip()
    return (f"Dialogue: {who} is the ONLY person speaking, in a {g} voice, {VOICE[speaker]}, and says exactly this Hindi line written in "
            f"Devanagari: \"{dev}\" Acting: {act}; natural lip movement matching each Hindi syllable. {listeners}").strip()


SPECIAL = {  # newly designed compositions (empty set, voice off-screen) and the voice-note shot
    "1E": ("Animate this exact frame as one continuous 8-second live-action shot; keep the dark room exactly as in the frame. Cinematic Indian web-series drama, 35mm, low-key night light. "
           "A static wide shot of an empty dark drawing room at night. The switched-off television flickers faintly with grey static and a faint, warm, old love song plays from it, two young voices laughing as they sing; the song stops mid-word. Silence, only the wall clock ticking. "
           "Dialogue: a man's voice, off-screen, from the top of the stairs, a deep, slow male bass-baritone, calm and low, " + HV + ", says exactly this Hindi line written in Devanagari: \"{dev}\" "
           "Nobody is visible on screen. Sound: the faint song, the clock, his voice. No subtitles, no captions, no on-screen text, no letters anywhere, no logos, no watermark, no music score, no people on screen, no cuts, no overlays."),
    "4A": ("Animate this exact frame as one continuous 8-second live-action shot; keep the sports hall exactly as in the frame. Cinematic Indian web-series drama, 35mm, natural colour grade. "
           "A static wide shot of the empty sports hall: the climbing rope hangs still over the crash mat, daylight through the high windows. The hall loudspeaker crackles and a cheerful announcer's voice comes from it. "
           "Dialogue: an off-screen male announcer over the hall PA, a loud, cheerful stadium announcer, " + HV + ", says exactly this Hindi line written in Devanagari: \"{dev}\" "
           "Nobody is visible on screen. Sound: PA crackle, the announcement, light applause from off-screen. No subtitles, no captions, no on-screen text, no letters anywhere, no logos, no watermark, no music score, no people on screen, no cuts, no overlays."),
}


def rebuild(x, speaker, dev):
    if x["shot"] in SPECIAL:
        return SPECIAL[x["shot"]].replace("{dev}", dev)
    if x["shot"] == "11B":
        p = x["prompt"]
        i, j = p.find("Dialogue: "), p.find(" Camera:")
        seg = hindi_segment("11B", speaker, dev, "", "a tired, happy older woman recording a voice note, a small warm laugh",
                            "The bearded man (Rehan) on screen keeps lips closed and is not speaking.",
                            offscreen="Ammi's voice, heard from a phone voice note playing on Rehan's phone (nobody on screen moves their lips)")
        return p[:i] + seg + p[j:]
    p = x["prompt"]
    act = x.get("acting") or "natural, in character"
    i = p.find("Dialogue: ")
    j = p.find(" Camera:", i if i >= 0 else 0)
    if i < 0:  # silent insert in V004: add a dialogue sentence before Camera
        spk = {"Rehan": "the broad-shouldered bearded man in the off-white kurta-pyjama (Rehan)", "Samreen": "the young woman with long black hair (Samreen)",
               "Subhan": "the curly-haired young man (Subhan)", "Ammi": "the frail grey-haired older woman (Ammi)"}.get(speaker, speaker)
        seg = hindi_segment(x["shot"], speaker, dev, spk, act, "")
        return p[:j] + " " + seg + p[j:] if j >= 0 else p + " " + seg
    seg = p[i:j]
    m = re.search(r'" (?=The |the )', seg[seg.find('"') + 1:])
    listeners = seg[seg.find('"') + 1 + m.start() + 2:].strip() if m else ""
    if " is the ONLY person speaking" in seg:
        who = seg[len("Dialogue: "):seg.index(" is the ONLY person speaking")]
        new = hindi_segment(x["shot"], speaker, dev, who, act, listeners)
    else:
        off = "An off-screen announcer's voice over a crackly hall PA" if speaker == "Commentator" else \
              "Ammi's voice, heard from a phone voice note (nobody on screen moves their lips)" if speaker == "Ammi" and x["shot"] == "11B" else "A man's voice, off-screen"
        new = hindi_segment(x["shot"], speaker, dev, "", act, listeners, offscreen=off)
    return p[:i] + new + p[j:]


def main():
    out, n_new, n_redo = [], 0, 0
    for x in V5:
        y = dict(x)
        shot = x["shot"]
        y["triage"] = TRIAGE.get(shot, "")
        if shot in HI:
            sp, roman, dev = HI[shot]
            y["dialogue_hinglish"], y["dialogue_devanagari"], y["speaker_v006"] = roman, dev, sp
            if shot in HI_V1 and HI_V1[shot][2] != dev:
                y["dialogue_devanagari_v1"] = HI_V1[shot][2]
            y["dialogue_english_v005"] = x.get("dialogue_english")
        redo_shots = {"2E1", "2E2", "2F", "2G", "5B1", "5J2"}
        new_shots = {"3A2", "5C2", "7E2", "8E", "8F3", "8H", "8K1", "8L", "9A", "9C", "10D3", "10E", "10G", "11B", "1E", "4A"}
        if shot in redo_shots | new_shots:
            if x["kind"] == "new":
                base = x
            else:  # fallback or finished: build from the V004 prompt
                v4 = {s["shot"]: s for s in json.loads((EP / "FLOW_SHOTLIST_V004.json").read_text(encoding="utf-8"))}[shot]
                base = dict(v4)
            y["prompt_hi"] = rebuild(base, HI[shot][0], HI[shot][2])
            y["kind_v006"] = "redo_hindi" if shot in redo_shots else "new_hindi"
            n_redo += shot in redo_shots
            n_new += shot in new_shots
        elif shot in HI:
            y["kind_v006"] = "keep_and_dub"
        else:
            y["kind_v006"] = "keep" if x["kind"] in ("done",) else "still_only"
        out.append(y)
    v4 = {x["shot"]: x for x in json.loads((EP / "FLOW_SHOTLIST_V004.json").read_text(encoding="utf-8"))}
    for shot in ("5I1", "8C1"):  # bridging shots added after the story-sequence check (not in V005)
        base = dict(v4[shot])
        base["acting"] = base.get("acting")
        y = dict(base)
        y["speaker_v006"], y["dialogue_hinglish"], y["dialogue_devanagari"] = HI[shot][0], HI[shot][1], HI[shot][2]
        y["prompt_hi"] = rebuild(base, HI[shot][0], HI[shot][2])
        y["kind_v006"] = "new_hindi"
        y["scene_v005"] = base.get("scene", "")
        y["edit_seconds"] = 5
        y["triage"] = "NEW BRIDGE SHOT (story sequence check)"
        out.append(y)
        n_new += 1
    (EP / "FLOW_SHOTLIST_V006.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    md = ["# S01E01 — Flow/Veo shot list V006 (HINDI SHORT CUT, ~5-6 min)", "",
          f"Built from V005 by `tools/make_shotlist_v006.py`. **{n_new} new Hindi clips + {n_redo} close-up redos in Hindi** to generate (Lite, 10 credits each = {10 * (n_new + n_redo)}; allow ~20% re-rolls = about {round(12 * (n_new + n_redo))}). "
          "Finished clips with English speech are kept and dubbed later (speech muted and replaced by the three main voices). Lines are written in Devanagari in the prompts; every instruction to Flow is English.", ""]
    scene = None
    for y in out:
        if y["scene_v005"] != scene:
            scene = y["scene_v005"]
            md += [f"## {scene}", ""]
        md += [f"### {y['shot']} · {y['edit_seconds']}s · {y['kind_v006'].upper()} · {y.get('triage', '')}"]
        if y.get("dialogue_hinglish"):
            md += [f"**{y['speaker_v006']}:** {y['dialogue_hinglish']}  /  {y['dialogue_devanagari']}"]
        if y.get("prompt_hi"):
            md += ["```", y["prompt_hi"], "```"]
        md += [""]
    (EP / "FLOW_SHOTLIST_V006.md").write_text("\n".join(md), encoding="utf-8")
    print("new hindi:", n_new, "redo hindi:", n_redo, "credits:", 10 * (n_new + n_redo))


if __name__ == "__main__":
    main()
