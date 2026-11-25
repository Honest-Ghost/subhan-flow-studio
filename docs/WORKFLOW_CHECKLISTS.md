# Workflow checklists (step by step, for any agent)

Rules and reasons are in `AGENTS.md`. Tick every box in order. Write the answer to each "LOG" line in the files named. If a box cannot be ticked, STOP and ask the owner.
Replace `S01E01`/`EP1` with the episode you work on. `PORT`/`HOME` = the account's Studio (A 8787 `~/.flow-mcp`, B 8788 `~/.flow-mcp-B`, C 8789, D 8790).

## A. Session start (5 min, free)
- [ ] Read `AGENTS.md`, `CLAUDE.md`, `PROGRESS.md` (top), `docs/FLOW_ACCOUNT_LEDGER.md` (last section of the account you will use).
- [ ] Read the episode in `docs/STORY/` (read-only) and the latest `docs/EPx_Vn_NOTES.md`.
- [ ] List connected MCP tools (flow_*). If missing: `docs/SETUP_NEW_PC.md` section 6.
- [ ] Studio for the account is up: open `http://127.0.0.1:PORT` (green Ready badge + credits). If not: owner runs `tools\start_flow_studio.cmd X` and signs in by hand.
- [ ] `flow_status`, then LOG the balance in the ledger. Ask the owner for the cap for this round.

## B. Make the shot list entry (free)
- [ ] Copy the closest entry in `episodes/S01E01/FLOW_QUEUE_V008_ACCOUNT_B.json`.
- [ ] Prompt = English direction (place, time, lens, who is on which side, wardrobe look, emotion, action) + ONE speaker + line(s) in Devanagari (short) + negative line (`no bindi, no tilak, no joined-palm namaste gesture, no text or subtitles, no music score`).
- [ ] Look key matches the scene (college / 26-27 / present). Age stated once.
- [ ] First frame: a gated still. Make it free with Nano Banana (`flow_agent_images` / FRAMES tab), then run `python -X utf8 tools/face_sheet.py` on it; all visible faces must pass. Save as JPEG in `renders/S01E01/frames_vNNN/`.
- [ ] Cultural check of the still (no bindi/tilak/namaste, mole on the right forehead for Samreen).

## C. Generate (costs credits: only with the owner's go)
- [ ] Balance read and logged (before). Cap stated. Batch of at most 5 clips.
- [ ] `python -X utf8 tools/submit_queue_v007.py PROJECT SHOT...` (set `FLOW_MCP_PORT`/`FLOW_MCP_HOME` if not account A) or `flow_generate` with `max_credits` 10, Veo 3.1 - Lite, 16:9, first_frame local file.
- [ ] `flow_wait` / `flow_status` until done. Do not resubmit while a job still shows running.
- [ ] Balance read and logged (after). Difference = clips x 10? If not, note it (failed tiles are refunded).

## D. Download and reconcile ("finished but not downloaded")
- [ ] `flow_status`: jobs failed/timed out? Do not retry yet.
- [ ] `python -X utf8 tools/reconcile_flow.py --port PORT --home HOME` lists orphans (Flow auto-titles) and missing files.
- [ ] Orphans exist: add `--download`. Still missing: `flow_assets` then `flow_download`.
- [ ] Every clip copied to `renders/S01E01/clips/{shot}_{NOSPEECH|HI_r1|HI_r2|EN}_vN.mp4`. Count matches the batch.
- [ ] Locator timeout errors ("getByRole ... Timeout")? STOP, tell the owner (Flow UI changed; `flow-mcp/src/flow.ts` needs a patch, then `npm run build` and restart that Studio).

## E. Review each clip (all must pass; log verdict per clip)
- [ ] Watermark untouched.
- [ ] Face: `python -X utf8 tools/face_sheet.py OUT.png CLIP.mp4 LOOK.jpeg` for EVERY visible character; look at the crops (score 0.45 or more, or clearly the same person; not small/dark/turned). Check frames every 0.5 s for drift.
- [ ] Cultural marks absent.
- [ ] Transcript: `flow_transcribe` language `hi` vs the Devanagari line.
- [ ] Who speaks: the intended mouth moves at the speech time.
- [ ] Speed/singing: `python -X utf8 tools/melody_check.py CLIP NWORDS`; real speech start/end from the RMS envelope; under 1.6 words/s or long plateaus = recital, fix per section G.
- [ ] Bleed: `python -X utf8 tools/audio_bleed_check.py CLIP`.
- [ ] Pitch (optional): `tools/voice_measure.py` (Subhan 130-165 Hz, Samreen 230-250, Rehan about 120).
- [ ] Continuity with the neighbouring clips (costume, hair, props, light, screen direction).
- [ ] Verdict APPROVED / FALLBACK (flag) / REJECTED + reason, written to `renders/S01E01/logs/PRODUCTION_LOG_EN.md` and `docs/EP1_CLIP_MANIFEST.md`.
- [ ] Rejected? ONE re-roll with ONE change. Rejected again? failure ladder (AGENTS.md section 6). Never a third blind roll.

## F. Assemble a cut (free)
- [ ] New version name `EP1_vN` (never overwrite). Set `EPVER=vN`.
- [ ] `python -X utf8 tools/analyze_clips.py`, then `build_ep1_v2_picture.py`, then `build_ep1_v2_audio.py` (copy/bump the scripts for a new episode).
- [ ] Cards: trilingual date cards (`tools/cards.py`), English-only on-clip tags (name tags 40 px, `TODAY · NOVEMBER 2026` 32 px).
- [ ] Music: theme only when the character is on screen; song slots per `docs/EP1_SONG_SLOTS.md`; duck -10 dB under speech; fades 2.5 s in / 4.5 s out.
- [ ] Beep (if a swear word): 1 kHz, 60 ms before to 40 ms after the word, verified by spectrum; keep `dialogue_unbeeped.wav`.
- [ ] Loudness about -16 LUFS, true peak -1.0 dBFS or lower: `ffmpeg -i CUT -af ebur128=peak=true -f null -`; record both numbers.
- [ ] Freeze check: only cards and holds of 0.4 s or less.
- [ ] Write `docs/EPx_VN_NOTES.md` (changes, timestamps, loudness, credits, balance) and the cuts list.

## G. Fixing speech speed (no credits)
- [ ] Measure the speech window from RMS energy (not Whisper times).
- [ ] Remove the pause between halves (cut and join audio and picture together).
- [ ] Speed up picture `setpts=PTS/F` and audio `atempo=F` (pitch kept; F 1.17-1.8x seen). Re-run melody_check. The owner confirms by ear.

## H. Switching account (free)
- [ ] Owner: `tools\start_flow_studio.cmd X`, signs in by hand, opens the project, says "switched to account X".
- [ ] `flow_status`, then log the first balance under a new "Account X" ledger section (label only).
- [ ] Characters: copy `config/characters.json` into the account home if missing; recreate the 12 Flow characters from `characters/` (names + voice presets from `docs/ACCOUNT_B_SWITCH_GUIDE.md`).
- [ ] Re-use local first frames. Continue at the next un-made shot.

## J. New episode gates (Ep2 onward)
- [ ] J1 Outline: one-page shot outline from `docs/STORY/` (read only), 5-6 min. STOP: owner approves.
- [ ] J2 Storyboard + animatic: free stills (geometry rule for new looks, face gate, culture check) cut to timing/music; skipped shots deleted; one-line MOVEMENT note each. STOP: owner approves.
- [ ] J3 Shot list + budget: JSON with `still_prompt`, `movement` (exactly one), `performance`, Devanagari line, still file, model per shot (Lite; fights/falls/crowds ask and test once on Fast), estimate, cap, account. STOP: owner sets the cap.
- [ ] J4 ONE test clip through checklists C, D, E. Report. Continue only if it passes.
- [ ] J5 Batches (C, D, E each time), failure ladder (re-roll once, cut-away B-roll, single speaker + reaction, held still).
- [ ] J6 Cut v001 (F): trim 0.3-0.5 s at both ends of each clip, cut on emotion not beat, vary cut length, logic check every cut, "what can go?" pass, nothing after the emotional ending, 3+ music pieces with one needle drop, one grade on the whole timeline, same aspect ratio; watch once for logic, once muted, once on a phone.
- [ ] J7 Docs (I) and report. Never lock or overwrite.

## I. Session end
- [ ] Ledger has before/after for every batch.
- [ ] `PROGRESS.md`, `CHANGELOG.md` and episode notes updated.
- [ ] Nothing in `renders/S01E01/FINAL/` touched. `git status` shows no secrets; commit and push.
