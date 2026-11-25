# Account B plan (prepared 2026-11-18; no emails or passwords in this file)

**Goal:** run account B in parallel with account A. Never mix the two queues or Chrome profiles.

| | Account A | Account B |
|---|---|---|
| Studio / queue | `node C:\Users\Irfan\flow-mcp\dist\studio.js` (port 8787), already running | `tools\start_flow_account_B.cmd` (port 8788, CDP 9334, home `C:\Users\Irfan\.flow-mcp-B`) |
| Chrome profile | `C:\Users\Irfan\.flow-mcp\chrome-profile` | `C:\Users\Irfan\.flow-mcp-B\chrome-profile` |
| Scripts | default | set `FLOW_MCP_PORT=8788` and `FLOW_MCP_HOME=C:\Users\Irfan\.flow-mcp-B` before `tools/submit_v004.py` |
| Clip split | SC01–SC06 (cold open, lab, canteen, rassi, padosi, monitor) | SC07–SC11 (ring, parapet, rishta pakka, breakup, ledge) |

## Checklist when the user has signed in to B and opened the project
1. Check B is up: `http://127.0.0.1:8788` answers; Flow window shows the project "Subhan: The Ghost Return" with the left menu.
2. Create the characters from the approved PNGs (free), same names as on A: SUBHAN_COLLEGE (`characters/college/CHAR_SUBHAN_COLLEGE_REF_V001_PICK.png`), SAMREEN_COLLEGE (`..._SAMREEN_COLLEGE_REF_V001_PICK.png`), REHAN (`characters/rehan/CHAR_REHAN_PRESENT_REF_V001.png`), REHAN_PAST (`..._PAST_REF_V001.png`), AMMI, SHERA, SIDDIQUI (`characters/support/`), plus the look characters from `characters/looks/CAND_*` (SUBHAN_26 = v2, SAMREEN_27 = v1).
3. Voices per `docs/bible/VOICE_LOCK_V2.md` §2b (Subhan Achird, Samreen Despina, Rehan Algenib, Ammi Callirrhoe, Shera Alnilam, Siddiqui Aoede; age text per variant); set via the character page picker. The Flow window for B listens on CDP 9334.
4. Ledger entry labelled "Account B" in `docs/FLOW_ACCOUNT_LEDGER.md`.
5. Submit B's clips: stills are local files from `renders/S01E01/frames_v00*` and the Agent-mode batches (they work on either account). `python tools/submit_v004.py S01E01_epB_batch01 7A 7C ...`
6. Review exactly as on A (SFace ≥0.45 mid-frame + contact sheet + transcript); one re-roll, then fallback still + push-in, flagged for the user.
