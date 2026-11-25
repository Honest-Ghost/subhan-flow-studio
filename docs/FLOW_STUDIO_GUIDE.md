# Flow Studio (localhost:8787) - where things are

Open `http://127.0.0.1:8787` (account A). Account B uses `http://127.0.0.1:8788` after `tools\start_flow_account_B.cmd`.
On 2026-11-18 the Studio defaults were set to this project (backup of the original: `C:\Users\Irfan\flow-mcp\studio\index.html.bak_before_subhan_defaults`):
project folder `S01E01_ep1` (was "MyFilm"), model `Veo 3.1 - Lite` (10 credits, was Omni), browser tab title "Flow Studio - SUBHAN: THE GHOST RETURNS". Refresh the page (Ctrl+F5) once to see them.

| Tab | What to click it for |
|---|---|
| CAST | the 12 saved Flow characters (SUBHAN_COLLEGE, SUBHAN_26, SAMREEN_COLLEGE_*, SAMREEN_27, REHAN_PAST, REHAN, AMMI, SHERA, SIDDIQUI ...) and their voices |
| FRAMES | still images (the gated first frames); local copies live in `renders/S01E01/frames_v001|v002|v011` |
| SHOTS | video clips; the MONITOR on the right shows every job (running / failed / done) and the credit estimate at the bottom |
| LIBRARY | what exists inside Flow itself (use it for the duplicate audit; nothing is deleted without being listed first) |
| VOICE / RESTYLE / CUT / CAPTIONS | narration, edit a clip, assemble film, captions (not used for Ep1 yet) |

Nothing is stored only in Flow: every finished clip is copied to `renders/S01E01/clips/` and listed in `renders/S01E01/EP1_SEQUENCE_CHECK.md`.
Rule: nothing is generated from the Studio without Claude logging the credit balance before and after (`docs/FLOW_ACCOUNT_LEDGER.md`).

## Clip length (user 2026-11-19)
Veo 3.1 Lite has NO duration picker in Flow (only aspect 16:9/9:16, model, x1-x4 variants; "Generating will use 10 credits"; chip "Video 720p 8s"): every clip is exactly 8 s. Duration text in the prompt cannot change that. From the next generation on, every prompt gets a timing plan (action and line done by about 6.5 s, then a held settled frame, opening matches the first frame) so the end can be trimmed cleanly. x2-x4 multiply the cost.

## Tools changelog 2026-11-20
- flow-mcp (C:\Users\Irfan\flow-mcp): Flow replaced the composer "Agent" text button with an icon button labelled "Flow Agent", so jobs failed with "locator.getAttribute: Timeout ... getByRole(button, name Agent)". Patched src/flow.ts lines 800 and 1334 and dist/flow.js lines 784 and 1305: the button matcher is now /^(Flow )?Agent$/ instead of name "Agent" exact. Backups: C:\Users\Irfan\flow-mcp\_backup_20261120\flow.ts.bak and flow.js.bak. Account B Studio (8788) restarted with FLOW_MCP_HOME=C:\Users\Irfan\.flow-mcp-B FLOW_MCP_PORT=8788 FLOW_MCP_CDP_PORT=9334; the logged-in Chrome (own profile) stayed open, no re-login needed. Account A Studio (8787) untouched (restart it to load the patch).
