"""Build the Ep1 story sequence (screenplay_v5_hindi_short beat order) into renders/S01E01/FINAL_FOR_REVIEW/ (copies) and
renders/S01E01/EP1_SEQUENCE_CHECK.md (beat -> clip -> status), plus CONTACT_SHEET.png and REVIEW_LIST.md.
Cards (time/location bridges) are rendered as 2.5 s text cards; shots still to be generated show their gated still (push-in) as PENDING.
Run: python -X utf8 tools/build_ep1_sequence.py
"""
import shutil
import subprocess
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))

from PIL import Image, ImageDraw, ImageFont

R = Path(__file__).resolve().parent.parent
S = R / "renders/S01E01"
C = S / "clips"
OUT = S / "FINAL_FOR_REVIEW"
F2, F11 = S / "frames_v002", S / "frames_v011"
FONT = "C:/Windows/Fonts/Nirmala.ttc"

# n, scene, beat, shot, kind, src (clip name in clips/ or still path), secs, tag, speaker/language, line planned, flags
# kind: clip | still | card | new   (new = to be generated; file name expected in clips/ once it exists, else shows its still)
SEQ = [
 ("SC01", "PRESENT (v13): Rehan and Samreen asleep, cuddled under the duvet", "1X2", "clip", "1X2_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v13 user: tender married-couple opening, modest"),
 ("SC01", "Rehan asleep, 2:17 AM, three knocks", "1A", "clip", "1A_NOSPEECH_v001.mp4", 0, "NO_SPEECH", "no speech", "", ""),
 ("SC01", "He comes down the stairs past the lit door (Samreen's room)", "1C", "clip", "1C_NOSPEECH_v002.mp4", 0, "NO_SPEECH", "no speech", "", ""),
 ("SC01", "The song cuts off; Rehan, angry: 'come out and face me'", "1E", "clip", "1E_HI_r2_v001.mp4", 0, "NEW_HINDI", "Hindi, Rehan", "मर्द है तो सामने आ, भोसड़ीके!", "user line change 2026-11-19: angry, street-natural; the first Hindi take (1E_HI_r1_v002) sounded stiff and is replaced"),
 ("SC01", "Scarred hand, photo, lamp clicks off", "1F", "clip", "1F_NOSPEECH_v001.mp4", 0, "NO_SPEECH", "no speech", "", ""),
 ("CARD", "", "CARD_7YRS", "card", "७ साल पहले", 3.8, "CARD", "edit card", "", "time bridge (cold open to college)"),
 ("SC02", "Lab: Samreen fixes Subhan's rig, 'loop is backwards'", "2D", "clip", "2D_HI_r1_v002.mp4", 0, "HINDI_FLAG", "Hindi, Samreen", "फ़ीडबैक लूप उल्टा लगा है...", "faces hold (earlier audit); Whisper-hi heard 'वल्फ', 'बहार गया' (valve, भर गया slightly off)"),
 ("SC02", "Subhan: the valve has an attitude problem", "2E1", "clip", "2E1_HI_r1_v002.mp4", 0, "HINDI_OK", "Hindi, Subhan", "वाल्व का ऐटिट्यूड प्रॉब्लम है।", "Whisper-hi exact"),
 ("SC02", "Samreen: the valve's engineer has the problem", "2E2", "clip", "2E2_HI_r1_v002_LINE_REPEATS.mp4", 0, "HINDI_FLAG", "Hindi, Samreen", "नहीं। वाल्व के इंजीनियर का प्रॉब्लम है।", "line is spoken twice and 'valve' is heard as 'wolf': TRIM after the first line in the edit, or dub"),
 ("SC02", "Samreen: where is your fail-safe? (signature line)", "2F", "clip", "2F_HI_r1_v001.mp4", 0, "HINDI_OK", "Hindi, Samreen", "और फ़ेल-सेफ़ कहाँ है?...", "English technical words kept in English; rest exact"),
 ("SC02", "Subhan: you're the machine doctor; the bobby-pin move", "2G", "clip", "2G_HI_r1_v001.mp4", 0, "HINDI_OK", "Hindi, Subhan", "तुम तो मशीन की डॉक्टर हो।", "Whisper-hi exact, no bindi in this take"),
 ("CARD", "", "CARD_4YRS", "card", "कॉलेज के दिन", 3.8, "CARD", "edit card", "", "v5 rewrite: college years (story SC03)"),
 ("SC03", "Canteen: 'it's bland, you forgot the sugar'", "3A2", "clip", "3A2_HI_r2_v001.mp4", 0, "HINDI_OK", "Hindi, Samreen", "फीकी है, तुम चीनी डालना भूल गए।", "फ heard as प; faces PASS"),
 ("SC03", "He taps 'phiki chai'; the song is born", "3B", "clip", "3B_NOSPEECH_v001.mp4", 0, "NO_SPEECH", "no speech", "", "FACE DRIFT flagged earlier (Samreen glamorous, Subhan softer): decide keep/redo"),
 ("SC03", "Merit list: Subhan clutches his chest in mock dismay, Samreen smiles (board: Samreen Fatima / Subhan ur Rehman)", "3D", "new", "3D_NOSPEECH_r3_v001.mp4", 4, "NEW_NO_SPEECH", "no speech", "", "re-roll pending: take 1 failed (faces, namaste, bindi-like dot)"),
 ("SC03", "Her phone: 'machine doctor' from his app", "3F", "clip", "3F_NOSPEECH_v001.mp4", 0, "NO_SPEECH", "no speech", "", "face drift flagged earlier"),
 ("SC04", "Rope competition: the announcer introduces the next competitor (visible at the judges table)", "4A", "clip", "4A_HI_r2_v001.mp4", 0, "NEW_HINDI", "Hindi, announcer", "अब अगली प्रतियोगी... समरीन!", "account B: announcer visible; first name only in the generated line"),
 ("SC04", "Subhan in the stands: 'go, machine doctor!'", "4B", "clip", "4B_HI_r1_v001.mp4", 0, "HINDI_FLAG", "Hindi, Subhan", "चलो, मशीन की डॉक्टर!", "Whisper-hi exact; wide shot, shout reads high-pitched"),
 ("SC04", "The climb", "4C", "clip", "4C_NOSPEECH_v001.mp4", 0, "NO_SPEECH", "no speech", "", ""),
 ("SC04", "Insert: Subhan watches the climb, anxious", "PK2", "clip", "PK2_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "pickup shot"),
 ("SC04", "The inversion", "4D", "clip", "4D_NOSPEECH_v001.mp4", 0, "NO_SPEECH", "no speech", "", ""),
 ("SC04", "Steps: 'aren't you scared up there?'", "4F1", "clip", "4F1_HI_r2_v001.mp4", 0, "NEW_HINDI", "Hindi, Subhan", "ऊपर डर नहीं लगता?", "faces PASS (the Hindi take 4F1_HI_r1 drifted Subhan's face, so this English take is used)"),
 ("SC04", "'Not of the rope. Of people on the ground.'", "4G", "clip", "4G_HI_r2_v001.mp4", 0, "NEW_HINDI", "Hindi, Samreen", "रस्सी पे डर नहीं लगता। ... ज़मीन पे लोगों से लगता है।", "faces PASS; the Hindi take drifted"),
 ("CARD", "", "CARD_4AGO", "card", "4 साल पहले", 3.8, "CARD", "edit card", "", "time bridge (college to present)"),
 ("SC05", "Noor Gali: Subhan and Samreen ride a scooty into the lane; Rehan watches from his balcony", "5A3", "clip", "5A3_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v13 (user): replaces the random rider"),
 ("SC05", "Insert: Rehan watches the lane from his balcony", "PK3", "clip", "PK3_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "pickup shot"),
 ("SC05", "Daadi opens the door: 'come in, have chai'", "5B1", "clip", "5B1_HI_r1_v001.mp4", 0, "HINDI_OK", "Hindi, Daadi", "सुभान, बेटा! आज फिर छोड़ने आया?...", "Whisper-hi exact; Hindi take used (no dub)"),
 ("SC05", "Samreen: 'he forgets the sugar in the chai'", "5C2", "clip", "5C2_HI_r3_v001.mp4", 0, "HINDI_OK", "Hindi, Samreen", "दादी, ये चाय में चीनी डालना भूल जाता है।", "Whisper-hi exact"),
 ("SC05", "Subhan: 'once! four years ago'", "5C3", "clip", "5C3_HI_r2_v001.mp4", 0, "NEW_HINDI", "Hindi, Subhan", "एक बार! एक बार भूला था। चार साल पहले।", "faces PASS"),
 ("SC05", "Rehan arrives with a full cylinder", "5F", "clip", "5F_HI_r2_v001.mp4", 0, "NEW_HINDI", "Hindi, Rehan", "पता था। सुबह से आपका डब्बा ख़ाली बज रहा था, दादी।", "faces PASS (later frames drift a little)"),
 ("SC05", "Rehan: 'I've cleared the last hospital bill'", "5G2", "clip", "5G2_HI_r2_v001.mp4", 0, "NEW_HINDI", "Hindi, Rehan", "दादी, और एक बात। हॉस्पिटल का पिछला बिल मैंने क्लियर कर दिया है।", "faces PASS"),
 ("SC05", "Rehan sizes up Subhan: 'You're Subhan? The software guy?'", "5I1", "new", "5I1_HI_r2_v001.mp4", 5, "NEW_HINDI", "Hindi, Rehan", "आप... सुभान? सॉफ़्टवेयर वाले?", "NEW bridge: sets up the handshake line"),
 ("SC05", "The handshake held too long: 'I live right here'", "5I3", "clip", "5I3_HI_r2_v001.mp4", 0, "NEW_HINDI", "Hindi, Rehan", "मैं यहीं रहता हूँ। हमेशा से।", "faces PASS"),
 ("SC07", "Roof at dusk: the ring in tissue, 'two years, then I'll talk to Daadi'", "7C", "clip", "7C_HI_r2_v001.mp4", 0, "NEW_HINDI", "Hindi, Subhan", "दो साल। फिर मैं दादी से बात करूँगा। प्रॉपर। अभी के लिए... ये।", "faces PASS"),
 ("SC07", "Insert: the ring in tissue on Subhan's palm, Samreen looking at it (frame from 7C, 2 s push-in)", "7C0", "clip", "7C0_MOTION.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "free lead-in insert (user fix 2026-11-19): she sees the ring before she asks"),
 ("SC07", "Samreen, excited: 'Sachchi... promise?'", "7E1", "new", "7E1_HI_r3_v001.mp4", 4, "NEW_HINDI", "Hindi, Samreen", "सच्ची... प्रॉमिस?","account B: two-word line (user-chosen 2026-11-19) after the one-word question failed audio generation four times"),
 ("SC07", "Subhan: 'Haan, promise... pakka.'", "7E2", "new", "7E2_HI_r4_v001.mp4", 4, "NEW_HINDI", "Hindi, Subhan", "हाँ, प्रॉमिस... पक्का।", "user-chosen line (2026-11-19), 4th attempt after three audio failures"),
 ("CARD", "", "CARD_WEEKS", "card", "कुछ हफ़्ते बाद", 3.8, "CARD", "edit card", "", "time bridge (ring to parapet)"),
 ("SC08", "Samreen's phone lights up at night; she looks at sleeping Daadi and goes out", "8A", "new", "8A_NOSPEECH_r2_v001.mp4", 5, "NEW_NO_SPEECH", "no speech (message text added as an edit overlay)", "", "NEW bridge: why she goes to the terrace"),
 ("SC08", "Samreen climbs the stairs to the terrace (clean flight, first 3 s)", "PK4R", "clip", "PK4R_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v9 stairs redo"),
 ("SC08", "CAUSE: Rehan hands Samreen the hospital folder (Daadi needs a transplant)", "8C1R", "clip", "8C1R_NOSPEECH_r1_v001.mp4", 0, "NEW_HINDI", "Hindi, Rehan", "दादी के लिए डॉक्टर कहता है ट्रांसप्लांट करना पड़ेगा। साल भर में। बहुत पैसा लगेगा।", "v7 restage; Whisper-hi exact"),
 ("SC08", "Samreen reads the papers, shaken", "8C2", "clip", "8C2_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v7 restage"),
 ("SC08", "Rehan: 'I want to marry you, Samreen'", "8E", "clip", "8E_HI_r2_v001.mp4", 0, "HINDI_OK", "Hindi, Rehan", "मैं तुमसे शादी करना चाहता हूँ, समरीन।", "faces PASS"),
 ("SC08", "Samreen: 'Rehan bhai... I love Subhan' (uncropped, as the user asked)", "8F3", "clip", "8F3_HI_r2_v002.mp4", 0, "HINDI_FLAG", "Hindi, Samreen", "रेहान भाई... मैं सुभान से प्यार करती हूँ। हम शादी करने वाले हैं।", "Rehan's face drifts in this take (user accepted it)"),
 ("SC08", "ESCALATION: Rehan steps onto the parapet; Samreen freezes at the stair door", "8H1", "clip", "8H1_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v7 restage"),
 ("SC08", "THE THREAT: Rehan on the parapet", "8H2", "clip", "8H2_NOSPEECH_r1_v001.mp4", 0, "NEW_HINDI", "Hindi, Rehan", "मैं था, इसलिए माँगना नहीं पड़ा। अब हाँ बोलो... वरना मैं यहीं से कूद जाऊँगा।", "v7 restage; Whisper-hi near-exact (heard कूच for कूद)"),
 ("SC08", "HER FEAR: Samreen looks up in horror", "8H3", "clip", "8H3_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v7 restage"),
 ("SC08", "HER PLEA: she grabs his wrist and begs him to come down", "8J2", "clip", "8J2_NOSPEECH_r1_v001.mp4", 0, "NEW_HINDI", "Hindi, Samreen", "उतर आइए, रेहान भाई... प्लीज़ उतर आइए!", "v7 restage; Whisper-hi exact"),
 ("SC08", "SURRENDER: she says yes through tears (matched terrace)", "8K1R2", "clip", "8K1R2_NOSPEECH_r1_v001.mp4", 0, "NEW_HINDI", "Hindi, Samreen", "ठीक है! ठीक है... हाँ।", "v7 restage; Whisper-hi exact"),
 ("SC08", "Rehan, calm, smoothing the envelope: 'we'll tell Daadi tomorrow'", "8L", "new", "8L_HI_r3_v001.mp4", 5, "NEW_HINDI", "Hindi, Rehan", "दादी को कल बताएँगे। साथ में।", "NEW (replaces a still)"),
 ("CARD", "", "CARD_MORNING", "card", "अगली सुबह", 3.8, "CARD", "edit card", "", "time bridge (night to morning)"),
 ("SC09", "Insert: Samreen walks down the dairy lane with the milk can", "PK5", "clip", "PK5_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "pickup shot"),
 ("SC09", "Dairy: Mrs. Siddiqui congratulates Samreen", "9A", "clip", "9A_HI_r3_v001.mp4", 0, "HINDI_FLAG", "Hindi, Siddiqui", "मुबारक हो, समरीन! रेहान ने बताया। रिश्ता पक्का! वाह... किस्मत हो तो ऐसी, पैसे वाला लड़का मिल गया।", "Siddiqui's dupatta beige vs maroon in her reference"),
 ("SC09", "Daadi (alone): 'Rehan came this morning, brought laddoos, said you agreed'", "9C1", "new", "9C1_HI_r2_v001.mp4", 5, "NEW_HINDI", "Hindi, Daadi", "रेहान सुबह आया था, लड्डू लाया था। कह रहा था तुमने हाँ कर दी।", "user story change 2026-11-19: Ammi is now Daadi; single-speaker clip"),
 ("SC09", "Samreen (alone, forced lie): 'Yes, I will be happier with him'", "9C2", "new", "9C2_HI_r2_v002.mp4", 5, "NEW_HINDI", "Hindi, Samreen", "हाँ, मैं उसके साथ ज़्यादा ख़ुश रहूँगी।", "flat, hollow, eyes down, hands tight on her dupatta; she is protecting Daadi"),
 ("SC09", "Daadi (alone): 'And Subhan?'", "9C3", "new", "9C3_HI_r2_v001.mp4", 4, "NEW_HINDI", "Hindi, Daadi", "और सुभान?", "single-speaker clip"),
 ("SC09", "Samreen (alone, forced lie): 'That poor man cannot take care of himself; how will he fulfil my needs?'", "9C4", "new", "9C4_HI_r2_v001.mp4", 6, "NEW_HINDI", "Hindi, Samreen", "वो ग़रीब अपना ख़याल तो रख नहीं सकता। मेरी ज़रूरतें कैसे पूरी करेगा?", "same forced delivery; a flicker of pain on the last word"),
 ("SC09", "Samreen, silent: last frame of 9C4 held (slow push-in)", "9C5a", "clip", "9C5a_MOTION.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "edit (user-approved method change 2026-11-19): both are silent"),
 ("SC10", "Lodhi Garden wide: Subhan waits on the bench", "PK6", "clip", "PK6R_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "pickup shot"),
 ("SC10", "Samreen arrives at the bench", "PK7", "clip", "PK7_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "pickup shot"),
 ("SC10", "Samreen: 'Subhan, I am marrying Rehan, forget me'", "10S1", "clip", "10S1_NOSPEECH_r1_v001.mp4", 0, "NEW_HINDI", "Hindi, Samreen", "सुभान, मैं रेहान से शादी कर रही हूँ। तुम मुझे भूल जाओ।", "v10 regenerated; Whisper-hi exact"),
 ("SC10", "Subhan, restrained: 'You will marry that fool?'", "10U1R", "clip", "10U1R_NOSPEECH_r1_v001.mp4", 0, "NEW_HINDI", "Hindi, Subhan", "उस लोडू से शादी करोगी तुम?", "v11 final take (fast)"),
 ("SC10", "Samreen, firm and protective: 'Do not abuse my Rehan'", "10U2R", "clip", "10U2R_NOSPEECH_r1_v001.mp4", 0, "NEW_HINDI", "Hindi, Samreen", "गाली मत दो मेरे रेहान को।", "v11"),
 ("SC10", "Subhan, rapid-fire rude taunt (stone bench; compressed 1.17x, pause cut)", "10U3Z", "clip", "10U3Z_NOSPEECH_r1_v001.mp4", 0, "NEW_HINDI", "Hindi, Subhan", "चार चवन्नी घोड़े पे, रेहान मेरे लोड़े पे।", "v11 final take"),
 ("SC10", "Slap A2: her open palm sweeps across the frame (cut on the swing; palm-crack foley)", "10SA2", "clip", "10SA2_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v11 slap"),
 ("SC10", "Slap B3: Subhan's head already turned, stunned, turns back slowly", "10SB3", "clip", "10SB3_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v11 slap"),
 ("SC10", "Samreen crying: 'Forget me if you can, Subhan'; she leaves", "10S4R", "clip", "10S4R_NOSPEECH_r1_v001.mp4", 0, "NEW_HINDI", "Hindi, Samreen", "हो सके तो मुझे भूल जाना सुभान।", "v11"),
 ("SC10", "Breakup montage v7: Subhan walks past the bench where they sat, the two untouched teas (slowed 1.5x; song)", "SAD11", "clip", "SAD11_SLOW1p5x.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v7 extra clip for the song"),
 ("SC10", "Breakup montage v5b: Subhan walks away alone slowly and sadly, Lodhi Garden path (slowed 2x in the edit; song slot)", "SAD6", "clip", "SAD6_SLOW2x.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "user-instructed 2026-11-24: walking sadly, not running; silent; room tone only"),
 ("SC10", "Breakup montage v6: Subhan passes a shuttered tea stall and glances at it (slowed 2x; song)", "SAD10", "clip", "SAD10_SLOW2x.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v6 extra clip for the song"),
 ("SC10", "Breakup montage v5b: Subhan walks away alone slowly and sadly, quiet dusk lane, natural walk (slowed 1.5x in the edit; song slot)", "SAD7R", "clip", "SAD7R_SLOW1p5x.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "user-instructed 2026-11-24: walking sadly, not running; silent; room tone only"),
 ("SC10", "Breakup montage v5b: Subhan walks away alone slowly and sadly, footbridge at dusk (slowed 2x in the edit; song slot)", "SAD8", "clip", "SAD8_SLOW2x.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "user-instructed 2026-11-24: walking sadly, not running; silent; room tone only"),
 ("SC10", "Breakup montage v6: Subhan walks away from behind down an empty dusk road (slowed 2x; song)", "SAD9", "clip", "SAD9_SLOW2x.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v6 extra clip for the song"),
 ("SC12", "Ep1 ending = the beat that opens Ep2 without Subhan: Samreen carries two cups of tea to Rehan's door (fade to black)", "12B", "clip", "12B_NOSPEECH_r1_v001.mp4", 0, "NEW_NO_SPEECH", "no speech", "", "v13 (user): no Subhan, no spoiler; Ep2 SC02"),
]


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def card_png(text, path):
    import cards
    if text == "MERIT":
        cards.merit_png(str(Path(path).resolve()))
        return
    if text in cards.CARDS:
        cards.card_png(text, str(Path(path).resolve()))
        return
    im = Image.new("RGB", (1280, 720), (0, 0, 0))
    f = ImageFont.truetype(FONT, 96)
    d = ImageDraw.Draw(im)
    w = d.textlength(text, font=f)
    d.text(((1280 - w) / 2, 300), text, font=f, fill=(235, 235, 235))
    im.save(path)


def main():
    if OUT.exists():
        for f in OUT.iterdir():
            f.unlink()
    OUT.mkdir(exist_ok=True)
    thumbs, rows, check = [], [], []
    for n, (scene, beat, shot, kind, src, secs, tag, lang, line, flags) in enumerate(SEQ, 1):
        name = f"{n:02d}_{shot}_{tag}.mp4"
        dst = OUT / name
        status = ""
        if kind == "clip":
            shutil.copy2(C / src, dst)
            status = "clip: clips/" + src
        elif kind == "card":
            png = OUT / "_card.png"
            card_png(src, png)
            run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "25", "-t", str(secs), "-i", str(png), "-f", "lavfi", "-t", str(secs), "-i", "anullsrc=r=48000:cl=stereo",
                 "-vf", f"scale=2560:-2:flags=lanczos,zoompan=z='1+0.00035*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(secs*25)}:s=1280x720:fps=25,fade=t=in:st=0:d=0.5,fade=t=out:st={secs-0.5}:d=0.5,format=yuv420p",
                 "-c:v", "libx264", "-crf", "13", "-preset", "slow", "-c:a", "aac", "-shortest", str(dst)])
            png.unlink()
            status = f"text card '{src}'"
        else:  # still, or new (clip if it exists, else its gated still as PENDING)
            clip = C / src if kind == "new" else None
            if clip is not None and clip.exists():
                shutil.copy2(clip, dst)
                status = "clip: clips/" + src
                name2 = name
            else:
                still = Path(src) if kind == "still" else None
                if kind == "new":
                    cand = list(F11.glob(f"{shot}_F_v1*")) + list(F2.glob(f"{shot}_F_v*")) + list((S / "frames_v015").glob(f"{shot}*")) if (S / "frames_v015").exists() else list(F11.glob(f"{shot}_F_v1*")) + list(F2.glob(f"{shot}_F_v*"))
                    cand = [c for c in cand if "REJECTED" not in c.name]
                    still = sorted(cand)[-1] if cand else None
                d = secs or 5
                if still is None:
                    png = OUT / "_card.png"
                    card_png(f"{shot}  (to be generated)", png)
                    still = png
                run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "25", "-t", str(d), "-i", str(still), "-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo",
                     "-vf", f"scale=1920:-2,zoompan=z='1+0.0007*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={d * 25}:s=1280x720:fps=25,format=yuv420p",
                     "-c:v", "libx264", "-c:a", "aac", "-shortest", str(dst)])
                (OUT / "_card.png").unlink(missing_ok=True)
                status = ("PENDING (shows the gated still with a push-in until the clip is generated)" if kind == "new" else "still + push-in (silent preview)")
                if kind == "new":
                    dst = dst.rename(OUT / f"{n:02d}_{shot}_PENDING_{tag}.mp4")
                    name = dst.name
        t = OUT / "_t.png"
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.0", "-i", str(dst), "-frames:v", "1", "-vf", "scale=320:180", str(t)])
        im = Image.open(t).convert("RGB")
        ImageDraw.Draw(im).rectangle([0, 0, 319, 16], fill=(0, 0, 0))
        ImageDraw.Draw(im).text((4, 2), f"{n:02d} {shot} {tag}", fill=(255, 255, 0))
        thumbs.append(im)
        t.unlink()
        rows.append(f"| {n:02d} | `{name}` | {scene} | {beat} | {lang} | {line} | {flags} |")
        check.append(f"| {n:02d} | {scene} | {beat} | `{shot}` | {status} | {tag} |")
    cols = 8
    rws = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (320 * cols, 180 * rws), (20, 20, 20))
    for i, t in enumerate(thumbs):
        sheet.paste(t, ((i % cols) * 320, (i // cols) * 180))
    sheet.save(OUT / "CONTACT_SHEET.png")
    hdr = ["# Ep1 FINAL FOR REVIEW: story order (screenplay_v5_hindi_short)", "",
           "One file per beat, numbered in story order; CARD files are time/location bridges. Tags: NO_SPEECH, HINDI_OK (Flow's Hindi passes the Hindi transcript check), HINDI_FLAG (usable, see notes), "
           "NEEDS_DUB (English speech: muted and dubbed later), STILL_* (gated still with a push-in), NEW_* / PENDING (shot being generated now to fix a story gap). "
           "Re-roll = 10 credits per clip. Beat-to-clip map: `renders/S01E01/EP1_SEQUENCE_CHECK.md`.", "",
           "| # | File | Scene | Beat | Language / speaker | Line (planned Hindi) | Flags / notes |", "|---|---|---|---|---|---|---|"]
    (OUT / "REVIEW_LIST.md").write_text("\n".join(hdr + rows), encoding="utf-8")
    (S / "EP1_SEQUENCE_CHECK.md").write_text("\n".join(["# EP1 SEQUENCE CHECK (beat -> clip -> status)", "",
        "Generated from `tools/build_ep1_sequence.py`; order follows `episodes/S01E01/screenplay_v5_hindi_short.md`.", "",
        "| # | Scene | Beat | Shot | Source / status | Tag |", "|---|---|---|---|---|---|"] + check), encoding="utf-8")
    print(len(SEQ), "items")


if __name__ == "__main__":
    main()
