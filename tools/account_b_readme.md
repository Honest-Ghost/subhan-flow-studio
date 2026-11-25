# ACCOUNT B PACK (copies only; no emails or passwords)

## What the user does (about 3 minutes)
1. Double-click `SUBHAN_CLAUDE_CODE_STARTER\tools\start_flow_account_B.cmd`. A console window opens (keep it open; it is the queue for account B) and a NEW Chrome window opens for account B (own profile, own queue). Account A's Studio on port 8787 is not touched.
2. In that new Chrome window sign in to account B, create the project **Subhan: The Ghost Return** and leave it open with the left menu showing.
3. Tell Claude: "switched to account B".

## What Claude then does (free steps first)
1. Checks `http://127.0.0.1:8788` answers and logs the B balance in `docs/FLOW_ACCOUNT_LEDGER.md` (label "Account B", no email).
2. Creates the 12 Flow characters from `characters/` (spec in `B_CHARACTERS.json`, free) and sets the voices.
3. Installs the character lock text: copy `flow-mcp/characters.json` to `C:\Users\Irfan\.flow-mcp-B\characters.json` (B's home folder), same text as account A.
4. Submits `B_QUEUE.json` in tier order using the local first frames in `stills/` (first frames are local files, so they work on any account):
   `set FLOW_MCP_PORT=8788` / `set FLOW_MCP_HOME=C:\Users\Irfan\.flow-mcp-B` / `set V006=1` then `python tools/submit_v004.py S01E01_epB_batch01 7E1 7E2 8H 8K1`
5. Reviews every clip: Hindi transcript (language hi), pitch band, side-by-side face crops of EVERY visible character against the locked look (`tools/face_sheet.py`), one re-roll at most, then fallback; logs credits before and after each batch.

## Voice presets (same person = same voice on every look)
| Person | Flow preset | Saved voice name |
|---|---|---|
| Subhan (college and adult) | Achird | SUBHAN Achird (college / adult) |
| Samreen (all looks) | Despina | SAMREEN Despina (college / adult) |
| Rehan (past and present) | Algenib | REHAN Algenib (past / present) |
| Ammi | Callirrhoe | AMMI Callirrhoe |
| Shera | Alnilam | SHERA Alnilam |
| Mrs. Siddiqui | Aoede | SIDDIQUI Aoede |
The age/variant text goes into "Customise performance" (see `docs_and_episode/VOICE_LOCK_V2.md`, section 2b); the language is now natural colloquial Delhi Hindi.

## Priority of the remaining clips (`B_QUEUE.json`)
Tier 1 (story-critical): 7E1, 7E2 (Waada), 8H (re-roll with the new still), 8K1 (re-roll or fallback). Tier 2 (close-up redos in Hindi): 2E1, 2E2, 2F, 2G, 5B1, 5J2. Tier 3 (fallbacks that can become clips): 1E, 4A, 8L, 9C, 10G. Cost: 10 credits per clip on Veo 3.1 Lite.

## Rules in force
First frames only from gated stills; every visible character's face checked by eye; Devanagari lines in prompts, English instructions; no rewording past a policy block; stop and report at about 60 credits left; nothing exists only in Flow (finished clips are in `renders/S01E01/`).
