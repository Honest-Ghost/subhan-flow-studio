# Tools installed (log)
- 2026-11-25: owner approved installing project tooling.
  - `pip install praat-parselmouth==0.4.5`: FAILED (no wheel for Python 3.14.6; source build failed). Nothing installed.
  - `pip install --only-binary=:all: praat-parselmouth==0.4.6`: no matching distribution for this Python.
  - `pip install --only-binary=:all: pyworld`: no matching distribution for this Python.
  - Nothing was installed. Pitch flattening needs a Python 3.11-3.13 environment (or a C++ build toolchain). Not installed: installing another Python or a compiler is a bigger system change than the owner's approval covered, so I stopped and am asking.
  - Available and used: ffmpeg (atempo, rubberband), librosa pyin for measurement.

## 2026-12-02 — Flow MCP fork (`Honest-Ghost/flow-mcp-subhan`) & local toolchain
- **Previous install checked:** `C:\Users\Irfan\flow-mcp` (`git remote -v` = `https://github.com/GTAI-1/flow-mcp.git`, base `84b548f` + uncommitted local patch).
- **Fork install active:** `C:\Users\Irfan\flow-mcp-subhan` (`git remote -v` = `https://github.com/Honest-Ghost/flow-mcp-subhan.git`, commit `81a84c0`, upstream `GTAI-1/flow-mcp` `770e001` + Studio defaults; `src/` and `studio/` match vendored `flow-mcp/`). `npm install` and `npm run build` (`tsc`) built cleanly (`dist/index.js`, `dist/studio.js`).
- **MCP configs updated:** `C:\Users\Irfan\.gemini\config\mcp_config.json` and `C:\Users\Irfan\.claude.json` both pointed to `C:\Users\Irfan\flow-mcp-subhan\dist\index.js`.
- **Studio restarted:** `http://127.0.0.1:8787` (`~/.flow-mcp`, CDP `9333`) restarted on `C:\Users\Irfan\flow-mcp-subhan\dist\studio.js`. Verified via `tools/flowb.py status` and `flow_status` (`composer: "Video · 360p · 15s crop_16_9 x1"`). *(Note: Antigravity's current chat session still caches the 20 older tool schemas in `~/.gemini/antigravity/mcp/flow/` until the `flow` MCP server is reloaded, though calls to `127.0.0.1:8787` already execute against `flow-mcp-subhan` via `RemoteCore`.)*
- **Local Python & ffmpeg verified:** Python `3.14.6`, `cv2` `5.0.0`, `PIL` `12.3.0`, `librosa` `1.0.1`, `numpy` `2.5.3`, `scipy` `1.18.1`, `soundfile` `0.14.0`, `ffmpeg` `9.0.2-full_build` on PATH.

### Flow MCP tools exposed by `C:\Users\Irfan\flow-mcp-subhan\dist\index.js` (22 tools, `tools/list` probed 2026-12-02)
`*` = required parameter.

| Tool | Parameters | Description |
|---|---|---|
| `flow_status` | `detailed` (boolean=True) | Check Flow Chrome session (signed in, project open, plan, credits left) and queue; returns prompt playbook. |
| `flow_generate` | `project*` (string), `scenes*` (array) | Queue one clip or image per scene in the open Flow project; checks `max_credits` against Flow's quote before spending. |
| `flow_wait` | `job_ids` (array), `timeout_seconds` (integer=40, min 5, max 900) | Wait for queued jobs or `task_id` (`still_working`) up to ~40 s per call. |
| `flow_cancel` | `job_id*` (string) | Cancel a queued job that has not started yet. |
| `flow_retry` | `job_ids` (array) | Re-queue failed jobs (or missing scenes in a partial image batch) with same settings/filenames. |
| `flow_assets` | `kind` (enum: `image`, `video`, `scene`) | List items in the open Flow project (`asset:<title>`). |
| `flow_download` | `project*` (string), `assets` (array=[]), `quality` (enum: `original`, `upscaled`=original), `collection` (string) | Download existing Flow project media (or collection ZIP) without regenerating; `upscaled` = 1080p video / 2K image (0 credits). |
| `flow_agent_images` | `project*` (string), `scenes*` (array, 1-50), `aspect_ratio` (enum: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`=16:9), `download_quality` (enum: `original`, `upscaled`), `references` (array, max 10 `{name, image}`), `scene_references` (array) | Parallel image batch via Flow Agent mode (0 credits), downloaded as one ZIP collection. |
| `flow_edit` | `project*` (string), `asset*` (string), `prompt*` (string), `acknowledge_cost*` (const `true`), `download_quality` (enum: `original`, `upscaled`) | Video-to-video edit of an existing clip (no pre-quote; ask user first). |
| `flow_continue` | `project*` (string), `from_asset*` (string), `prompt*` (string), `attach` (array, max 3), `aspect_ratio` (enum: `16:9`, `9:16`=16:9), `mode` (enum: `exact`, `likeness`=exact), `acknowledge_cost*` (const `true`), `download_quality` (enum: `original`, `upscaled`), `force` (boolean) | Continue from a clip's final frame via Agent mode (no pre-quote; ask user first). |
| `flow_trash` | `name*` (string) | Move one exact-title item to Flow's Trash (recoverable; confirm with user first). |
| `flow_character` | `name*` (string), `describe` (string, <=1200), `image` (string), `aspect_ratio` (enum: `3:4`, `1:1`, `9:16`, `16:9`, `4:3`), `look` (string), `personality` (string, <=500), `voice` (string) | Create a reusable Flow character (0 credits). |
| `flow_character_edit` | `name*` (string), `change` (string, <=600), `look` (string, <=1500) | Redraw/save an existing character's portrait in place (0 credits). |
| `flow_new_project` | `title` (string) | Create a new empty Google Flow project and open it (0 credits). |
| `flow_characters` | (none) | List reusable characters in the open Flow project. |
| `flow_techniques` | `category` (enum: `camera`, `product`, `transition`, `image`) | List ready-made prompt phrases for `flow_generate`'s `technique`. |
| `flow_narrate` | `project*` (string), `engine` (enum: `kokoro`, `gemini`=kokoro), `text*` (string), `voice` (string), `speed` (number), `style` (string) | Local Kokoro or AI Studio TTS `.m4a` (0 Flow credits). |
| `flow_voices` | (none) | List Kokoro and Google AI Studio voices. |
| `flow_assemble` | `project*` (string), `clips` (array), `music` (string), `music_volume` (number=0.25), `end_hold` (object), `music_curve` (array), `duck_music` (boolean), `clip_volume` (number=1), `voiceover` (string), `voice_lines` (array), `output_name` (string=final), `hold_last_frame` (boolean=True), `trims` (array), `end_card` (object), `inserts` (array), `size` (string), `loudness` (number), `remove_watermark` (boolean), `watermark_margin` (number) | Local ffmpeg join/mix (project policy: NEVER enable `remove_watermark`). |
| `flow_transcribe` | `video*` (string), `language` (string=auto), `words` (boolean=True) | Local `whisper.cpp` transcription with word timestamps (0 credits). |
| `flow_captions` | `video*` (string), `style` (enum: `bold`, `highlight`, `reveal`, `clean`, `boxed`=bold), `position` (anyOf=bottom), `size` (anyOf=medium), `lead` (number), `color` (string), `letters` (enum: `as_said`, `capitals`, `lowercase`), `names` (array), `text` (string), `words` (array), `language` (string=auto), `project` (string) | Local `whisper.cpp` + ffmpeg caption burn-in (0 credits). |
| `flow_presenter` | `project*` (string), `presenter*` (string), `segments*` (array), `corner` (object), `size` (string), `output_name` (string) | Local ffmpeg presenter-over-footage assembly (0 credits). |

#### `flow_generate.scenes[]` item schema
- `prompt*` (string, minLength 1)
- `type` (enum: `video`, `image`, default `video`)
- `model` (string — e.g. `'Omni 1.2 Flash'`, `'Veo 3.1 - Lite'`, `'Nano Banana Pro'`; images default to newest Nano Banana; note `'Omni 1.1 Flash'`, `'Veo 3.1 - Fast'`, `'Veo 3.1 - Quality'` leave Flow on Dec 5)
- `aspect_ratio` (enum: `16:9`, `9:16`, `1:1`, `4:3`, `3:4`; video supports `16:9` and `9:16` only)
- `duration` (integer, min `3`, max `15` — Omni 1.2 Flash slider 3-15 s; Veo 3.1 fixed 8 s)
- `resolution` (enum: `360p`, `720p` — Omni models only)
- `max_credits` (integer, min 0, default 25)
- `variants` (integer, min 1, max 4, default 1)
- `first_frame` (string — absolute image path, `'asset:<title>'`, or finished `.mp4` clip path)
- `first_frame_at` (number, min 0 — second in clip when `first_frame` is a clip)
- `last_frame` (string — image path, `'asset:<title>'`, or `.mp4` path)
- `reference_images` (array of strings, max 3 — Flow composer uses references OR first/last frames on a video scene, never both)
- `download_quality` (enum: `original`, `upscaled`, default `original`)
- `retries` (integer, min 0, max 3, default 1)
- `technique` (string — id from `flow_techniques`)
- `on_screen_text` (boolean — video only)
- `outfit` (string, maxLength 300)
- `reference_previous` (boolean)
- `chain_previous` (boolean)
