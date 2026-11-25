# EP1_v11 notes (breakup rebuilt; 2026-11-25)
## Honest review of the slap attempts (frame sheets in docs/EP1_SLAP_REVIEW)
- Attempt 0 (v10 10S3R, two-shot): she raises her arm high like waving, then connects with a punch-like shove at shoulder/cheek height; his head response is weak and he covers his face with both hands; she turns away smiling-crying; the sequence reads like a staged mime. REJECTED.
- Attempt 1 (10SA, 10SB; 10SC failed uncharged): SA: she talks through the shot and raises a FIST (a punch to his shoulder, not a slap). SB: his own hand intrudes at his ear, the head does not snap, and a rose-pink patch appears on his cheek (rouge/paint-like). REJECTED.
- Attempt 2 (10SA2, 10SB2, 10SC2): SA2 USABLE: over his shoulder, she holds a beat with tears, then her open flat palm sweeps across the frame at face level and the clip ends in a whip-blur wipe (contact never rendered). SB2: head did not turn, he spoke, a wet streak on the cheek. REJECTED. SC2 timed out at 720 s (not charged).
- Attempt 3 (10SB3, from a purpose-made profile frame): USABLE: his head is already turned in profile as if just struck, a tear, he turns slowly back to camera; clean skin, no marks, no hands.
What is used: SA2 (3.0-4.4 s, cut on the swing) -> synthetic palm-crack foley on the cut -> SB3 (0-3.8 s) -> 10S4R (her crying close-up, line through tears, then she walks away). A separate crying shot (SC) was not obtained; the start of 10S4R covers it.
What still looks off (not oversold): the contact is implied, never seen, so it depends on the cut and the foley; in SA2 her sweeping arm is long and can read a little like a wave before the blur; the 10U3R/10SB frames show a dark wooden bench that does not match the stone bench of the other shots (blurred); Samreen's crying in 10S4R reads strong/broad; no sharp breath/ringing foley beyond the palm crack.
## Singing cause (v10)
The Kahani song's AI-vocal fade-in began at the end of 10S4's last word ("...सुभान") because the song was placed at E("10S4")-0.3 s, so Samreen appeared to sing; v11 starts the song after the end of 10S4R (SONG_AFTER/SONG_GAP). Also the clip audio of 10U3 (the very slow take) and others was held on a sustained pitch, which reads as sung. QA gap acknowledged: v10's clip audio was NOT reviewed for singing/music bleed. New QA gate: tools/audio_bleed_check.py (heuristic, flags sustained tonal runs >= 1.0 s; it also flags long spoken vowels, so confirm by ear/Whisper timing) plus a speed check (line over ~5 s = reject).
## Lines now (final, in order)
1 Samreen "सुभान, मैं रेहान से शादी कर रही हूँ। तुम मुझे भूल जाओ।" (10S1)
2 Subhan "उस लोडू से शादी करोगी तुम?" (10U1R, 2.2 s)
3 Samreen "गाली मत दो मेरे रेहान को।" (10U2)
4 Subhan "चार चवन्नी घोड़े पे, रेहान मेरे लोड़े पे।" (10U3R, 4.9 s; the user asked for ~2.5 s)
5 slap (SA2 -> SB3), 6 Samreen crying "हो सके तो मुझे भूल जाना सुभान।" (10S4R), then the song.

## Built
EP1_v11.mp4: 557.0 s (9.28 min), -16.0 LUFS, -1.6 dBFS (unlimited copy in _v11/). Cut list EP1_v11_cuts_list.md. Order: 10S1, 10U1R, 10U2, 10U3F (10U3R sped 1.3x with pitch kept: line about 3.8 s; the re-roll 10U3R2 came out slower at 6 s and is not used), 10SA2 (3.0-4.4 s), palm-crack foley at 7:00.6, 10SB3, 10S4R, then 10I, the Kahani song from 7:12.9 (432.9 s) to 8:46.4, and the walks. Frame sheet of the final slap sequence: docs/EP1_SLAP_REVIEW/v11_final_slap_sequence.png. Flags: Subhan's taunt shot shows the dark wooden bench; in the final cut Samreen's raised hand holds about 1.4 s before the cut, so the swing itself lands on the cut/foley rather than being seen; the taunt at 1.3x is slightly brisk.
## Credits (account A, started at 1,050)
Breakup re-shoots 50 + slap attempts 1-3 and the taunt re-takes 70 + the 10U3R2 re-roll 10 = 130 on A; A reads about 920. B unchanged at 17. Ep1 cap this round 250: 130 used.
