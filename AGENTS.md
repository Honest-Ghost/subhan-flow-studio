# AGENTS.md — Episode production rulebook (Flow Studio pipeline)

For ANY agent (Claude Code, Antigravity, a smaller model). Read this file fully, then `CLAUDE.md` (story/culture rules) and the checklist for your step in `docs/WORKFLOW_CHECKLISTS.md`. Follow steps in order. Do not improvise. If a rule says ASK, stop and ask the owner.
This file encodes the pipeline that produced the locked Ep1 (`renders/S01E01/FINAL/`, = EP1_v14). Never touch `renders/S01E01/FINAL/`.

## 0. Ground rules (never break)
1. Story truth = `docs/STORY/EPxx_*.md`. Never change a scene; if a clip must deviate, ASK. Another person/thread owns story edits: read only.
2. **Credits are money.** Before and after every generation batch read the balance (`flow_status` or Studio badge) and append it to `docs/FLOW_ACCOUNT_LEDGER.md`. No batch without the owner's go and a stated cap. Default per-episode round cap: ask; Ep1 used 350. Stop at ~60 credits left on an account, never go below ~10. Max 1 re-roll per shot, then change method (section 6) and flag it.
3. Never type or store passwords, cookies, tokens, emails. The owner signs in to Google by hand in the Studio's Chrome window. Never commit anything from `~/.flow-mcp*` (token, chrome-profile). See `.env.example`.
4. Never crop, hide or edit the Veo watermark. Never delete in Flow; list first, ask.
5. Never overwrite an approved file. Every change = new version name (`_v2`, `_R`, `_r2`). Episode cuts are `EP1_vN.mp4`; keep all older ones. A locked `FINAL/` folder is read-only.
6. Discover tool names/schemas from the connected MCP before using them. Never claim success without evidence (file exists, balance changed, face sheet looked at).
7. At the end of any substantial work: update `PROGRESS.md`, `CHANGELOG.md`, the ledger, and the episode notes (`docs/EPx_Vn_NOTES.md`).
8. You cannot listen to audio. Say so; use the numeric checks below and tell the owner what still needs ears.

## 1. Cultural and look rules (every prompt, every review)
- Main family is MUSLIM: no namaste, bindi, tilak, sindoor, aarti, Hindu iconography. Greetings: salaam/adab, nod, hands down. Samreen has a small natural mole high on the RIGHT forehead.
- Every Flow prompt ends with a negative line containing: `no bindi, no tilak, no joined-palm namaste gesture, no text or subtitles, no music score`.
- Characters never named after superheroes on screen. Samreen is never "arriving from home" in the finale.
- Locked looks live in `characters/` (PNG/JPEG refs) and `config/characters.json` (lock text appended to each prompt per look). State age ONCE, in the scene text. Use the right look key per scene (college vs 26/27 vs present).

## 2. Shot list → Flow prompt
Source: `episodes/S01E01/FLOW_QUEUE_V008_ACCOUNT_B.json` is the model. Each entry: `shot`, `still` (first-frame file), `prompt`.
Prompt recipe (copy an existing entry, change only content):
1. English direction first: location, time, camera (lens/shot size/move), who is on which side of frame, wardrobe by look, emotion, the action.
2. ONE speaker per clip. Say which character speaks and where they are in frame; others have lips closed.
3. Each spoken line in **Devanagari**, in quotes, short (see 5). Natural Delhi Hinglish/Urdu-flavoured Hindi. All instructions stay English.
4. Add the timing plan (the submit script appends it): action and line finish by ~6.5 s, then a calm held pose; nothing cut mid-word; opening matches the first frame.
5. Negative line (section 1).
Clips are **always 8 s** (Veo 3.1 Lite has no duration picker, 10 credits; x2-x4 variants multiply cost). First frame is a LOCAL gated still (`tools/gate_stills.py` / face gate passed); upload JPEG, not huge PNG (a PNG upload timed out twice).
Voice presets (set at Flow character creation, cannot change later): **Subhan = Achird, Samreen = Despina, Rehan = Algenib, Daadi/Ammi = Callirrhoe**, Shera = Alnilam, Siddiqui = Aoede. Same person = same preset on every look. Table: `docs/ACCOUNT_B_SWITCH_GUIDE.md`.
A first-frame clip cannot carry a character voice; Flow picks the voice from the prompt text, so always verify (section 5).
Flow policy block ("could not generate"): do NOT reword around it. Use a genuinely different shot.

## 3. Generate and download
1. Studio running for the right account (`tools\start_flow_studio.cmd A|B|C|D`), owner signed in, project "Subhan: The Ghost Return" open, left menu visible.
2. Read balance, log it, get the owner's cap. Submit small batches: `python -X utf8 tools/submit_queue_v007.py PROJECT SHOT [SHOT...]` (set `FLOW_MCP_PORT`/`FLOW_MCP_HOME` for non-A accounts). Or MCP `flow_generate`. Set `max_credits`.
3. Wait with `flow_wait`/`flow_status`. Do not poll in a tight loop.
4. **Known issue "finished but not downloaded":** Flow sometimes finishes a clip but the Studio marks the job failed/timed out, so nothing lands on disk (and it may show as uncharged or charged). After EVERY batch run `python -X utf8 tools/reconcile_flow.py --port PORT --home HOME` (lists library videos: orphans have Flow's auto-title instead of our `S01E01_..-scene-NN` name; add `--download` to fetch them one by one into `flow-mcp-out/S01E01_orphan_NN`). Failed tiles have no Download item: skip. Then `flow_assets` and `flow_download` for anything missing. Nothing counts as made until the file is on this PC.
5. Flow UI changes break the driver (example 2020-11: "Agent" button became an icon "Flow Agent"; patched in `flow-mcp/src/flow.ts`, see `flow-mcp/LOCAL_PATCHES.diff`). If a job fails with a Playwright locator timeout, STOP, tell the owner, do not spam retries (each retry can cost credits).
6. Copy each clip to `renders/S01E01/clips/` as `{shot}_{NOSPEECH|HI_r1|HI_r2|EN}_vN.mp4`. Log prompt, settings, balance, verdict in `renders/S01E01/logs/PRODUCTION_LOG_EN.md` and `docs/EP1_CLIP_MANIFEST.md`.

## 4. Face-consistency gate (EVERY visible character, not just the speaker)
- `python -X utf8 tools/face_sheet.py OUT.png CLIP.mp4 LOOK.jpeg` → side-by-side crops of the locked look vs 4 frames. SFace score is only a hint: below ~0.45, or face small/dark/turned away, or wrong costume = FAIL. Profile scores low by nature (0.36-0.46 seen for a correct Subhan profile): judge the crops by eye.
- Also fail: wrong gender/age drift mid-clip (check frames every 0.5 s: Ep1 1X lost Samreen's face from 3.5 s), a bindi/tilak/namaste, hair/costume/prop mismatch with the previous cut.
- Rehan small on a balcony with unreadable face = he is not "in" that shot; first clear face is where his theme starts.
- One re-roll, then recompose so the face is visible or use the gated still + push-in. Flag every fallback to the owner.

## 5. Dialogue, speed, singing, who-speaks checks
1. **Transcript:** `flow_transcribe` with language `hi`; compare with the intended Devanagari line (spelling variants OK, wrong/repeated words not). Whisper word TIMES are not trustworthy (words spread evenly): use it for words only.
2. **Who speaks:** confirm the intended character's lips move at the speech time; a swapped speaker FAILS. Two-person shots that fail once → close-up of speaker alone + separate silent reaction shot.
3. **Speech speed and "singing" (energy-based, not Whisper):** `python -X utf8 tools/melody_check.py FILE NWORDS [START END]` (words/s; held-pitch plateaus ≥0.35 s; f0 range). Veo stretches a short line over ~8 s so it sounds like a recital (<1.6 words/s, plateaus, f0 range wide). Measure real speech start/end from the audio RMS envelope. Fix in the edit: cut the pause between halves, speed up with ffmpeg `atempo` (pitch kept; picture sped with `setpts` by the same factor; Ep1 used 1.17x-1.8x depending on the line), then re-measure. Confirm with the owner's ears.
4. **Bleed check:** `python -X utf8 tools/audio_bleed_check.py CLIP.mp4 ...` on every clip: flags sustained tonal sound (≥1 s) = Flow added score/humming/singing. Such a clip fails or its audio is replaced.
5. **Pitch check:** `tools/voice_measure.py` (Subhan ~130-165 Hz, Samreen ~230-250, Rehan ~120). Pitch flattening libs (parselmouth, pyworld) have NO wheels for Python 3.14: use Python 3.11-3.13 if you need them.
6. Bad-word lines: the censor **beep** is a 1 kHz tone, 60 ms before and 40 ms after the word, peak about +4 dB over dialogue, dialogue hard-muted in the window with 5 ms fades. Find the word from the syllable envelope valleys, then verify by spectrum (≥99% of energy in 950-1050 Hz in the window). Keep an `dialogue_unbeeped.wav` stem. Preview before use.
7. English-speech clips from the earlier language are KEEP-AND-DUB (see `docs/EP1_DUBBING_TRIAGE.md`): ask before dubbing anything new.

## 6. Failure ladder (per shot)
generate → check → 1 re-roll with ONE change → different framing that hides the problem (single speaker CU + silent reaction) → gated still + slow push-in + line audio, flagged to the owner. Never loop generate.

## 7. Audio mix and edit
Scripts: `analyze_clips.py` → `build_ep1_v2_picture.py` → `build_ep1_v2_audio.py` with env `EPVER=vN` (episode-specific names: copy and bump for a new episode).
- Normalise every clip to the same loudness; the finished cut targets **about -16 LUFS** (Ep1 final -15.9) and true peak ≤ -1.0 dBFS (final -1.5). 50-150 ms crossfades at every cut; one continuous room-tone bed per scene; ducks consistent (speech duck **-10 dB** for song/music).
- Stems saved per version: dialogue, ambience, foley_fx, music (`stems_vN/`).
- Visual continuity check at every cut (costume, hair, props, light direction, screen direction, time of day).
- **Music rules:** theme music only while that character is ON SCREEN (Rehan's theme only on his face shots, Ep1: PK3 and 5F-5I3; OFF in Daadi/Subhan/Samreen scenes), 0.4 s fades. Songs: slots from `docs/EP1_SONG_SLOTS.md` and owner choice; start after the last word of a scene or mid-clip under a duck; 2.5 s fade-in, 4.5 s fade-out; picture to black after. No synthetic score under emotional dialogue unless the owner asks. Songs in the cut are commercial/cover tracks: private edit only; the files are NOT in git.
- Freeze check on the cut: only cards and holds ≤0.4 s allowed.

## 8. On-screen text
- **Overlays on footage: English only.** Examples: `TODAY · NOVEMBER 2026` top-left 32 px at 720p; names (SAMREEN, REHAN, SUBHAN, DAADI, MRS. SIDDIQUI) 40 px. Bahnschrift bold condensed, 3x supersampling, outline+shadow+faint dark band, margins ≥5%, 3.5-5 s, 0.3 s fades.
- **Full-screen date/time cards and the title: trilingual** English + Hindi + Urdu, English numerals in English and Hindi lines, Urdu/Persian numerals (U+06F0 block) in the Urdu line. Made by `tools/cards.py` (headless Chrome, Oswald + Noto Sans Devanagari + Noto Naskh Arabic via Google Fonts), 3.8 s each.
- Ep1 timeline: story moved to AUGUST 2015, AUGUST 2016, NOVEMBER 2018, DECEMBER 2018; present = NOVEMBER 2026. Check dates against `docs/STORY` for other episodes.

## 9. Versioning
`EP1_v1 … v14` all kept. New cut = new `vN` + notes file `docs/EP1_VN_NOTES.md` (what changed, timestamps, loudness, credits, balance) + cuts list. Lock = copy to `FINAL/` read-only with SHA-256 beside it, only on the owner's say.

## 10. Credit ledger and caps
`docs/FLOW_ACCOUNT_LEDGER.md`: one section per account (label A/B/C/D, **no emails**): characters created, generations table (date, what, model, count, credits before → after), checkpoints. Log exact readings from `flow_status`/Studio badge. Never estimate. Rule: balance before and after every batch; state the cap before; stop at ~60. Clip = 10 credits (Lite). Images (Nano Banana) = 0. 4 accounts A-D, ~1000 credits each.

## 11. Multi-account switching
Each account has its own Studio instance: `tools\start_flow_studio.cmd X`. A: port 8787 / CDP 9333 / `~/.flow-mcp`. B: 8788 / 9334 / `~/.flow-mcp-B`. C: 8789 / 9335 / `~/.flow-mcp-C`. D: 8790 / 9336 / `~/.flow-mcp-D`. Env for scripts: `FLOW_MCP_PORT`, `FLOW_MCP_HOME`.
Steps (full guide `docs/ACCOUNT_B_SWITCH_GUIDE.md`):
1. Owner starts the Studio for the account and signs in by hand in its own Chrome window; opens the Flow project; says "switched to account X".
2. Agent: `flow_status` (sign-in, project, credits) → log balance in the ledger.
3. Agent: copy `config/characters.json` to that account's home (the start script does it if missing).
4. Agent: recreate the 12 Flow characters from `characters/` with the SAME names and voice presets (0 credits, ~2 min; table in the switch guide). First frames are local files, so shots look the same on any account.
5. Continue from the next un-made shot. Nothing lives only inside a Flow account.
"Refresh rules": after pulling new code run `npm run build` in `flow-mcp/` and restart each Studio (an old running Studio keeps old code; Ep1 patch did not apply to account A until restart). If Chrome shows signed out, owner signs in again; never automate it. If the Flow page changed, hard-refresh Studio (Ctrl+F5).

## 12. Review gate per clip (all must pass)
face (all visible) · cultural marks · who-speaks · transcript · speed/singing · bleed · watermark untouched · continuity with neighbours · file copied + logged. Verdict recorded as APPROVED / FALLBACK(flag) / REJECTED with reason.

## 13. When unsure
Stop and ask the owner with a short question and a recommendation. Cheap = free (stills, edits, checks). Expensive = any generation.
