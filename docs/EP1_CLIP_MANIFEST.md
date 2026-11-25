# Ep1 clip manifest (checkpoint 2026-11-18 ~10:30 PM IST; account A at 98 credits)

Every file is on this PC (nothing lives only in Flow). PASS = face matches by eye on side-by-side crops + the line checks. DUB = speech is English, to be muted and dubbed later. FALLBACK = gated still + push-in + dubbed line.

## Hindi clips (Flow audio kept where it passes) — `renders/S01E01/clips_hi/` (copies) and `clips_en/`
| Shot | File | Verdict |
|---|---|---|
| 5C2 | clips_hi/5C2_HI_proof_v001.mp4 | PASS (plain Hindi line exact; Samreen/Subhan match, Samreen changes when laughing) |
| 3A2 | clips_hi/3A2_HI_v001.mp4 | PASS (फ→प nit) |
| 8E | clips_hi/8E_HI_v001.mp4 | PASS (name "समरीन" heard "सम्रीन") |
| 8F3 | clips_hi/8F3_HI_v002.mp4 | PASS for words + Samreen; REHAN FACE DRIFTS → edit: crop on Samreen, hide Rehan's face (first take 8F3_HI_v001_FACEDRIFT_fallback.mp4 kept) |
| 8H | clips_hi/8H_HI_v002.mp4 | PASS WITH FLAG (re-roll from the new still): exact words, Rehan 123 Hz, Samreen's face visible in profile/three-quarter (loose match). First take clips_hi/8H_HI_v001_REJECTED_samreen.mp4 rejected. No re-rolls left for 8H |
| 8K1 | clips_hi/8K1_HI_v001.mp4 | FAIL on face (Samreen reads older in extreme crying close-up); words OK. Fallback: still 8K1_F_v101 + push-in + dub, or one re-roll on B |
| 9A | clips_hi/9A_HI_v001.mp4 | PASS (Samreen matches; Siddiqui's dupatta beige vs maroon: continuity flag) |
| 10D3 | clips_hi/10D3_HI_v001.mp4 | PASS (extra "हाँ" in the pause, likely a sob: listen) |
| 10E | clips_hi/10E_HI_v001.mp4 | PASS (Subhan pitch 99 Hz, deeper than band) |
| 11B | clips_hi/11B_HI_v001.mp4 | PASS (wide; Rehan's face small by design) |
| 2E1 proof | clips_hi/2E1_HI_proof_v001.mp4 | FAIL on words ("valve" heard as "wolf", pitch 256 Hz): replaced by the plain-Hindi line; redo on B |
| 5F proof | clips_hi/5F_HI_proof_v001.mp4 | FAIL on verification (transcript loop); English 5F kept for dubbing |

## English-speech clips kept (DUB later; speech muted/replaced)
2D, 2G (bindi on Subhan: crop/cover), 4F1, 4G, 5C3, 5F, 5G2, 5I3, 6D (pronunciation flag), 7C (check "Ammi"), 2E1, 2E2, 2F, 5B1, 5J2 (close-ups: cover with cutaways or redo in Hindi on B). Files in `renders/S01E01/clips_en/` and `voice_test_v001/` (2E1_EN, 2E2_EN, 5C3_EN, 5F_EN).
## No-speech clips (KEEP) — `renders/S01E01/clips_v001/`
1A, 1B, 1C (v002), 1F, 3B, 3F, 4C, 4D, 4E.
## Rejected takes (kept for the record)
5C2_EN_v001_REJECTED (logo/dissolves/face drift), 3A2_EN_v001_REJECTED (burned-in caption), 2E2_EN_R2V (reference mode), 1D/1E (policy-blocked; empty-room 1E and empty-hall 4A stills are ready).
## Not generated yet (see ACCOUNT_B_PACK/B_QUEUE.json)
7E1, 7E2, 8H (re-roll), 8L, 9C, 10G, 1E, 4A, plus Hindi redos of 2E1, 2E2, 2F, 2G, 5B1, 5J2 and the 8K1 re-roll. Dubbing list for the English clips: `docs/EP1_DUBBING_SCRIPT.md`.
