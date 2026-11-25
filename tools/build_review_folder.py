"""Build renders/S01E01/FINAL_FOR_REVIEW/: production-final clips in story order (copies), fallback previews (still + push-in),
REVIEW_LIST.md and a contact sheet. Originals are never moved or deleted.
Run: python -X utf8 tools/build_review_folder.py
"""
import json
import shutil
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw

R = Path(__file__).resolve().parent.parent
S = R / "renders/S01E01"
OUT = S / "FINAL_FOR_REVIEW"
V6 = {x["shot"]: x for x in json.loads((R / "episodes/S01E01/FLOW_SHOTLIST_V006.json").read_text(encoding="utf-8"))}
V5 = {x["shot"]: x for x in json.loads((R / "episodes/S01E01/FLOW_SHOTLIST_V005.json").read_text(encoding="utf-8"))}
CL = {"v001": S / "clips_v001", "en": S / "clips_en", "hi": S / "clips_hi", "vt": S / "voice_test_v001"}
FR = S / "frames_v011"

# (shot, kind, source, still, seconds, face verdict, pronunciation verdict, notes, needs dub, reroll cost)
# kind: KEEP | HI (new Hindi, passed) | EN (English speech, NEEDS_DUB) | FB (still + push-in, NEEDS_DUB or silent) | CROP
L = [
 ("1A", "KEEP", CL["v001"] / "1A_v001.mp4", None, 0, "Rehan PASS", "no speech", "Rehan wakes at 2:17 AM", "no", 10),
 ("1B", "KEEP", CL["v001"] / "1B_v001.mp4", None, 0, "Rehan PASS", "no speech", "phone/CCTV glitch push-in", "no", 10),
 ("1C", "KEEP", CL["v001"] / "1C_v002.mp4", None, 0, "Rehan PASS", "no speech", "stairs, the lit door", "no", 10),
 ("1E", "FB", None, FR / "1E_F_v102_EMPTYROOM.jpeg", 5, "no person (by design)", "line to dub: Rehan 'मर्द है तो सामने आ।'", "new empty-room composition (the Rehan/rod version was blocked by Flow's policy filter)", "YES (Rehan)", 10),
 ("1F", "KEEP", CL["v001"] / "1F_v001.mp4", None, 0, "scarred hand", "no speech", "photo, lamp clicks off", "no", 10),
 ("2D", "EN", CL["en"] / "2D_EN_v001.mp4", None, 0, "Samreen 0.55–0.61, Subhan 0.62–0.65 PASS", "English speech (muted later): Hindi line planned", "two-shot, faces small", "YES (Samreen)", 10),
 ("2E1", "EN", CL["vt"] / "2E1_EN_v001.mp4", None, 0, "Subhan PASS", "English speech: dub needed", "over-the-shoulder close-up: visible lip mismatch, cover with a cutaway or redo in Hindi", "YES (Subhan)", 10),
 ("2E2", "EN", CL["vt"] / "2E2_EN_v001.mp4", None, 0, "Samreen PASS", "English speech: dub needed", "close-up on her mouth: cover or redo in Hindi", "YES (Samreen)", 10),
 ("2F", "EN", CL["en"] / "2F_EN_v001.mp4", None, 0, "Samreen 0.55–0.60 PASS", "English speech: dub needed", "signature fail-safe line; close-up: cover or redo in Hindi", "YES (Samreen)", 10),
 ("2G", "EN", CL["en"] / "2G_EN_v001.mp4", None, 0, "faces PASS (Subhan 0.47–0.59)", "English speech: dub needed", "FLAW: a red bindi/tilak on Subhan's forehead in every frame; crop/cover in the edit or re-roll", "YES (Subhan)", 10),
 ("3A2", "HI", CL["hi"] / "3A2_HI_v001.mp4", None, 0, "Samreen PASS (0.53–0.69)", "PASS (फ heard as प)", "Flow audio kept; pitch high (297 Hz) from laughing", "no", 10),
 ("3B", "KEEP", CL["v001"] / "3B_v001.mp4", None, 0, "FACE DRIFT flagged earlier (Samreen reads glamorous, Subhan softer)", "no speech", "hums 'phiki chai' (the song is born); redo costs 10 if you want a face fix", "no", 10),
 ("3D", "FB", None, S / "frames_v002/3D_F_v002.png", 4, "no faces", "no speech", "merit list insert (Samreen first), still + push-in", "no", 10),
 ("3F", "KEEP", CL["v001"] / "3F_v001.mp4", None, 0, "phone insert", "no speech", "notification 'machine ki doctor' + screenshot flash; face drift flagged for Samreen in the earlier audit", "no", 10),
 ("4A", "FB", None, FR / "4A_F_v102_EMPTYHALL.jpeg", 5, "no person (by design)", "line to dub: announcer 'अब अगली प्रतियोगी... समरीन फ़ातिमा!'", "empty hall, same set as the climb", "YES (announcer)", 10),
 ("4C", "KEEP", CL["v001"] / "4C_v001.mp4", None, 0, "rope climb, wide", "no speech", "clean grip, no extra limbs", "no", 10),
 ("4D", "KEEP", CL["v001"] / "4D_v001.mp4", None, 0, "inversion", "no speech", "", "no", 10),
 ("4E", "KEEP", CL["v001"] / "4E_v002.mp4", None, 0, "spiral drop, applause", "no speech", "", "no", 10),
 ("4F1", "EN", CL["en"] / "4F1_EN_v001.mp4", None, 0, "Subhan 0.70–0.74 PASS; Samreen in profile (same woman)", "English speech: dub needed", "steps, golden light, bandaged rope burn", "YES (Subhan)", 10),
 ("4G", "EN", CL["en"] / "4G_EN_v001.mp4", None, 0, "Subhan 0.78–0.82, Samreen 0.69 PASS", "English speech: dub needed", "head on his shoulder; garbled letters on his T-shirt graphic", "YES (Samreen)", 10),
 ("5B1", "EN", CL["en"] / "5B1_EN_v001.mp4", None, 0, "Ammi 0.61–0.70 PASS", "English speech: dub needed", "close-up on Ammi's mouth: cover or redo in Hindi", "YES (Ammi)", 10),
 ("5C2", "HI", CL["hi"] / "5C2_HI_proof_v001.mp4", None, 0, "Samreen and Subhan match (Samreen changes when laughing)", "PASS ('ये' heard as 'यह')", "Flow audio kept", "no", 10),
 ("5C3", "EN", CL["vt"] / "5C3_EN_v001.mp4", None, 0, "Subhan 0.49–0.56 PASS", "English speech: dub needed", "laughing, hand on chest", "YES (Subhan)", 10),
 ("5F", "EN", CL["vt"] / "5F_EN_v001.mp4", None, 0, "Rehan PASS (0.39–0.44 in later frames: drifts a little)", "English speech: dub needed", "cylinder on his shoulder; the Hindi proof of this line failed verification", "YES (Rehan)", 10),
 ("5G2", "EN", CL["en"] / "5G2_EN_v001.mp4", None, 0, "Rehan 0.59–0.66 PASS", "English speech: dub needed", "prayer-hands gesture, same kitchen", "YES (Rehan)", 10),
 ("5I3", "EN", CL["en"] / "5I3_EN_v001.mp4", None, 0, "Rehan 0.69–0.75 PASS; Subhan from behind", "English speech: dub needed", "handshake held low", "YES (Rehan)", 10),
 ("5J2", "EN", CL["en"] / "5J2_EN_v001.mp4", None, 0, "Samreen 0.72–0.73 PASS", "English speech: dub needed", "close-up: cover or redo in Hindi", "YES (Samreen)", 10),
 ("6D", "EN", CL["en"] / "6D_EN_v001.mp4", None, 0, "Rehan 0.58–0.71 PASS", "English speech: dub needed (the transcript heard 'paying' as 'being')", "CCTV wall; Samreen's smile on a monitor; a tiny 'Samreen' UI label shows in 2 frames", "YES (Rehan)", 10),
 ("7C", "EN", CL["en"] / "7C_EN_v001.mp4", None, 0, "Subhan 0.41–0.52 (looking down), Samreen 0.58–0.62 PASS", "English speech: dub needed (heard 'him' for 'Ammi')", "ring in tissue held out", "YES (Subhan)", 10),
 ("7E1", "FB", None, FR / "7E1_F_v101.jpeg", 4, "Samreen (still PASS 0.79)", "line to dub: Samreen 'वादा?'", "Hindi clip failed twice at Flow (not charged)", "YES (Samreen)", 10),
 ("7E2", "FB", None, FR / "7E2_F_v101.jpeg", 4, "Subhan (still PASS 0.79)", "line to dub: Subhan 'वादा।'", "Hindi clip failed (browser closed), not retried", "YES (Subhan)", 10),
 ("8E", "HI", CL["hi"] / "8E_HI_v001.mp4", None, 0, "Rehan 0.48–0.60, Samreen 0.50–0.57 PASS", "PASS (name heard 'सम्रीन')", "pitch 110 Hz fits Rehan", "no", 10),
 ("8F3", "CROP", CL["hi"] / "8F3_HI_v002.mp4", None, 0, "Samreen PASS (0.61–0.74); REHAN FACE DRIFTS", "PASS (exact)", "preview crops on Samreen to hide Rehan's drifted face; cut to his back in the edit", "no", 10),
 ("8H", "HI", CL["hi"] / "8H_HI_v002.mp4", None, 0, "Samreen visible now (profile/three-quarter, 0.18-0.48 by SFace: eyeball: plausible same woman, loosely matched in profile); Rehan on the parapet (small, soft)", "PASS (exact: 'मांगने की जरूरत नहीं पड़ी, क्योंकि मैं था, हाँ बोलो, या नीचे देखो'; Rehan pitch 123 Hz)", "re-roll from the new still; first take (Samreen's face hidden) rejected; Samreen in the dusty-rose suit now", "no", 10),
 ("8K1", "FB", None, FR / "8K1_F_v101.jpeg", 5, "still PASS (0.52); the clip made Samreen read older", "line to dub: Samreen 'ठीक है! ठीक है... हाँ।'", "clip words fine but face fails; fallback still, or one re-roll (10)", "YES (Samreen)", 10),
 ("8L", "FB", None, FR / "8L_F_v101.jpeg", 5, "Rehan 0.57 (still)", "line to dub: Rehan 'आंटी को कल बताएँगे। साथ में।'", "envelope handed back, calm", "YES (Rehan)", 10),
 ("9A", "HI", CL["hi"] / "9A_HI_v001.mp4", None, 0, "Samreen PASS; Siddiqui plausible", "PASS ('रिश्ता' heard 'रिष्टा')", "Siddiqui's dupatta is beige here vs maroon in her reference", "no", 10),
 ("9C", "FB", None, FR / "9C_F_v101.jpeg", 5, "Ammi 0.53, Samreen 0.73 (still)", "line to dub: Ammi 'रेहान सुबह आया था...'", "Samreen's suit is peach here vs dusty-rose in 9A (continuity flag)", "YES (Ammi)", 10),
 ("10D3", "HI", CL["hi"] / "10D3_HI_v001.mp4", None, 0, "Samreen PASS (0.61–0.69)", "PASS (an extra 'हाँ' in the pause, likely a sob)", "reads a little older under the strong grimace", "no", 10),
 ("10E", "HI", CL["hi"] / "10E_HI_v001.mp4", None, 0, "Subhan (profile) and Samreen PASS", "PASS (exact)", "Subhan pitch 99 Hz, deeper than his band", "no", 10),
 ("10G", "FB", None, FR / "10G_F_v101.jpeg", 6, "Samreen 0.57, Subhan 0.55 (still)", "line to dub: Samreen 'कोई \"हम\" नहीं है। ... मुझे ढूँढना मत।'", "ring set between the teas", "YES (Samreen)", 10),
 ("10I", "FB", None, FR / "10I_F_v101.jpeg", 4, "Subhan small, wide (by design)", "no speech", "ring in the gravel, he sits alone", "no", 10),
 ("11B", "HI", CL["hi"] / "11B_HI_v001.mp4", None, 0, "Rehan wide, face small by design", "PASS (exact; Ammi voice note)", "the hook; his small private smile is not readable at this distance", "no", 10),
]


def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    rows, thumbs = [], []
    for n, (shot, kind, src, still, secs, face, pron, notes, dub, cost) in enumerate(L, 1):
        tag = {"KEEP": "KEEP", "HI": "HINDI_PASS", "EN": "NEEDS_DUB", "FB": "FALLBACK_PREVIEW", "CROP": "HINDI_CROP"}[kind]
        name = f"{n:02d}_{shot}_{tag}.mp4"
        dst = OUT / name
        if kind in ("KEEP", "HI", "EN"):
            shutil.copy2(src, dst)
        elif kind == "CROP":  # crop on Samreen (left ~55%) and zoom to 16:9
            run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vf", "crop=iw*0.55:ih*0.55:0:ih*0.12,scale=1280:720", "-c:a", "copy", str(dst)])
        else:
            d = secs or 5
            run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "25", "-t", str(d), "-i", str(still), "-f", "lavfi", "-t", str(d), "-i", "anullsrc=r=48000:cl=stereo",
                 "-vf", f"scale=1920:-2,zoompan=z='1+0.0007*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={d * 25}:s=1280x720:fps=25,format=yuv420p",
                 "-c:v", "libx264", "-c:a", "aac", "-shortest", str(dst)])
        # thumbnail
        t = OUT / "_thumb.png"
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "1.0", "-i", str(dst), "-frames:v", "1", "-vf", "scale=320:180", str(t)])
        im = Image.open(t).convert("RGB")
        ImageDraw.Draw(im).rectangle([0, 0, 319, 16], fill=(0, 0, 0))
        ImageDraw.Draw(im).text((4, 2), f"{n:02d} {shot} {tag}", fill=(255, 255, 0))
        thumbs.append(im)
        v6 = V6.get(shot, {})
        lang = "no speech" if "no speech" in pron else ("Hindi (Flow audio)" if kind in ("HI", "CROP") else "English (to be dubbed in Hindi)" if kind == "EN" else "Hindi line to be dubbed")
        spk = v6.get("speaker_v006") or ""
        line = f"{v6.get('dialogue_hinglish', '')} / {v6.get('dialogue_devanagari', '')}" if v6.get("dialogue_hinglish") else ""
        rows.append(f"| {n:02d} | `{name}` | {shot} | {lang} | {spk} | {line} | {face} | {pron} | {notes} | {dub} | {cost} |")
    (OUT / "_thumb.png").unlink(missing_ok=True)
    cols = 8
    rws = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (320 * cols, 180 * rws), (20, 20, 20))
    for i, t in enumerate(thumbs):
        sheet.paste(t, ((i % cols) * 320, (i // cols) * 180))
    sheet.save(OUT / "CONTACT_SHEET.png")
    hdr = ["# Ep1 FINAL FOR REVIEW (story order)", "",
           f"{len(L)} items. Files are copies; originals stay in clips_v001/, clips_en/, clips_hi/, voice_test_v001/ and frames_v011/. "
           "Tags: KEEP (no speech), HINDI_PASS (new Hindi clip, Flow audio kept), HINDI_CROP (Hindi clip cropped to hide a drifted face), "
           "NEEDS_DUB (English speech kept for the picture; muted and dubbed later; close-ups flagged), FALLBACK_PREVIEW (gated still with a slow push-in, silent preview; line to be dubbed or replaced by a clip). "
           "Re-roll cost = one Veo 3.1 Lite clip, 10 credits. Contact sheet: `CONTACT_SHEET.png`.", "",
           "| # | File | Shot | Language | Speaker | Line (Hinglish / Devanagari) | Face verdict | Pronunciation | Flaws / notes | Needs dubbing | Re-roll cost (credits) |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    (OUT / "REVIEW_LIST.md").write_text("\n".join(hdr + rows), encoding="utf-8")
    print(len(L), "items ->", OUT)


if __name__ == "__main__":
    main()
