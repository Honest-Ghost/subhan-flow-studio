# ASSET MANIFEST

| Asset ID | Path | Type | Use | Duration | md5 (12) | Source | Rights | Status |
|---|---|---|---|---|---|---|---|---|
| MUSIC_REMIX_SAJAN_FULL_V001 | `assets/music/sajan sajan batman remix.opus` | Music (Opus, 48 kHz stereo, ~134 kb/s) | Source for cues M7.1 (Ep7 SC06 entrance) and M8.2 (Ep8 SC08 team fight) | 262.74 s | 39a765298e0a | Supplied by user 2026-11-17 (full-length version) | User states reuse rights for this remix (2026-11-17). Licence document to be filed under `production/rights/` before release. | Approved for edit |

## Cue in-points in the full track
| Cue | In-point | How found |
|---|---|---|
| M8.2 "Saath" | **200.79 s** (3:20.8), 44.5 s long in the old cut | Waveform match against the old excerpt (correlation 0.98) |
| M7.1 "Andhera" | **0.574 s** (top of track) | Set 2026-11-18 from the user's reference edit `reference fight scene and bg sound.mp4` (chroma match 0.99; reference time = track time - 0.574 s). Drop to silence at 35.8 s, first-fist slam at 36.65 s track time (0:36.08 reference time). Temp mix `audio/fight/FIGHT_EP7_TEMP_MIX_V001.wav`. |

## Face-gate models (downloaded 2026-11-18 with the user's yes)
Source: official OpenCV Zoo, `https://github.com/opencv/opencv_zoo/raw/main/models/...` (nothing else was downloaded). Used by `tools/face_score.py`.
| Path | Size | sha256 |
|---|---|---|
| `tools/face_models/face_detection_yunet_2023mar.onnx` | 232,589 B | 8f2383e4dd3cfbb4553ea8718107fc0423210dc964f9f4280604804ed2552fa4 |
| `tools/face_models/face_recognition_sface_2021dec.onnx` | 38,696,353 B | 0ba9fbfa01b5270c96627c4ef784da859931e02f04419c829e83484087c34e79 |
Licence: check the model cards in the OpenCV Zoo before release (not yet filed).

## Look reference candidates (2026-11-18)
`characters/looks/CAND_*.jpeg` and `GATE_*.png`: free Flow stills for Subhan plaid/26 and Samreen loose/bun/home/27, generated from the locked picks. Approved by the user 2026-11-18: Subhan plaid (23), Subhan 26 v2, Samreen loose v1, bun v1, 27 v1, home braid.

## Archived and superseded voice assets (2026-11-18, nothing deleted)
Direction change (user): Flow's own preset voices are used for dialogue; cloned/recorded voices are not used.
| Path | What | Status |
|---|---|---|
| `assets/voice_tests/` (all files: Veena v002, v003, v004, Kokoro refs, user recordings for Rehan/Subhan, `refs/`) | Voice tests and locked clone references | ARCHIVED, superseded by `docs/bible/VOICE_LOCK_V2.md` |
| `renders/S01E01/revoice_handoff_v001/` and `tools/voice/revoice_ep1.py` | Hinglish re-voice pipeline | ARCHIVED, not run, stays unused |
| `assets/audio/fight/stems/FIGHT_EP7_STEM_DIALOGUE_V001.wav` | Placeholder cloned dialogue in the Ep7 temp mix | ARCHIVED placeholder; replace with Flow dialogue |

## Removed
- `MUSIC_REMIX_ENTRY_SYNC_SRC_V001.wav` and `MUSIC_REMIX_FIGHT_BG_SRC_V001.wav`: deleted from the PC on 2026-11-17 at the user's request; superseded by the full track.

## Notes
- The reference clips' **video** remains reference-only (film footage): not used in episodes, not fed to generators.
- The source track is never edited in place; cuts are rendered as new files (`MUSIC_M7.1_EDIT_V001.wav`, etc.).

## Fight audio (2026-11-18)
| ID | Path | What | Notes |
|---|---|---|---|
| MUSIC_M7_1_FIGHT_EDIT_V001 | `assets/music/MUSIC_M7_1_FIGHT_EDIT_V001.wav` | Clean M7.1 cue: remix trimmed at 0.574 s so 0:00 = reference video start, 48 kHz/24-bit, 262.2 s | **Use this for the edit.** No SFX. Rendered 2026-11-18. |
| FIGHT_EP7_BEAT_CUT_MAP_V001 | `assets/audio/fight/FIGHT_EP7_BEAT_CUT_MAP_V001.md` | 10 entrance shots + 35 fight shots, each cut on a beat, with main-impact times for Veo clips | User decision 2026-11-18: SFX come from Veo clips; music laid over the merged clips. |
| FIGHT_EP7_TEMP_MIX_V001 (superseded) | `assets/audio/fight/FIGHT_EP7_TEMP_MIX_V001.wav` (+ .mp3) | Ep7 entrance + opening fight temp mix, 4:05, 48 kHz/24-bit, -14 LUFS | Music + synthesised SFX (boots, strobe, gunfire, punches, kicks, armour blocks, body falls, warehouse reverb) + placeholder cloned dialogue. No film audio. Built by `tools/voice/mix.py` + `sfx.py`. |
| FIGHT_EP7_STEM_*_V001 | `assets/audio/fight/stems/` | Music, SFX, dialogue stems | Same timeline (0 = reference video start). |
| FIGHT_EP7_HIT_MAP_V001 | `assets/audio/fight/FIGHT_EP7_HIT_MAP_V001.md` | Timecode of every boot, line, hit and knockdown | Storyboard and shot-timing source for Ep7 SC06–SC08. |
| (reference, not an asset) | `reference fight scene and bg sound.mp4` (project files only) | User's beat-match reference edit, film footage | Reference only: never fed to a generator. Old `Fight scene reference song and fight inspiration/` folder deleted from the PC 2026-11-18 at the user's choice. |

| wicked_sunny (Rehan's theme) | `assets/music/wicked_sunny.mp3` | 21.5 s mp3, 16 kHz mono-grade; user-supplied 2026-11-21 (rights are the user's) | Rehan's cue in EP1 past scenes where he wins over Samreen's family (SC05-SC06). Looped with 2 s crossfades, ducked under dialogue; stem `EP1_CUT/stems_v5/rehan_theme.wav`. |

| O Bedardeya (breakup song) | `assets/music/o_bedardeya_user_supplied.mp3` | 5:13, 44.1 kHz stereo, 320 kbps; user-supplied 2026-11-24 | Placed in EP1_v6 from 10G (6:41.9 of v5b) to the end of the sad-walk montage; fades 2.5 s in / 4 s out, ducked 10 dB under dialogue; stem `EP1_CUT/stems_v6/song_bedardeya.wav`. **Rights note:** this is a commercially released track from a film soundtrack ("Tu Jhoothi Main Makkaar"); it is for the owner's own edit/review only, and clearing the licence is required before any public release. |

| Kahani Suno 2.0 (cover; breakup song) | `assets/music/kahani_suno_2_user_supplied.mp3` | 2:54, 44.1 kHz stereo, 128 kbps; user-supplied 2026-11-25 | Replaces "O Bedardeya" in EP1_v8: starts at 0:19 of the file, right after Samreen's last breakup line, through the end of the sad-walk montage. Stem `EP1_CUT/stems_v8/song_kahani.wav` (swappable). **Rights/likeness note:** commercially released song in an AI-voice cover whose title names a real public figure. Usable in the owner's private edit; a public release carries copyright AND personal-likeness/impersonation risk (a real politician's synthesized voice). Not cleared. |

| Saiyaara (cover, breakup song) | `assets/music/saiyaara_cover_user_supplied.mp4` | 3:55 mp4 (aac 44.1 kHz), user-supplied 2026-11-25 | Replaces Kahani Suno in EP1_v13: starts right after Samreen's last breakup line, plays through the walks, 4.5 s fade-out; stem `EP1_CUT/stems_v13/song_saiyaara.wav`. **Rights flag:** a commercially released song in a cover version (the file name names a real public figure's "voice version"): private edit only; public release carries copyright and likeness/impersonation risk; stem is swappable. |

| EP1_FINAL (= EP1_v14) | `renders/S01E01/FINAL/EP1_FINAL.mp4` (+ .sha256, cuts list, timeline, stems) | 499.8 s, -15.9 LUFS, -1.5 dBFS; read-only; SHA-256 178663b4...0e6ba0 | **FINAL, LOCKED 2026-11-26.** Never overwrite or delete. Rights: contains user-supplied commercial/cover songs (Saiyaara cover; Rehan theme "wicked_sunny") and an AI-voice cover reference: private edit only; public release needs clearance. |
