# Ep1 dubbing triage (2026-11-18, after the Hindi reversal)

Rule from the user: finished clips are kept; their speech is muted and replaced later by voiceover from the three main characters' recorded voices. A clip with a close-up speaking face would visibly mismatch, so those are redone in Hindi. New clips are generated in Hindi (Devanagari lines in the prompt). No voice tool has been run; the choice of recorded voices waits for the coordinator/user.

## Finished clips
| Clip | Class | Why |
|---|---|---|
| 1A, 1B, 1C, 1F, 3B, 3F, 4C, 4D, 4E | KEEP as-is | no speech (3B hums, 3F phone insert) |
| 2D (Samreen) | KEEP-AND-DUB | two-shot, faces small |
| 4F1 (Subhan, medium), 4G (Samreen, two-shot, head on his shoulder) | KEEP-AND-DUB | speaker readable but not tight close-up; cover with the other face's reaction if needed |
| 5C3 (Subhan, laughing), 5F (Rehan at the door), 5G2 (Rehan, kitchen), 5I3 (Rehan, handshake) | KEEP-AND-DUB | medium shots |
| 6D (Rehan profile at the CCTV wall), 7C (two-shot ring), 7E1 (Samreen "Waada?" when it finishes) | KEEP-AND-DUB | profile or two-shot |
| 2E1, 2E2, 2F, 2G, 5B1, 5J2 | **REDO IN HINDI** | over-the-shoulder medium close-ups with the speaking mouth in view (2G also has the bindi flaw) |
| 3A2, 5C2 | NEW IN HINDI | the English takes were rejected (stray caption; logo/dissolves/face drift) |
Cutaway cover for any mismatch: over-the-shoulder or reaction shot of the listener from the same scene, or the push-in still.

## Still to generate in Hindi (V006): 22 clips = 220 credits (+ ~20% re-rolls = about 265)
New (16): 1E, 4A (new empty-set compositions), 3A2, 5C2, 7E2, 8E, 8F3, 8H, 8K1, 8L, 9A, 9C, 10D3, 10E, 10G, 11B. Redo (6): 2E1, 2E2, 2F, 2G, 5B1, 5J2.
**Before bulk:** a 3-clip Hindi proof (Subhan 2E1, Samreen 5C2, Rehan 5F), 30 credits, to test whether Veo pronounces Devanagari Hindi well enough to skip dubbing.

## Archived recorded voices (intact on 2026-11-18; listing only)
| Character | File (assets/voice_tests/) | Length |
|---|---|---|
| Subhan | `v004/refs/VOICE_SUBHAN_REF_USER_V002.wav` (locked), `v003/refs/..._V001.wav`, user originals `Subhan voice.ogg` (7.3 s), `Subhan sample 2.ogg` (31.1 s), TTS option `v004/SUBHAN_option_A_ex0.8.mp3` (7.7 s) | 15.9 s locked ref |
| Rehan | `v003/refs/VOICE_REHAN_REF_USER_V001.wav` (locked), user originals `sample voice for Rehan 1..4.mp4` (7.4, 3.6, 11.1, 32.7 s) | 13.5 s locked ref |
| Samreen | `v003/refs/VOICE_SAMREEN_REF_VEENA_VINAYA_V001.wav` (TTS reference, only 2.6 s), `v003/07_m1_samreen_firm.mp3` | no human recording of Samreen on file |
Tools not run: `tools/voice/revoice_ep1.py` (needs torch/chatterbox, not installed here; hand-off bundle `renders/S01E01/revoice_handoff_v001/`).
Note for the dubbing decision: real recordings exist for Subhan and Rehan; Samreen has only a short TTS reference, so a human Samreen recording would be needed for a natural result.

## Standing decision (user, 2026-11-18 ~9:04 PM IST)
Newly generated Hindi clips keep Flow's own voices and are NOT dubbed when their pronunciation passes the Hindi transcript check (Whisper hi vs the intended line). Dubbing is used only for (1) finished English-speech clips we keep (KEEP-AND-DUB list) and (2) a new Hindi clip whose pronunciation still fails after its one re-roll. Approved dubbing voices: Samreen = Veena "vinaya", Subhan = option A, Rehan = the approved clone of the user's reference. Small voice differences are fine; correct pronunciation is the bar.
