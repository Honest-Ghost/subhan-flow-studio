---
name: subhan-episode-workflow
description: Repeat the proven SUBHAN Ep1 production workflow for any episode or fix: shot list to Flow prompt (Devanagari dialogue, English direction, 8 s Veo Lite clips), credit-safe generation and download (including the finished-but-not-downloaded Flow Studio issue), face/speech/singing/bleed checks, audio mix and versioned cuts, date cards, credit ledger and multi-account switching. Use when asked to make, redo, review or assemble episode clips, switch Flow accounts, or set up this pipeline on a new PC.
---

# SUBHAN episode workflow

Follow this skill step by step. The full rules are in `AGENTS.md`; the tick-box lists are in `docs/WORKFLOW_CHECKLISTS.md`. Read both before acting. Never skip a gate. If unsure, stop and ask the owner.

## Hard rules
- Story truth is `docs/STORY/` (read only). Muslim family: no namaste, bindi, tilak. Samreen's mole is on her right forehead.
- Credits cost money: read the balance before and after every batch, log it in `docs/FLOW_ACCOUNT_LEDGER.md`, get the owner's cap first, stop at about 60 left. One re-roll per shot, then change the method.
- Never type or store passwords, cookies or tokens. The owner signs in by hand. Nothing from `~/.flow-mcp*` goes to git.
- Never overwrite an approved file or anything in `renders/S01E01/FINAL/`. New version = new name (`EP1_vN`).
- You cannot hear audio. Use the numeric checks and tell the owner what needs ears.

## Steps
1. **Start (free).** Read `AGENTS.md`, `CLAUDE.md`, the episode in `docs/STORY/`, `PROGRESS.md`, the ledger. Check the Studio for the account is up (`tools\start_flow_studio.cmd A|B|C|D`, ports 8787-8790), run `flow_status`, log the balance, ask for the cap.
2. **Shot list.** Copy the closest entry in `episodes/S01E01/FLOW_QUEUE_V008_ACCOUNT_B.json`. Prompt: English direction (place, time, lens, side of frame, look, emotion, action); ONE speaker; spoken line in Devanagari, short; negative line `no bindi, no tilak, no joined-palm namaste gesture, no text or subtitles, no music score`. Voice presets: Subhan Achird, Samreen Despina, Rehan Algenib, Daadi/Ammi Callirrhoe. Clips are always 8 s (Veo 3.1 Lite, 10 credits); the submit script adds the timing plan (done by 6.5 s, held pose).
3. **First frame.** Free still (Nano Banana), JPEG, face-gated for every visible character (`tools/face_sheet.py`), culture check.
4. **Generate (only with go).** `python -X utf8 tools/submit_queue_v007.py PROJECT SHOT...` or `flow_generate` with `max_credits` 10. Batches of 5 at most. Wait with `flow_wait`.
5. **Download / reconcile.** After EVERY batch run `python -X utf8 tools/reconcile_flow.py --port PORT --home HOME` (add `--download` for orphans: clips Flow finished but the Studio marked failed). Then `flow_assets` / `flow_download`. Save to `renders/S01E01/clips/{shot}_{NOSPEECH|HI_r1|HI_r2|EN}_vN.mp4`. Locator-timeout errors mean Flow changed its page: stop and tell the owner, do not spam retries.
6. **Review gate, every clip.** Watermark untouched; face check for EVERY visible character (crops by eye; score under 0.45 or small/dark/turned = fail; check drift every 0.5 s); cultural marks; Hindi transcript (`flow_transcribe`, language `hi`); who-speaks; speed and singing (`tools/melody_check.py`, energy based; under 1.6 words/s or held-pitch plateaus = recital; Whisper word times are not reliable); bleed (`tools/audio_bleed_check.py`); continuity. Log APPROVED / FALLBACK / REJECTED in `renders/S01E01/logs/PRODUCTION_LOG_EN.md`.
7. **Failure ladder.** re-roll once with one change, then single-speaker close-up plus silent reaction shot, then gated still plus push-in plus line audio (flag it). Policy block: do not reword around it, use a different shot.
8. **Fix speed without credits.** Cut the pause, `atempo` audio and `setpts` picture by the same factor (1.17-1.8x seen), re-measure.
9. **Cut and mix.** New `EP1_vN`, `EPVER=vN`, run `analyze_clips.py`, `build_ep1_v2_picture.py`, `build_ep1_v2_audio.py`. Target about -16 LUFS, true peak -1.0 dBFS or lower, 50-150 ms crossfades, room-tone bed per scene, music ducked -10 dB under speech. Theme music only while that character is on screen. Songs 2.5 s fade-in, 4.5 s fade-out (private edit only). Swear beep: 1 kHz, 60 ms before and 40 ms after the word, spectrum-verified, keep the unbeeped stem. Freeze check: only cards and holds of 0.4 s or less.
10. **Text.** On-clip overlays English only (`TODAY · NOVEMBER 2026`, name tags). Full-screen date cards and the title trilingual English/Hindi/Urdu via `tools/cards.py` (English numerals in English and Hindi, Urdu numerals in the Urdu line).
11. **Switch account.** Owner starts the Studio for that letter and signs in by hand, says "switched to account X". Then `flow_status`, log the balance under a new ledger section, copy `config/characters.json` to that home, recreate the 12 characters from `characters/` with the same names and voices (free), continue from the next unmade shot with the same local first frames.
12. **Finish.** Update the ledger, `PROGRESS.md`, `CHANGELOG.md`, `docs/EPx_VN_NOTES.md`. Commit and push (no secrets: `git status` first).

## Craft rules (from the external workflow review, `docs/EXTERNAL_WORKFLOW_REVIEW.md`; full text AGENTS.md section 14-15)
- New episode gates in order: outline approval -> storyboard + animatic (stills cut to timing/music) -> shot list + credit budget -> ONE test clip -> small batches -> cut v001 -> docs. STOP for the owner at each of the first three gates.
- Clip prompt = the exact approved still prompt + `MOVEMENT:` (exactly ONE camera move: push in tension, pull back isolation, handheld chaos, locked off dread, lateral track walk-and-talk, orbit peak) + `PERFORMANCE:` + Devanagari line + timing plan. Never rewrite the still prompt. Stills use PICTURE + 3-layer FRAMING + EYELINES.
- Say wanted results positively (mouth closed, looking off-frame left) as well as keeping the mandatory negative line.
- Calm shots on Veo Lite; fights/falls/crowds: ask first and test once on Fast. Put action in the middle of the 8 s; trim 0.3-0.5 s at both ends.
- Lip-sync/speaker fail: cut away (hand, object, listener, wide) before a held still.
- Edit: failing clip = approved still held with slow scale; cut on the emotional moment, not the beat; vary cut length; logic check each cut; "what can go?" pass; nothing after the emotional ending; at least 3 music pieces, one needle drop; one grade over the whole timeline; watch once for logic, once muted, once on a phone.
- New character/look: geometry method (clause per feature, ONE most identifying feature stated twice, age three ways, only approved face in the reference slot, grey background, face gate before use).

## Draft tier (owner decision 2026-12-02; AGENTS.md section 16)
- Default for drafts/tests: `flow_generate` with `model: "Omni 1.2 Flash"`, `resolution: "360p"`, `duration: 15`, `download_quality: "original"`, `max_credits: 20` (15 s at 360p = 20 credits; 10 s = 10). Length is a 3-15 s slider; flow-mcp was patched for it, restart the Flow MCP/Studio first. Omni 1.1 Flash, Veo Fast and Veo Quality are marked "Leaving Dec 5" in Flow.
- Never upscale before approval. After the owner approves a draft: `flow_download` with `quality: "upscaled"` (free 1080p) for that clip only.
- Characters first: sheets and stills are free; follow `docs/CHARACTER_SHEET_PLAN.md`. Craft rules from the reference skill: `docs/DESI_DIRECTOR_LESSONS.md` (Critic pass before generating, identity-lock lines, frame-sheet QA).

## New PC
Follow `docs/SETUP_NEW_PC.md` (Node, Python 3.11-3.13, ffmpeg, `pip install -r requirements.txt`, `tools\fetch_face_models.ps1`, `tools\start_flow_studio.cmd A`, sign in by hand, `claude mcp add flow ...`).
