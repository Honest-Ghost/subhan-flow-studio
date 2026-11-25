# S01E01 Flow face test v001 — 2026-11-18

**Status: REVIEW. Nothing approved.** All clips are 720p, 8 s, 16:9. The Veo watermark is left untouched.

| File | Shot | Model | Credits | Flow asset |
|---|---|---|---|---|
| 2D_v001.mp4 | 2D | Veo 3.1 - Fast | 20 | S01E01_facetest_v001-scene-01 |
| 2E_v001.mp4 | 2E | Veo 3.1 - Fast | 20 | S01E01_facetest_v001-scene-04 |
| 3A_v001.mp4 | 3A | Veo 3.1 - Fast | 20 | S01E01_facetest_v001-scene-05 |

- Credits: 788 → 728 (PRO plan). Flow project id 8a108534-5f05-46b0-9cc2-bae5e92ee1fe.
- Flow characters: SUBHAN (5c4b416e…) and SAMREEN (7e0b0881…), built from characters/clean/*_PRESENT_REF_V001.png. Both were attached to every shot.
- Prompts: taken word for word from episodes/S01E01/FLOW_SHOTLIST_V001.json. The flow-mcp tool appends its own "CHARACTER LOCK" text to each prompt.
- **2D is contaminated.** For 2D the tool appended a stale Samreen description (28-year-old woman, navy dress, chestnut hair, no mole) that was cached in `C:\Users\Irfan\.flow-mcp\characters.json` from an earlier project. I replaced that entry with face-only bible text before 2E and 3A were made. The backup is `characters.backup_20261118.json` in the same folder.
- No moderation blocks. No failed generations.

## Face read
**Subhan**
- Curls: kept in all three clips.
- Ears: visibly prominent in 2D and 3A; less so in 2E.
- Facial hair: he keeps the reference's moustache (and stubble in 3A) in all three, even though the prompt asks for clean-shaven. The reference is the present-day face, so it wins over the text.
- Face: 2D is closest to the reference. In 2E his face is rounder and younger and reads as a different actor.

**Samreen**
- 2D: the reference outfit leaked in (maroon kurta and dupatta). The braid was ignored. The face reads older and more glamorous. A mole is visible near the centre of her forehead.
- 2E: the costume is correct (braid, bobby pin, lab coat) and she wears hoops. Her face drifts from 2D.
- 3A: best match to the reference (face shape, long wavy hair, small hoops). But the mole is rendered as a centred bindi-like dot, not high on her right side.

**Verdict:** hair and silhouette lock well. Fine identity (Subhan's face, Samreen's mole placement) is not reliable from character references alone.

## Suggested next steps (not done)
1. Make an age-matched college reference for each character, then rebuild the Flow characters from it: clean-shaven Subhan; Samreen with a braid and the mole visible at the right of her forehead. Stills are free.
2. Make each shot's first frame as a free Nano Banana still, approve it, then animate it.

## Follow-up: college-age reference stills
- The coordinator asked for 4 free reference stills per character, saved to `characters/college/`. Specs: Subhan at 23, clean-shaven; Samreen at 24, braid with bobby pin, mole high on her right side, hoops, no bindi.
- **Not made yet.** The `flow_agent_images` call was denied by Claude Code's permission check. No credits were spent. Waiting for the user to confirm.

---
# Round 2 (2026-11-18): college refs, V002 shot list, frames first, then animate

## Problems the user found in v001, checked here
- 2D: the user heard the line coming from the wrong person. My pitch check reads v001 2D as a female voice (about 250 Hz), so the problem was most likely mouth sync on the wrong face. v002 fixes it by naming one speaker by look and screen side and keeping everyone else's lips closed.
- Faces drifted: v002 animates approved stills with `first_frame`, so the face comes from the frame.
- Subtitles: v001 **3A** had garbled burned-in subtitles in its last seconds. v002 uses a stronger no-text negative, and none of the v002 clips has any.

## College references (0 credits, Agent mode)
- `characters/college/CHAR_SUBHAN_COLLEGE_REF_V001_1..4.png` → **pick _3**: loose swept-up curls like the photo, long narrow face, heavy brows, ears, clean-shaven. Options _1, _2 and _4 have tight ringlets.
- `characters/college/CHAR_SAMREEN_COLLEGE_REF_V001_1..4.png` → **pick _3**: the only one with a single mole on her right in both views. _1 and _4 have two moles; _2 flips sides in the 3/4 view.
- Flow characters SUBHAN_COLLEGE and SAMREEN_COLLEGE were built from the full sheets (`*_PICK.png`). I didn't crop out the front panel, because the crop would remove the Flow watermark.

## First frames (0 credits): `renders/S01E01/frames_v001/`, prompts in FRAME_PROMPTS.md
- 2D, 2E1, 2E2, 3A1: approved on the first try. I checked mole side, shave, braid, pin, hoops, costume and set.
- 3A2: try 1 rejected (kameez colour changed, mole drifted to the centre). Try 2 approved, made with the 3A1 frame as an extra reference.

## Animation (Veo 3.1 - Fast, 20 credits each): `renders/S01E01/facetest_v002/`, prompts in ANIMATE_PROMPTS.md
Checks per clip: transcript (whisper), median voice pitch (`tools/voice_pitch.py`), and a contact sheet showing whose lips move.
| Clip | Speaker on screen | Voice | Words | Subtitles | Verdict |
|---|---|---|---|---|---|
| 2D_v002 | Samreen only; Subhan's lips closed | female, about 267 Hz | exact | none | **PASS** |
| 2E1_v002 | Subhan | male, about 131 Hz | exact | none | **PASS** |
| 2E2_v002 | Samreen | female, about 229 Hz | exact; long pause after "Nahi." (trim in edit). Whisper showed a repeat that the audio does not contain. | none | **PASS** |
| 3A1_v002 | Subhan (lips and gesture); Samreen smiles with her mouth closed | **about 200 Hz, higher than his 131 Hz in 2E1** | exact | none | **PASS on picture, voice needs a listen.** It may be a whiny, rising delivery or a female-sounding voice. If it's wrong: one re-roll (20 credits), or fix it at the planned voice-conversion pass. |
| 3A2_v002 | Samreen | female | ad-lib: "Hai phiki hai … bhool gaya hai" | none | **REJECTED**: a second papad appears for about 3 s |
| 3A2_v003 | Samreen | female, about 258 Hz | exact | none | **PASS** (single re-roll) |

Credits: 728 → 608 (6 clips = 120). Faces hold from frame to clip in all six.


## Veo 3.1 Lite test (2026-11-18, 10 credits): `renders/S01E01/facetest_v002/2E1_LITE_v001.mp4`
Same approved first frame (`frames_v001/2E1_F_v001.png`) and the same prompt as 2E1_v002 (Fast).
| Check | Fast 2E1_v002 | Lite 2E1_LITE_v001 |
|---|---|---|
| Face hold vs frame | holds | holds; clean-shaven, curls and ears the same |
| Lip sync / speaker | Subhan only | Subhan only |
| Voice | male, about 131 Hz | male, about 121 Hz |
| Words | exact | exact (whisper showed a repeat, but the audio has one speech block at 2.3–3.8 s) |
| Motion | natural head and eye moves | natural; slightly fewer micro-expressions |
| Sharpness | 1280×720, video about 1.41 Mb/s | 1280×720, about 1.25 Mb/s; side-by-side face crops look equal |
| Subtitles / text | none | none |

**Verdict: Lite is good enough for dialogue close-ups, OTS shots and simple two-shots when it starts from an approved first frame.** I expect it to hold for calm wide shots too. It is **not yet proven for action** (the mallakhamb climb and spiral, the parapet step-over and the ledge drop): test one action shot on Lite before committing, and keep Fast as the fallback for action and for any Lite clip that fails twice.
