# S01E01 production log (crisp cut, FLOW_SHOTLIST_V003)

- **Account:** A. **Model:** Veo 3.1 Lite (10 credits per clip) for all clips, per the user's decision. Fast only for an action shot that fails on Lite.
- **Workflow:** free first-frame still (`frames_v002/`) → review → animate with `first_frame` (`clips_v001/`) → review (speaker, voice, exact line, no subtitles, face matches frame, no extra or vanished props) → one re-roll at most, then flag.
- **Supporting-cast references** (`characters/support/`, 0 credits, approved 2026-11-18): SUBHAN_NOIDA (26, light stubble, lanyard), SAMREEN_PRE (27, one mole on her right, hoops, dusty-rose suit), AMMI, SHERA, SIDDIQUI.
- **Reused from the face test:** 2D, 2E1, 2E2, 3A1, 3A2 (frames in `frames_v001/`, clips in `facetest_v002/`).
- **Prompt sources:** `episodes/S01E01/FRAME_PLAN_V003.json` and `ANIMATE_PLAN_V003.json`. Several prompts were hand-tuned to the actual frame; those exact texts are recorded below.

## Frames
| Shot | File | Verdict |
|---|---|---|
| 1A | 1A_F_v001.png | PASS: eyes already open in the frame; the clip prompt was adjusted to match |
| 1B | 1B_F_v001.png | PASS |
| 1C | 1C_F_v001.png | PASS |
| 1D | 1D_F_v002.png | PASS on try 2 (try 1 hit a Flow interface error). Note: his chain reads gold, versus silver in 1A/1B; minor in low light, flag for the grade |
| 1E | 1E_F_v002.png | PASS on try 2 (try 1 hit a Flow interface error). Same chain-colour note |
| 1F | 1F_F_v001.png | PASS: scarred hand holds a photo of the college leads |
| 2F | 2F_F_v001.png | PASS |
| 2G | 2G_F_v001.png | PASS |
| 3B | 3B_F_v001.png | PASS |
| 3D | 3D_F_v001_REJECTED.png | REJECTED: lower rows of the merit list repeat the names semi-legibly; re-rolled |
| 3F | 3F_F_v001_REJECTED.png | REJECTED: notification text too small to read; re-rolled |
| 4A | 4A_F_v001.png | PASS; becomes the set reference for the whole hall |
| 4B, 4C, 4E | *_F_v001_REJECTED.png | REJECTED: each shows a different hall (set continuity); re-rolled with the 4A frame as reference |
| 4F1 | 4F1_F_v001.png | PASS |
| 4F2 | 4F2_F_v001_REJECTED.png | REJECTED: tracksuit lost its white stripe and the steps belong to a different building; re-rolled with the 4F1 frame as reference |

## Clips (Lite, 10 credits each)
| Shot | File | Verdict |
|---|---|---|
| 1A | 1A_v001.mp4 | PASS: face holds; he lifts his head and listens |
| 1B | 1B_v001.mp4 | PASS: phone push-in; he turns, tense |
| 1C | 1C_v001.mp4 | **REJECTED**: the steel rod disappears from his hand mid-shot. Re-rolled with a prop lock (1 retry) |
| 1F | 1F_v001.mp4 | PASS: thumb on the photo, lamp clicks to black |
| 2F | 2F_v001.mp4 | PASS: Samreen only, female (about 242 Hz), exact fail-safe line, no subtitles |
| 2G | 2G_v001.mp4 | PASS: Subhan speaks, male (about 143 Hz), exact line, pin move done |
| 3B | 3B_v001.mp4 | PASS (recovered from Flow after the restart): tapping and humming, Samreen laughs |

**05:15–07:18 gap:** the Claude Code process restarted, which wiped flow-mcp's job queue. No credits were lost (7 clips charged, 7 on disk). Re-queued at 07:20: frames into `flow-mcp-out/S01E01_frames_v003/` and clips into `flow-mcp-out/S01E01_clips_v002/`.

## 09:35: upload de-duplication
- The repeated "fm-…-refN.png" / "fm-…-start.png" tiles in Flow were **uploads**, not generations (0 credits). flow-mcp uploads a local file every time it is passed as a reference or first frame.
- From now on, first frames are passed as `asset:<still title already in Flow>` (e.g. `asset:S01E01_frames_v004-scene-01`), and references use Flow characters or existing assets. Supporting-cast Flow characters will be created (free) once the queue is idle.
- Clean-up of the existing duplicate uploads (Trash, restorable) is **waiting for the user's yes**.
- Queued 09:35: 5A, 5B1, 5C2 clips; 3D, 3F, 4B, 4C (Lite action test), 4D, 4E, 4F1, 4F2, 4G clips (12 × 10 credits); 5C3 frame re-roll; empty-handed 1C/1D/1E frames.

## 09:40: age check (user flag)
- **REJECTED 5C2_F_v001 and 5C3 (white-room try): Samreen reads 35–40, not 27.** Root cause: the `CHAR_SAMREEN_PRE_REF_V001` sheet itself reads about 30+, and the model aged her further. The queued 5C2 clip was cancelled before it ran (0 credits).
- Fix for every scene-5+ frame: attach the locked college pick (`asset:SAMREEN_COLLEGE` / `asset:SUBHAN_COLLEGE`) for the face, and say "looks 27, youthful, same face as reference, no ageing" (Subhan: "looks 26, light stubble"). The PRE/NOIDA sheets are no longer used as face references, only for wardrobe notes.
- Re-check of scene-5 frames: 5A (both figures small, reads OK) and 5B1 (Subhan from behind) pass. 5C2 and 5C3 are being re-made.

## 09:45: user flag on 1C
- **REJECTED 1C_F_v002 (empty-handed try 1):** rough concrete stairs (set mismatch), shorts instead of the lungi, back only, walking up. Re-made with `asset:REHAN` plus the original 1C and 1A frames as set and costume references: coming DOWN toward camera, face lit, hand on the railing, landing door with light behind him.
- Scene 5 checked: 5D (Rehan, balcony), 5E (Subhan 26, stove), 5F (Rehan with cylinder at the door), 5G2 (Rehan with Ammi) all PASS. Rehan carrying the cylinder is correct per screenplay_v2. Clips queued on Lite.

## 09:50: "asset:" first frames don't work
- `first_frame: asset:<still title>` fails in flow-mcp: Flow's frame picker only lists Uploads, so the lookup times out (`locator.waitFor: Timeout 10000ms … option /^S01E01_frames_v004-scene-01/`). 5A and 5B1 failed this way (not charged); the picker was left open.
- Cancelled 14 queued clips and 2 stills that used asset first frames or asset frame references (none had started). Re-queued all of them with local file paths (`clips_v005`, `frames_v006`). **Rule:** first frames and frame references must be local files; Flow characters (`asset:SAMREEN_COLLEGE`, etc.) still work as references.
- 1C: one final attempt queued (frames_v006 scene-01). If it fails, report the cause and stop.
| 1D | clips_v001/1D_v003.mp4 | PASS (empty-handed): exact "Kaun hai?"; only Rehan on screen. Voice pitch is unclear because of the TV duet; flagged for a listen |
| 3F | clips_v001/3F_v001.mp4 | PASS: notification read, screenshot flash |
| 4B | clips_v001/4B_v001.mp4 | PASS on picture and words ("Chalo, machine ki doctor!"); shout pitch reads high (about 320 Hz, crowd mixed in); **voice listen needed** |
| 3D | — | Flow generic failure ("failed to generate", not charged); retried once unchanged |
| 5C2/5C3 frames | 5C2_F_v002 / 5C3_F_v002 | PASS: Samreen reads 27, single mole, same face as the college pick |

## 11:25 (after the third restart, ~10:17)
| 4C | clips_v001/4C_v001.mp4 | PASS: **Lite action test passed** (clean rope grip, believable climb, face held, no extra limbs). Decision: Lite for all action |
| 4D | clips_v001/4D_v001.mp4 | PASS (recovered from Flow) |
| 5B1 | clips_v001/5B1_v001.mp4 | PASS: Ammi, exact line, female |
| 3D | — | FAILED twice (Flow generic error). FLAG: use the 3D still as a held / slow-push frame in the edit |
| 1C frame | 1C_F_v003.png | PASS: marble stairs, coming down, vest + lungi, landing door with light |
| 1E frame | 1E_F_v004.png | PASS: same drawing room as 1D |
| 5A | — | clip never rendered before the restart; re-queued |
| 1D | 1D_v003_REJECTED_USER.mp4 | **REJECTED by the user**: "Kaun hai" delivered stretched and unreal (should sound like a natural 'kon hai'); flat, poor expression. Re-rolled once with an acting note (narrowing eyes, set jaw, controlled suspicion) and a pronunciation note (KON-hai, short, low). If the voice still misses, fix it in post with the locked Rehan voice (VOICE_BIBLE). |

## 11:42: new dialogue rules (user feedback on 1D)
- 1D: two Lite re-tries queued (approved by the user, up to 2): (a) "Kaun hai?" with a KON-hai pronunciation note; (b) phonetic "Kon hai?" with direction (head tilt, eyes narrow on the TV, tight jaw, held breath, one slow blink, cold and controlled). I'll pick the better one.
- **From now on, every dialogue prompt:** natural spoken spellings (kon, kya, nahi, yaar…) and an acting line (eyeline, jaw, breath, micro-expression, matching the screenplay emotion). Review checks pronunciation by transcript **and** judges the acting for realism.
- Voices are converted to the locked voices in post, so mouth shape, expression and timing matter most.
- Approved clips I'm re-flagging as possibly weak on delivery: **4B** (shout reads shrill), **2E2** (long dead pause after "Nahi."), **3A1** (high-pitched; the user OK'd it earlier). All others are natural on review.
| 1C | clips_v001/1C_v002.mp4 | PASS: empty-handed, walks down the marble stairs, glances at the lit door |
| 1E | clips_v001/1E_v002.mp4 | PASS: exact "Mard hai toh saamne aa", low male voice, controlled |
| 4E | clips_v001/4E_v002.mp4 | PASS: spiral descent, lands, applause |
| 4F1 | clips_v001/4F1_v002.mp4 | PASS: exact, male |
| 4F2 | clips_v001/4F2_v002.mp4 | PASS: exact, female, natural delivery |
| 4G | clips_v001/4G_v002.mp4 | PASS: exact line, she leans her head on his shoulder |
**Approved total: 23 / 91.**

## 2026-11-18 afternoon: face audit + Hindi plan (user flags: weak Hindi pronunciation, inconsistent faces)
- **Fourth restart** wiped the queue. The 1D retakes, the 5A clip and the frames_v007/v008 stills had not run, except frames_v007 scene-01 (5H1). Credits are still **398** (confirmed by flow_status), so nothing was lost.
- **Face audit:** `FACE_AUDIT_V001.md` and sheets in `face_audit/`.
  - Rehan holds in every clip; the lab shots hold.
  - Drift appears at the **still** step whenever hair, wardrobe or light leaves the reference look: 3A1, 3A2, 3B, 3F, 4F1, 4F2, 4G.
  - Inside each clip, Veo holds the first-frame face, so Lite is not the cause.
  - Fix proposed: per-look face references, one age per prompt, and a face gate.
  - Samreen and Subhan face and dialogue clips are **on hold** until the coordinator and user approve the fix.
- 5H1_F_v001 (loose hair, kitchen): **HOLD** for the face gate. It shows the same glamorous loose-hair face as the canteen. Saved as `frames_v003/5H1_F_v001_HOLD_FACEGATE.jpeg`.
- **Hindi:**
  - Added `dialogue_roman` (natural spellings) and `dialogue_devanagari` to all 72 speaking shots with `tools/add_devanagari_v003.py`. Backup: `FLOW_SHOTLIST_V003.backup_pre_devanagari.json`.
  - Small spoken-grammar fixes in the new fields only: 5F "baj", 6A1 "Okhla wale", 8G1 "Ammi ka dialysis", 9B2 "apne ghar ka", 10A1 "theek hain", 3A2 "Pheeki", 9D "sambhaal".
  - The re-voice plan is written in `tools/voice/revoice_ep1.py` (plan only, **not run**).
- **Devanagari prompt test:** 5C2 on Lite, first frame 5C2_F_v002, line written in Devanagari plus an acting direction. Prompt: `devanagari_test_5C2_prompt.json`.
  - Try 1 (job f41d90ad): Flow generic failure, not charged.
  - Try 2 (job a5fd0624): running.
- Devanagari test, try 2 (a5fd0624): Flow hung and flow-mcp timed out after 720 s. The tile has no Download item (failed tile). **No result after 2 tries. Stopped and not retried** (only one test was authorized).
- Afterwards flow_status reads **448 credits**, not the 398 expected. Cause unknown; possibly Flow refunded earlier failed tiles. Recorded as observed.
- Possible pattern, not proven: both failures came from the Devanagari-script prompt. The same 5C2 frame with a Roman-script prompt is untested. Shot 3D also failed twice with no Devanagari, so this may just be Flow instability.
- Coordinator chose option (b): no more Veo Devanagari tries. The re-voice sample is **blocked locally**: this PC has no torch, chatterbox or faster-whisper, and only Python 3.14. Nothing was installed. Hand-off bundle for a cloud run: `renders/S01E01/revoice_handoff_v001/` (clips 2E1, 2E2, 1E, the locked refs, windows.json with Devanagari text and whisper word windows, the script). Whisper heard Veo's 2E2 as "वॉल्फ" (for valve) and 2E1 as "एटिट्टुट" (for attitude): more evidence that Veo's own Hindi audio is weak.
