# ACCOUNT B: full switch guide (copies only; no emails or passwords)

Goal: move to another Flow account **without losing character consistency**. Faces, voices and the lock text are recreated from the same reference images, so Subhan, Samreen, Rehan, Ammi, Shera and Siddiqui look and sound the same on account B as on account A.
Account A is left at **38 credits** (floor ~10). Nothing is generated until the user says "switched to account B" AND Claude has logged the first balance.

## Part 1: what the USER does (about 3 minutes)
1. Double-click `D:\Subhan The Ghost Returns\SUBHAN_CLAUDE_CODE_STARTER\tools\start_flow_account_B.cmd`. A console window opens (keep it open: it is account B's queue) and a NEW Chrome window opens (own profile). Account A's Studio on port 8787 is not touched.
2. In that new Chrome window sign in to the second Google AI Pro account.
3. Create (or open) the Flow project **Subhan: The Ghost Return** and leave it open, left menu visible.
4. Open `http://127.0.0.1:8788` once: the green "Ready" badge and the credit number (about 1000 expected) show it works.
5. Tell Claude in chat: **"switched to account B"**.

## Part 2: what CLAUDE does (in this order; steps 1-5 cost 0 credits)
1. **Check the connection.** `set FLOW_MCP_PORT=8788` and `FLOW_MCP_HOME=C:\Users\Irfan\.flow-mcp-B`, then `flow_status` (or read the Studio badge). Log the exact balance in `docs\FLOW_ACCOUNT_LEDGER.md` under "Account B" (label only, no email).
2. **Install the lock text.** Copy `ACCOUNT_B_PACK\flow-mcp\characters.json` to `C:\Users\Irfan\.flow-mcp-B\characters.json` (same text as account A: it holds the exact face/costume wording per look).
3. **Create the 12 Flow characters** from the reference images in `ACCOUNT_B_PACK\characters\` (spec: `B_CHARACTERS.json`). Names and images must match exactly:

| Flow character | Reference image | Voice preset | Saved voice name |
|---|---|---|---|
| SUBHAN_COLLEGE | CHAR_SUBHAN_COLLEGE_REF_V001_PICK.png | Achird | SUBHAN Achird college |
| SUBHAN_COLLEGE_PLAID | CAND_SUBHAN_COLLEGE_PLAID_v1.jpeg | Achird | SUBHAN Achird college |
| SUBHAN_26 | CAND_SUBHAN_26_v2.jpeg | Achird | SUBHAN Achird adult |
| SAMREEN_COLLEGE | CHAR_SAMREEN_COLLEGE_REF_V001_PICK.png | Despina | SAMREEN Despina college |
| SAMREEN_COLLEGE_LOOSE | CAND_SAMREEN_COLLEGE_LOOSE_v1.jpeg | Despina | SAMREEN Despina college |
| SAMREEN_COLLEGE_TRACK | CAND_SAMREEN_COLLEGE_TRACK_v1.jpeg | Despina | SAMREEN Despina college |
| SAMREEN_27 | CAND_SAMREEN_27_v1.jpeg | Despina | SAMREEN Despina adult |
| REHAN_PAST | CHAR_REHAN_PAST_REF_V001.png | Algenib | REHAN Algenib past |
| REHAN | CHAR_REHAN_PRESENT_REF_V001.png | Algenib | REHAN Algenib present |
| AMMI | CHAR_AMMI_REF_V001.png | Callirrhoe | AMMI Callirrhoe |
| SHERA | CHAR_SHERA_REF_V001.png | Alnilam | SHERA Alnilam |
| SIDDIQUI | CHAR_SIDDIQUI_REF_V001.png | Aoede | SIDDIQUI Aoede |

4. **Set the voice presets.** Same person = same preset on every look (age/variant goes into "Customise performance", wording in `docs_and_episode\VOICE_LOCK_V2.md` section 2b). The spoken language is natural colloquial Delhi Hindi. A first-frame clip cannot carry a character voice, so Flow decides the voice from the prompt text; this is why every Hindi line is checked by transcript and pitch.
5. **Upload the first frames.** First frames are local files (`ACCOUNT_B_PACK\stills\`), so they work on any account. The submit script uploads each still itself. Use the JPEGs (the 5A PNG timed out twice on account A).
6. **Submit in priority order** (queue file `docs_and_episode\FLOW_QUEUE_V008_ACCOUNT_B.md`, machine copy `B_QUEUE.json`; **every dialogue line is in Devanagari inside the prompt, all instructions in English**):
   ```
   set FLOW_MCP_PORT=8788
   set FLOW_MCP_HOME=C:\Users\Irfan\.flow-mcp-B
   python -X utf8 tools\submit_queue_v007.py S01E01_epB_batch01 5A 8A 7E1 9C
   ```
   Order: priority 1 = still-only shots into clips (5A 8A 4A done or tried on account A; then 7E1 9C 3D 10I), priority 2 = the 9 English-speech clips redone in Hindi (4F1 4G 5C3 5F 5G2 5I3 5J2 6D 7C; no dubbing), priority 3 = fixes (5C2 Ammi spoke Samreen's line, 4E Samreen face). Total about 200 credits. 11A is on hold until the user picks the 11B fix. Submit in small batches; log the balance before and after each batch.
7. **Review every clip before it counts** (this is what protects consistency):
   - **Face gate for EVERY visible character**, not just the speaker: `python -X utf8 tools\face_sheet.py OUT.png CLIP.mp4 LOOK.jpeg` against the locked look (SFace score is a hint; judge the side-by-side crops by eye; below 0.45 or a small/dark/turned face is a FAIL).
   - **Hindi transcript check**: `flow_transcribe` with `language "hi"`, compare with the intended Devanagari line (minor spelling differences are fine; wrong or repeated words are not).
   - **Pitch check**: `tools\voice_measure.py` (Subhan ~130-165 Hz, Samreen ~230-250, Rehan ~120).
   - **One re-roll maximum** per shot, then a framing that hides the face, or the gated still + push-in; every fallback is flagged for the user.
   - Policy block ("could not generate" for sensitive content): do NOT reword around it; use a genuinely different shot.
8. **Save and log.** Copy each approved clip to `renders\S01E01\clips\` using the naming `{shot}_{NOSPEECH|HI_r1|HI_r2|EN}_vN.mp4`, append the verdict to `renders\S01E01\logs\PRODUCTION_LOG_EN.md`, the credit balance to `docs\FLOW_ACCOUNT_LEDGER.md`, then rebuild `FINAL_FOR_REVIEW` (`python -X utf8 tools\build_ep1_sequence.py`).
9. **Stop and report at about 60 credits left on account B**, or when the Priority 1-2 list is done.

## Rules in force (copied from CLAUDE.md)
- `docs\STORY` is the only story source; a scene changes only on explicit user instruction.
- Episodes are 5-6 minutes. No superhero names on screen. Samreen never "arrives from home" in the finale.
- First frames only from gated stills; no bulk generation; no spending beyond what the user approved; no tampering with watermarks.
- Nothing exists only in Flow: every approved clip is copied into the project folder.

## What is in this pack
| Folder / file | Content |
|---|---|
| `characters\` | the 12 reference images (the faces) |
| `stills\` | gated first frames for every queued shot (JPEG/PNG) |
| `B_CHARACTERS.json` | the 12 characters with voice presets |
| `B_QUEUE.json` | the Devanagari fill queue (same as `docs_and_episode\FLOW_QUEUE_V008_ACCOUNT_B.json`); `B_QUEUE_OLD_V001.json` is the superseded first queue |
| `flow-mcp\characters.json` | the lock text per look (install into account B's home folder) |
| `docs_and_episode\` | CLAUDE.md, the story (`STORY\`), voice lock, ledger, Ep1 gap plan, Studio guide, shot lists |
| `tools\` | the scripts used for submitting and checking |
| `FINISHED_CLIPS_INDEX.json` | list of finished clips in the project (they stay on this PC; nothing needs re-uploading) |
