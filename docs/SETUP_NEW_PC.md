# Set up Flow Studio and the SUBHAN pipeline on another PC (Windows)

No credentials are in this repo. You sign in to Google yourself.

## 1. Install
| Need | Version | Check |
|---|---|---|
| Git | any recent | `git --version` |
| Node.js | 20+ (tested 24) | `node --version` |
| Google Chrome | current | Studio opens its own Chrome window with its own profile |
| ffmpeg (full build, on PATH) | 6+ (tested 9) | `ffmpeg -version` |
| Python | 3.11-3.13 recommended. 3.14 runs these scripts but has no wheels for `praat-parselmouth` / `pyworld`, so pitch flattening needs 3.11-3.13 | `python --version` |
| Claude Code (or another agent) | current | `claude --version` |

You need a Google AI Pro account with Flow access (up to 4: A-D). No NVIDIA GPU is needed.

## 2. Get the code
```powershell
git clone https://github.com/artechminds/subhan-flow-studio.git
cd subhan-flow-studio
```
The repo is private: sign in with `gh auth login` as `artechminds` or a collaborator.

## 3. Python packages and models
```powershell
python -m pip install -r requirements.txt
powershell -File tools\fetch_face_models.ps1
```
Face models (OpenCV Zoo YuNet + SFace, about 39 MB) are downloaded, not stored in git. SHA-256 values are in `docs/ASSET_MANIFEST.md`.

## 4. Build and start Flow Studio (per account)
```powershell
tools\start_flow_studio.cmd A
```
The first run does `npm install` and `npm run build` in `flow-mcp\`. Accounts: A = http://127.0.0.1:8787, B = 8788, C = 8789, D = 8790. Each has its own folder `%USERPROFILE%\.flow-mcp[-X]` (token, Chrome profile, downloads). Those folders are private and never committed. The script copies `config\characters.json` (the per-look lock text) there if missing.

## 5. Sign in to each Flow account (by hand)
1. The Studio opens a new Chrome window. In THAT window sign in to the Google AI Pro account for that letter.
2. Open Flow (https://labs.google/fx/tools/flow), create or open the project **Subhan: The Ghost Return**, and leave it open with the left menu visible.
3. Open the Studio page (ports above): a green Ready badge and the credit number appear.
4. For the next account run `tools\start_flow_studio.cmd B` (separate window, separate port). Never share a profile between accounts.
5. Signed out later? Sign in again in that same window. Do not automate it.
6. Create the 12 Flow characters on each new account (names, images and voice presets in `docs/ACCOUNT_B_SWITCH_GUIDE.md`; free).

## 6. Connect Flow to Claude Code (MCP)
Add flow-mcp to your agent's MCP config. Do NOT commit that file (`.mcp.json` is git-ignored). For Claude Code, from the repo folder:
```powershell
claude mcp add flow -- node "$PWD\flow-mcp\dist\index.js"
```
For accounts B/C/D add another server with env vars `FLOW_MCP_PORT`, `FLOW_MCP_CDP_PORT`, `FLOW_MCP_HOME` (table in `AGENTS.md` section 11). Restart the agent, then run `flow_status`.
Agents without MCP (Antigravity etc.) can use the HTTP client `tools/flowb.py` (`python -X utf8 tools/flowb.py status`) and `tools/submit_queue_v007.py`, against the running Studio.

## 7. Media that is not in git
The final cut, clips, songs, voice samples and gated first-frame stills are not in git. On the original PC run `powershell -File tools\make_media_bundle.ps1`, copy the zip across and unzip it in the repo root. Songs are commercial/cover tracks (private edit only): get them from the owner.

## 8. Smoke test (free)
```powershell
python -X utf8 tools\flowb.py status
```
Then open the repo with the agent, tell it to read `AGENTS.md` and run checklist A in `docs/WORKFLOW_CHECKLISTS.md`.

## Known issues
- Flow UI changes break the driver (`flow-mcp/src/flow.ts`). Local patches: `flow-mcp/LOCAL_PATCHES.diff`; upstream https://github.com/GTAI-1/flow-mcp (base commit 84b548f).
- "Finished but not downloaded": run `tools/reconcile_flow.py` after every batch.
- Older one-off scripts (`build_account_b_kit.py`, `submit_frames_v004.py`, `submit_v004.py`, `_run_vNN.sh`) still mention `C:\Users\Irfan\...` paths from the original PC. The scripts of the current workflow (`flowb.py`, `reconcile_flow.py`, the start script) are portable.
