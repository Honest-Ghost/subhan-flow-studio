"""Write docs/STORY/EP01_WAADA.md from the approved Hindi cut (screenplay_v5 + sequence data in build_ep1_sequence.py).
Run: python -X utf8 tools/build_story_ep01.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_ep1_sequence as bs  # noqa: E402

R = Path(__file__).resolve().parent.parent
rows = []
for n, (scene, beat, shot, kind, src, secs, tag, lang, line, flags) in enumerate(bs.SEQ, 1):
    status = {"clip": f"clip `{src}`", "card": "edit card", "still": "gated still + push-in", "new": (f"clip `{src}`" if (R/"renders/S01E01/clips"/src).exists() else f"clip `{src}` NOT YET MADE (still + push-in shown; queued for account B)")}[kind]
    rows.append(f"| {n:02d} | {shot} | {scene} | {beat} | {lang} | {line} | {status} | {flags} |")

TEXT = """# EP01 · "WAADA" (The Promise)

> **LOCKED: change only on explicit user instruction.** Every shot list, clip and edit derives from this file. If a clip or edit must deviate, ask the user first. Changes are logged at the bottom and in `docs/STORY/CHANGELOG.md`.

**Season 1, Episode 1 · runtime target 5-6 min (current cut about 5:17 plus time cards) · language: natural Delhi Hinglish (Roman here, Devanagari for the lines that go into Flow prompts) · no superhero names on screen.**
**Source of truth for this file:** the approved Ep1 Hindi short cut (`docs/STORY/archive/EP01_screenplay_v5_hindi_short_source.md`, derived from the approved long screenplay `archive/EP01_screenplay_v0.1_25min.md` and the Season Treatment).

## Logline
Seven years of love between two brilliant engineering students ends in one night: a neighbour who "helped" them for years uses her sick grandmother's dialysis bills and a staged threat from a rooftop parapet to take Samreen from Subhan. We open on the present, 2:17 AM, with a ghost at his door, and end on the lie that holds the whole season together.

## Characters in this episode (look per period; faces fixed by the approved references)
| Character | Age / look | Costume | Voice (Flow preset) |
|---|---|---|---|
| Subhan | 23 (college), 26 (office) | lab coat over checked shirt; plaid flannel + tee; light-blue formal shirt, lanyard, light stubble | Achird, warm, playful, soft |
| Samreen | 24 (college), 27 (present) | single braid + bobby pin and lab coat; loose hair, lavender kameez + sage dupatta; bun + navy tracksuit; dusty-rose salwar kameez + dupatta, mole on her right forehead | Despina, precise, controlled |
| Rehan | 30 (past), 34 (cold open) | off-white kurta-pyjama, gold watch; white vest + lungi at night | Algenib, deep, slow, polite |
| Daadi (Samreen's grandmother) | about 70, frail, dialysis bandage on the forearm | cream dupatta, glasses on a cord | Callirrhoe, soft |
| Mrs. Siddiqui | about 55, neighbour | printed salwar suit, dupatta | Aoede, brisk |
| Shera | 39-43, ex-army (only mentioned in the CCTV scene) | grey security uniform | Alnilam |

## Scenes (in order)
**SC01 · Teen khatke (cold open, present, November 2026, 2:17 AM, Rehan's house).** Purpose: horror hook without showing Subhan. Rehan (34) wakes to three knocks; a CCTV glitch shows a hooded shape at the gate; he comes down the stairs past a closed door with light under it (Samreen's room); a dead TV plays the college song "Phiki Chai" and cuts mid-word; **REHAN (angry, street-natural): "Mard hai toh saamne aa, bhosdike!"** (मर्द है तो सामने आ, भोसड़ीके!) *[user-instructed 2026-11-19]* A scarred hand holds a photo of two students in lab coats; the lamp clicks off. Card **७ साल पहले**. Music/ambience: ticking clock, heater, then the tinny song.
**SC02 · Valve ulta hai (college lab, day, August 2019).** Purpose: the meet-cute; plant the fail-safe idea and the bobby pin. Samreen (24) fixes Subhan's overflowing rig without looking up; signature lines: *Samreen:* "Feedback loop ulta laga hai..." *Subhan:* "Valve ka attitude problem hai." *Samreen:* "Nahi. Valve ke engineer ka problem hai." *Samreen:* "Aur fail-safe kahan hai? Agar pressure badhe... system ko khud band hona chahiye. Warna... ye." *Subhan:* "Tum toh machine ki doctor ho." (bobby-pin move). Ambience: lab hum, water.
**Card चार साल.**
**SC03 · Canteen, college years.** Purpose: the song is born; "machine doctor" nickname; Samreen tops the merit list. *Samreen:* "Pheeki hai, tum cheeni daalna bhool gaye." He taps "phiki chai, phiki chai"; merit list (Samreen first); her phone: "padhai kar lo, machine ki doctor". Music: the hummed Phiki Chai motif (original song).
**SC04 · Rassi (sports hall).** Purpose: plant Samreen's rope agility (needed in Ep8). Announcer calls her; Subhan in the stands: "Chalo, machine ki doctor!"; the climb, the inversion, the spiral drop; on the steps, bandaged rope burns: *Subhan:* "Upar darr nahi lagta?" *Samreen:* "Rassi pe darr nahi lagta... Zameen pe logon se lagta hai." She rests her head on his shoulder. Ambience: hall echo, applause.
**Card तीन साल बाद.**
**SC05 · Padosi (Noor Gali, November 2022, evening).** Purpose: Daadi, the money pressure, Rehan's watching and his "help" as a leash. Establishing shot of the two houses (Samreen's old green house; Rehan's new house with four CCTV cameras and the Shera Security board; Rehan on his balcony). Daadi: "Subhan, beta! Aaj phir chhodne aaya?..." Samreen: "Daadi, ye chai mein cheeni daalna bhool jaata hai." Subhan: "Ek baar! Ek baar bhoola tha." Rehan arrives with a full cylinder ("Pata tha. Subah se aapka dabba khaali baj raha tha, Daadi."), pays the hospital bill, and asks Subhan "Aap... Subhan? Software wale?"; handshake held too long: "Main yahin rehta hoon. Hamesha se." Subhan: "Accha aadmi hai." Samreen: "Haan. Sab yahi kehte hain."
**SC06 · Monitor (PRESENT DAY, Rehan's office, night; cut directly after the cold open) [user-instructed 2026-11-25: moved from the past to the present so the audience reads it as Rehan preparing for Subhan's return; a corner tag TODAY / आज / آج marks it].** Purpose: his obsession through behaviour. CCTV wall; one monitor on Samreen's door; he rewinds Subhan's goodbye. **REHAN:** "Chaar nahi, chhe guard rakho. Paisa woh de rahe hain." (sets up the over-armed guards in Ep7).
**SC07 · Chaandi ki angoothi (Samreen's roof, dusk).** *Subhan:* "Do saal. Phir main Daadi se baat karunga. Proper." He gives a thin silver ring in tissue "for now"; she threads it on a chain. *Samreen* (excited, bright, wide-eyed, happy, not teasing): "Sachchi... promise?" (सच्ची... प्रॉमिस?) *Subhan:* "Haan, promise... pakka." (हाँ, प्रॉमिस... पक्का।) *[user-instructed 2026-11-19: replaces "Waada? ... Pakka?" / "Waada."; the title WAADA and the ring theme stay.]* A figure at the higher parapet steps out of sight.
**Card कुछ हफ़्ते बाद.**
**SC08 · Parapet (night, Samreen's house and Rehan's terrace).** Purpose: the signature blackmail beat. Samreen's phone lights up; Daadi sleeps; she goes up. *Rehan* explains the transplant: "Doctor kehta hai transplant karna padega. Saal bhar mein. Bahut paisa lagega." He proposes: "Main tumse shaadi karna chahta hoon, Samreen." *Samreen:* "Rehan bhai... main Subhan se pyaar karti hoon. Hum shaadi karne wale hain." He climbs onto the parapet: "Maangne ki zaroorat nahi padi. Kyunki main tha. Haan bolo... ya neeche dekho." She grabs his wrist: "Theek hai! Theek hai... Haan." *Rehan* (calm): "Daadi ko kal batayenge. Saath mein." The camera stays at terrace level; **the ledge is never shown until SC11**.
**Card अगली सुबह.**
**SC09 · Rishta pakka (dairy lane, morning; Samreen's house).** Mrs. Siddiqui (sly, with a smile that does not reach her eyes): "Mubarak ho, Samreen! Rehan ne bataya. Rishta pakka! Wah... kismat ho toh aisi, paise wala ladka mil gaya." (मुबारक हो, समरीन! रेहान ने बताया। रिश्ता पक्का! वाह... किस्मत हो तो ऐसी, पैसे वाला लड़का मिल गया।) *[user-instructed 2026-11-19: the mohalla reads Samreen as a gold digger; the audience knows it is false.]* *[user-instructed 2026-11-19: Ammi is now Samreen's DAADI (grandmother); the exchange is rewritten.]* In the drawing room, Daadi with a plate of laddoos. *Daadi:* "Rehan subah aaya tha, laddoo laya tha. Keh raha tha tumne haan kar di." (रेहान सुबह आया था, लड्डू लाया था। कह रहा था तुमने हाँ कर दी।) *Samreen* (a forced lie: flat, hollow, eyes down, hands tight on her dupatta, a flicker of pain): "Haan, main uske saath zyada khush rahungi." (हाँ, मैं उसके साथ ज़्यादा ख़ुश रहूँगी।) *Daadi:* "Aur Subhan?" (और सुभान?) *Samreen* (same forced delivery): "Woh gareeb apna khayal toh rakh nahi sakta. Meri zaroorat kaise poori karega?" (वो ग़रीब अपना ख़याल तो रख नहीं सकता। मेरी ज़रूरतें कैसे पूरी करेगा?) Then Daadi coughs and both are silent. *The audience knows Samreen is protecting Daadi from the blackmail; she is not a gold digger.*
**SC10 · Lodhi Garden (breakup, day).** *Samreen:* "Main tumse shaadi nahi kar sakti... Main tumse pyaar nahi karti, Subhan." *Subhan:* "Ek baar meri aankhon mein dekh ke bolo." She sets the ring between the untouched teas: "Koi 'hum' nahi hai... Mujhe dhoondhna mat." The ring slips into the gravel; he picks it up (he keeps it: Ep5). *[user-instructed 2026-11-20: after the breakup, one or two silent shots of Subhan walking away alone, head down, shot sped-up in Flow and slowed in the edit, as the slot for a sad breakup song that the user adds.]*
**Card उसी रात (THAT NIGHT / اسی رات).**
**SC11 · Ledge (hook, that night; USER-INSTRUCTED CHANGE 2026-11-19, option C).** *11A:* Rehan alone on the same terrace as SC08, at night, phone in hand; Daadi's voice note is about to play; he pockets the phone, walks calmly to a corner service opening and steps through it down a metal step toward the maintenance ledge. *11B:* the voice note plays ("बेटा, समरीन राज़ी है, अल्लाह का शुक्र।"); he is already on the broad concrete ledge a metre below the wall, relaxed and completely safe, a small private smile. *11C:* a slow pull-back reveals the ledge below the parapet and that he is standing there safely, so the viewer understands the SC08 threat was staged. Cut to black.

## Fixed story facts for later episodes
Samreen is never said to have "come from home" in the finale; Rehan's parapet threat is manipulation (revealed here and used in Ep5/Ep8); the ring stays with Subhan; the hidden ledge exists; Shera's guards are over-armed (Ep7); the phrase "machine ki doctor" is the lab line, the stadium shout and the app message (it returns as the ghost's whisper in Ep4).

## Clip-by-clip storyboard (story order; the viewer must understand the "beat" column)
| # | Shot | Scene | Beat the viewer must understand | Language / speaker | Line (Devanagari) | Source | Notes |
|---|---|---|---|---|---|---|---|
""" + "\n".join(rows) + """

## Music and ambience cues
SC01: clock tick, heater hum, three metallic knocks, the tinny "Phiki Chai" duet (original song; cuts mid-word). SC02: lab hum and water. SC03: hummed Phiki Chai motif, canteen chatter. SC04: hall echo and applause. SC05: lane sounds, pressure cooker, evening azaan far off. SC06: monitor hum. SC07: roof wind, pigeons, distant city. SC08: night wind, flyover traffic, no music until "Haan". SC09: dairy lane chatter. SC10: garden birds. SC11: wind, then silence. Rules: room tone continuous under each scene, music ducked under dialogue, same loudness target (-16 LUFS) for all clips (CLAUDE.md rule 12a).

## Continuity (per scene)
Samreen: braid (college lab), loose hair (canteen), bun + navy tracksuit (rope hall steps), dusty-rose suit from scene SC05 onward (same suit in SC06-SC10, same dupatta); ONE mole on her right forehead, small gold hoops, no bindi. Subhan: clean-shaven in college, light stubble at 26, lanyard in the present timeline; no mark on his forehead. Rehan: lean, athletic, close-trimmed beard, side-parted hair (no grey at 30), gold watch on the left wrist; vest and lungi in the cold open. Props: bobby pin (lab, Ep8), thin silver ring on a chain, hospital file, steel rod (cold open), full gas cylinder, brown envelope (reports), two glasses of tea (Lodhi Garden), phone voice note.

## Clip status (2026-11-18)
Finished Hindi/no-speech clips are in `renders/S01E01/clips/`; English-speech clips are kept for the picture and will be dubbed in Hindi; fallbacks are gated stills with a push-in; bridging clips 5I1, 7E2, 8C1, 8L, 10G are done; 5A and 8A are still stills (queued for account B in `episodes/S01E01/FLOW_QUEUE_V007_ACCOUNT_B.md`). Per-clip verdicts: `renders/S01E01/EP1_SEQUENCE_CHECK.md` and `renders/S01E01/FINAL_FOR_REVIEW/REVIEW_LIST.md`.

## Change log (this file)
- 2026-11-18: created from the approved Hindi short cut; time cards and bridging shots (5A, 5I1, 8A, 8C1) added after the story-sequence check so the story does not jump.
- 2026-11-19: user-instructed: trilingual time cards (English/Hindi/Urdu), merit-list insert with full names (Samreen Fatima, Subhan ur Rehman), SC11 extended with card THAT NIGHT + beats 11A and 11C (option C), no dubbing.
- 2026-11-19: user-instructed: 9C line improved ("laddoo laya tha ... aur Subhan?") with a silent Samreen reaction cutaway.
- 2026-11-19: user-instructed: 7E1 line was "Waada? ... Pakka?" (after the one-word question failed Flow audio generation four times).
- 2026-11-19: user-instructed: SC07 now ends with Samreen (excited) "Sachchi... promise?" (सच्ची... प्रॉमिस?) and Subhan "Haan, promise." (हाँ, प्रॉमिस।); a ring-threading insert is added between 7C and 7E1.
- 2026-11-19: user-instructed: Subhan's answer is now "Haan, promise... pakka." (हाँ, प्रॉमिस... पक्का।) after three audio failures on the shorter line.
- 2026-11-20: user-instructed: SC10 gets a short silent montage of Subhan walking away alone after the breakup (1-2 shots, slowed down in the edit) as the slot for the user's sad breakup song.
- 2026-11-19: user-instructed: SC01 Rehan's line is "Mard hai toh saamne aa, bhosdike!" (मर्द है तो सामने आ, भोसड़ीके!), angry and street-natural; 1E is regenerated.
- 2026-11-19: user-instructed: SC09 gains a gossip line (Mrs. Siddiqui: Samreen "got a rich boy"); the mohalla reads her as a gold digger, the audience knows the truth (blackmail).
"""
(R / "docs/STORY/EP01_WAADA.md").write_text(TEXT, encoding="utf-8")
print("written")
