# PROGRESS — SUBHAN: THE GHOST RETURNS

**Current phase:** **Season 1 Episode 2 ("The Ledge") — Gate 2 Complete (awaiting owner approval of Outline; 0 paid credits spent).** EP1 FINAL (`EP1_v14`, `renders/S01E01/FINAL/`) is locked read-only.
**Last updated:** 2026-12-02 (~12:10 IST, Ep2 Gate 2 Outline)

## 2026-12-02 UPDATE (Ep2 Gate 2 — One-Page Shot Outline)
- **Gate 1 Approved by owner ("go ahead"); 0 paid credits spent (Account A untouched at 870 credits).**
- **Gate 2 Shot Outline written & Critic-audited (`docs/EP02_OUTLINE.md`, v3):** Covered all 24 clips (`docs/STORY/EP02_THE_LEDGE.md` + `EP03_THE_GHOST.md` setups), locked locations/looks, L/C/R geography axis, 4-piece Music Map + 0.7 s Clip 16 needle drop, `"Phiki Chai"` edit-only Clip 3 cue, Ghost rear/shadow rules (suppressing collar ring in Clip 7), and Omni 3–15 s slider tuning (`301 s` raw -> `~4:55` cut, `371 cr` draft pass vs `491 cr` w/ Veo 3.1 Lite dialogue pass). Passed independent hostile Critic re-audit (`6976a9e3`, `APPROVE WITH FIXES` — all 5 fixes applied in v3).
- **STOP — Waiting on owner (Gate 2):** Approve `docs/EP02_OUTLINE.md` + confirm Daadi age (`~70` vs `67`), Clips 12–14/19 small safety blocking/line choices, Clip 10 Hinglish SMS exception, and slider-tuned budget (`371 cr`) before Gate 3 Storyboard + Animatic (free stills). Also ensure Antigravity's `flow` MCP server is reloaded before video gates.

## 2026-12-02 EARLIER (Ep2 Pre-Production & Gate 1)
- **Step 0 & Step 1 complete:** Ordered reads done (`AGENTS.md`, `STORY`, `bible/`, `characters/`, `music/`). Active Studio (`8787`, Account A, `~/.flow-mcp`) switched from `C:\Users\Irfan\flow-mcp` to `Honest-Ghost/flow-mcp-subhan` (`C:\Users\Irfan\flow-mcp-subhan`, built via `npm run build` / `tsc`), MCP config updated in `.gemini/config/mcp_config.json` and `.claude.json` (reload `flow` MCP server in Antigravity before video runs to expose all 22 schemas). `docs/TOOLS_INSTALLED.md` and `docs/FLOW_ACCOUNT_LEDGER.md` updated. Account A balance verified at **870 credits** (pre- and post-Gate 1).
- **Gate 1 Character, Prop, and Location Sheets complete (0 credits spent):** Critic-approved plan (`docs/EP2_SHEET_PLAN.md`) executed via 4 free Nano Banana 2 batches (11 character/costume/prop sheets + 7 location stills = 18 free images; zero paid video credits spent). All visible faces passed `tools/face_gate.py` / `face_score.py` and visual checks (`renders/characters_v2/`, `renders/locations_v2/`, `renders/S01E02/checks/face_gates/`). Appended 9 new Ep2 look keys to `config/characters.json` (mirrored to `~/.flow-mcp/characters.json`).
- **STOP — Waiting on owner (Gate 1):** Review & approve Gate 1 sheets + overview contact sheets, reload Antigravity `flow` MCP server, and confirm `EP02_THE_LEDGE.md` Daadi age typo (`67` vs `EP01_WAADA`/`CHARACTER_BIBLE` `~70`) before starting Gate 2 (24-clip Outline).

## 2026-12-02 EARLIER UPDATE
- Done: desi-director lessons doc, AGENTS.md sections 16-17 (draft tier: Omni 1.2 Flash 360p 15 s = 20 credits, upscale only after approval; flow-mcp patched for the 3-15 s Length slider, untested end to end), skill updated, `docs/CHARACTER_SHEET_PLAN.md` written. **Nothing generated, no credits spent.**
- Waiting on the owner: answers to the 4 questions at the end of the sheet plan, then a go for the free sheet batch.

## CHECKPOINT (2026-11-18 ~10:30 PM IST): account A = 98 credits, queue empty
All finished clips on disk; verdicts in `docs/EP1_CLIP_MANIFEST.md`; account-B pack at `D:\Subhan The Ghost Returns\ACCOUNT_B_PACK\` (stills, characters, Hindi prompts, queue, voice table, characters.json, checklist). Next: the user switches to account B (README in the pack), then tier 1: 7E1, 7E2, 8H (new still ready), 8K1.

## CREDIT CORRECTION (2026-11-18 ~9:35 PM IST)
Account A reads **208** credits (earlier "~390" figures in this file were wrong). 11 Hindi clips queued (-110 expected). Stop at ~60. Remaining shots are covered by KEEP-AND-DUB clips and fallback stills (see docs/EP1_DUBBING_SCRIPT.md, prepared; no voice tool run). Ledger has the exact readings.

## 2026-11-18 evening Round 8: HINDI again
- Language back to Hinglish; Devanagari lines in Flow prompts. `screenplay_v5_hindi_short.md`, `FLOW_SHOTLIST_V006` (22 Hindi clips = 220 credits). Triage in `docs/EP1_DUBBING_TRIAGE.md`. All other clip submissions paused until the 3-clip Hindi proof (Subhan 2E1, Samreen 5C2, Rehan 5F, 30 credits) is judged.
- Finished English clips (5B1, 2D, 2F, 4F1, 4G, 5C3, 5F, 5G2, 5I3, 5J2, 6D, 7C, ...) are kept; dubbing later (voice choice pending).

## 2026-11-18 Round 7: SHORT standard (5–6 min per episode)
- Ep1 re-cut: `screenplay_v4_short.md`, `FLOW_SHOTLIST_V005`: 32 generated clips (16 finished, 16 new = 160 credits + re-rolls), 10 flagged fallbacks, runtime ~5:17. Account A ~390 credits fits it. Account B setup is on hold (user). Queue: 2D, 2F, 2G done; 5B1 running/queued, 5C2, 5G2 queued; 4B cancelled; still batches v009A/B (free) queued.
- Open: 2G needs one re-roll (red bindi on Subhan). Line audio for the fallback shots (no cheap voice source yet; needs a decision).

## 2026-11-18 Round 6: ENGLISH switch, Flow voices, face fix (account A)
- **Language is now "English with a few Hindi words"** (user). Recorded in CLAUDE.md, PROJECT_CONTEXT. Cloned/recorded voices archived (not deleted); Flow preset voices are the dialogue voices. User picks: Samreen=Despina (final), Subhan=Achird, Rehan=Algenib, Ammi=Callirrhoe, Shera=Alnilam. See `docs/bible/VOICE_LOCK_V2.md`.
- `episodes/S01E01/screenplay_v3_english.md` written (v2 untouched). `FLOW_SHOTLIST_V004.json/.md` built by `tools/make_shotlist_v004.py`: 92 clips, 7 approved non-dialogue kept, 13 spoken-Hindi clips to remake in English, 2 face redos (3B, 3F), 70 new. 7A and 8C1 split into two clips.
- Face fix: `characters.json` backed up (`characters.backup_20261118_pre_agefix.json`), lock text now says age is stated once in the scene; new look keys added. Look stills (free) in `C:\Users\Irfan\flow-mcp-out\S01E01_lookrefs_v001\`; face gate tool `tools/face_gate.py`.
- Flow voice assignment: flow-mcp can set a voice only at character creation (`flow_character voice`); the picker needs the Flow window's left menu visible. Status in VOICE_LOCK_V2.md §1.
- Credits: see FLOW_ACCOUNT_LEDGER.md.

## 2026-11-18 Round 3: crisp-cut standard + Lite test (account A, 598 credits left)
- **New standard: every episode is 12–15 min** (user decision). Ep1 crisp cut: `episodes/S01E01/screenplay_v2_crisp.md` (~12:00, with a cut log; `screenplay.md` v0.1 untouched). **APPROVED by the user (2026-11-18).** Ep2–8 crisp cuts not started.
- `episodes/S01E01/FLOW_SHOTLIST_V003.json/.md` (`tools/make_shotlist_v003.py`): 92 clips, 5 of them approved and reused (2D, 2E1, 2E2, 3A1, 3A2), 87 to make. All V002 rules kept. Cost for the 87: Lite 870 (~1,050 with re-rolls) or Fast 1,740 (~2,090).
- College picks LOCKED (user approved). Rehan LOCKED.
- Lite test passed for dialogue (see FACETEST_LOG). Not yet proven for action shots.
- 3A1 voice: the user still needs to listen.
- NOT started: bulk Ep1 generation. Waiting for an explicit go, a model choice (Lite or Fast), an optional Lite action test, and the 3A1 voice check.

## 2026-11-18 Round 2: locks + frames-first test (account A, 608 credits left)
- College refs (picks _3) are Flow characters SUBHAN_COLLEGE / SAMREEN_COLLEGE (my picks; waiting for the user's approval). Rehan is LOCKED from the Runway set (`characters/rehan/`), with Flow characters REHAN / REHAN_PAST. The build is now fit and athletic, not heavy-set.
- `episodes/S01E01/FLOW_SHOTLIST_V002.json/.md` (112 clips, 14m30s raw): one speaker per clip, speaker named by look and screen side, others' lips closed, strong no-text negative, Rehan build updated. Generated by `tools/make_shotlist_v002.py`. V001 is untouched.
- Frames-first test: 5 approved stills in `renders/S01E01/frames_v001/`; 5 approved clips in `renders/S01E01/facetest_v002/`. Verdicts in `renders/S01E01/facetest_v001/FACETEST_LOG.md`. Open item: the user should listen to the 3A1 voice.
- `docs/FLOW_ACCOUNT_LEDGER.md` started (accounts A to D).
- Ep1 cost estimate at Veo Fast: 112 x 20 = 2,240 credits, about 2,700 with re-rolls (about 20%). Account A has 608, so Ep1 needs about 3 accounts' worth. Veo Lite (10 per clip) would be about 1,350, but its quality is untested.
- NOT started: bulk Ep1 generation.

## 2026-11-18 Flow face test v001 (review, nothing approved)
- flow-mcp connected; Flow project 8a108534... open (PRO plan). Credits 788 -> 728 (3 x Veo 3.1 - Fast @ 20).
- Flow characters SUBHAN and SAMREEN created from `characters/clean/*_PRESENT_REF_V001.png`.
- Clips `renders/S01E01/facetest_v001/2D_v001.mp4`, `2E_v001.mp4`, `3A_v001.mp4`; review in `FACETEST_LOG.md` there. 2D was contaminated by a stale Samreen description.
- Edited `C:\Users\Irfan\.flow-mcp\characters.json` (flow-mcp's per-character text appended to every prompt): replaced stale `samreen`, added `subhan`. Backup: `C:\Users\Irfan\.flow-mcp\characters.backup_20261118.json`.
- Finding: hair, silhouette and costume follow; Subhan keeps his present-day moustache and Samreen's mole drifts. Next: college-age reference stills (free), user picks one, then rebuild Flow characters. College stills were made later in round 2 (see above).

## Done
- `docs/bible/` v0.1: CHARACTER_BIBLE, COSTUME_BIBLE, VOICE_BIBLE, LOCATION_BIBLE, CONTINUITY_LEDGER, README. New name decisions: Rehan Mirza, Sher Singh Rawat (Shera), Bhupinder Arora (Bunty), ACP Kavita Rathore. Fixed finale clock: police now 3:05 AM (Juhi leaves early, Ep7 SC01) instead of 3:55.
- `episodes/S01E02`–`S01E06/screenplay.md` v0.1 (targets 25–27 min each; Ep6 draft estimated ~29, over target; Ep2–5 not yet timed by read-through). Continuity pass run across all 8 (no superhero names, no 'arrived from home' phrasing, ring/pin/SIM-camera chains traced, Ep4 whisper locked to "Machine ki doctor").
- `docs/CHARACTER_REFERENCES.md`: identity locks from `characters/Subhan.png` and `characters/Samreen.png`; Ep1/3/5 and treatment appearance lines updated to match.
- Read `docs/PROJECT_CONTEXT.md` in full (md5 dd1f6bf9…, identical to project-files copy).
- Read-only tool inventory (see `docs/STORY_AUDIT_S1.md` §F). No generations, no credits spent.
- `docs/STORY_AUDIT_S1.md` v0.1: 28 logic/continuity issues, knowledge-state, IP options, feasibility.
- `docs/ASSET_MANIFEST.md`: two licensed remix music tracks extracted to `assets/music/` (user-stated reuse rights; licence doc to file before release).
- `docs/FIGHT_REFERENCE_REVIEW.md`: review of the user's 4 reference clips (film excerpts; reference-only, never fed to generators, music not usable); original score brief; Ep7 boots made real.
- `episodes/S01E07/screenplay.md` v0.1 (~31.5 min draft, trim target 27) and `episodes/S01E08/screenplay.md` v0.1 (~36 min draft, trim target 33): mandatory finale order checked, continuity ledgers, music cues.
- `episodes/S01E01/screenplay.md` v0.1 (approved): 11 scenes, ~25 min, plants table, knowledge-state.
- `docs/SEASON_1_TREATMENT.md` v0.1 (approved): 8 episodes, scene-by-scene, Hinglish dialogue anchors, 20-rule continuity table.
- `docs/SEASON_1_DEVELOPMENT_PLAN.md` v0.1: timeline, cast, 8-episode architecture, five set-piece beat sheets, yard map, phase gates.

## Blocking decisions (user)
1. ~~IP path~~ DECIDED 2026-11-17 (user): **no superhero codenames on screen**. Characters are only ever named Subhan, Samreen and Rehan. All beats and costume roles stay (cowled vigilante suit, breathing-mask powerhouse, agile masked catsuit). Compound name: KAALKOOT. Costume designs to avoid DC-distinctive marks (bat ears/emblem, Bane's mask design, cat-ear goggles).
2. ~~Runtime target~~ and ~~Rehan handling~~ DECIDED (see defaults below).

## Open checks (user)
- Load `characters/clean/` refs into Google Flow and run lock tests T1–T6 (`docs/FLOW_CHARACTER_LOCK.md`); manual, no Flow connector.
- Runtime trims: Ep6 ~29/26, Ep7 ~31.5/27, Ep8 ~36/33.

## Tooling blockers before pipeline test
- Google Flow custom MCP not visible from the cloud thread.
- ElevenLabs free quota exhausted until 16 Dec 2026.
- Runway free plan: images only.

## Next task
After Flow lock tests: Phase D storyboards (Phase C bibles done v0.1) (character, costume, voice, location incl. yard, ledgers).

## Defaults adopted on approval (2026-11-17)
- Compound name KAALKOOT. Runtime 20–28 min (Ep8 ≤35). Rehan's sexuality: one wordless humanising moment (Ep6 SC06).

## 2026-11-18
- All three lead voices approved (Subhan option A, Samreen Veena vinaya, Rehan user ref). VOICE_BIBLE §6.4–6.6.
- Ep7 entrance + opening fight temp mix V001 and hit map in `assets/audio/fight/`; M7.1 in-point set; Ep7 SC06 revised to end on the first-fist slam at 0:36.
- Old fight reference folder deleted from the PC (user choice). Next: user review of the fight mix; Phase D storyboards can now time SC06–SC08 to the hit map.
- Fight pipeline decided (user, 18 Nov): Veo clips carry all SFX; clean cue `MUSIC_M7_1_FIGHT_EDIT_V001.wav` laid over the merged clips, cut to `FIGHT_EP7_BEAT_CUT_MAP_V001.md`. Next: Phase D storyboards for Ep7 SC06–SC09 shot by shot from the cut map.

## RESUME POINT — Ep1 production (updated afternoon, 2026-11-18)
- Account A has **398** credits (flow_status). Lite for everything.
- Approved clips (22): 1A 1B 1C 1E 1F 2D 2E1 2E2 2F 2G 3A1 3A2 3B 3F 4B 4C 4D 4E 4F1 4F2 4G 5B1. 1D was REJECTED by the user (voice and acting). Log: `renders/S01E01/PRODUCTION_LOG.md`.
- **BLOCKED on review:** `renders/S01E01/FACE_AUDIT_V001.md`. Drift comes from stills whose look differs from the reference.
  - Proposed: per-look face refs, one age per prompt, a face gate, and re-do 7 clips (70 credits).
  - Hold Samreen and Subhan face and dialogue clips until approved.
- **Hindi:** the shotlist now has `dialogue_roman` and `dialogue_devanagari`. Post re-voice plan: `tools/voice/revoice_ep1.py` (not run). Devanagari-prompt test on 5C2: see the production log.
- Pending:
  - The 1D retake (user allowed up to 2; use natural spelling plus an acting line).
  - 5A clip (no faces).
  - Stills 5H2–7F and 8A–8L, SC09–SC11 (lost in the restart). Re-queue with `tools/make_frame_batch.py`; first frames must be local files.
- Dropped: 4A. Flagged: 3D (use the still). Weak delivery: 4B, 2E2, 3A1 (fixed by the re-voice).
- After a restart: run `flow_assets`, then `flow_download`.

## 2026-11-18 Round 4 (stopped at usage limit)
- Ep1 production started on the free part only. Supporting-cast reference sheets made (0 credits) and saved to `characters/support/` (SUBHAN_NOIDA, SAMREEN_PRE, AMMI, SHERA, SIDDIQUI). **Not yet reviewed.**
- `tools/make_frame_prompts_v003.py` → `episodes/S01E01/FRAME_PLAN_V003.json`: the frame prompt and reference list for all 87 frames still to make.
- Next: review the support refs → make first frames scene by scene into `renders/S01E01/frames_v002/` → animate only after the user's direct go (Lite or Fast, action test, 3A1 voice).

## 2026-11-18 (late) Ep1 bridging batch
- New clips 5I1, 7E2, 8C1, 8L, 10G generated, reviewed (see renders/S01E01/logs/PRODUCTION_LOG_EN.md). 5A and 8A still stills (failed at Flow, not charged); retry needs coordinator go (10 credits each, est. balance ~38, floor 10).
- FINAL_FOR_REVIEW rebuilt (53 items) + EP1_SEQUENCE_CHECK.md.
- Open: Flow duplicate listing/Bin move, dub script paths, account B on hold.

## 2026-11-19 audit session (user approved all 8 episode stories; NO new generation; 38 credits on account A)
- Ep1 cross-check vs docs/STORY/EP01_WAADA.md: docs/EP1_GAPS_AND_FILL_PLAN.md (gaps 5A, 8A, 7E1, 9C, 4A, 10I, 3D; cost 40 minimum).
- Devanagari fill queue for account B: episodes/S01E01/FLOW_QUEUE_V007_ACCOUNT_B.json/.md (tools/make_queue_v007.py, tools/submit_queue_v007.py). 5A/8A retries on account A failed (not charged).
- Trash sweep: 11 superseded clips + 1 duplicate moved to renders/S01E01/Trash (logged in docs/TRASH_LOG.md).
- Flow Studio defaults set to this project (docs/FLOW_STUDIO_GUIDE.md); Flow library audit: docs/FLOW_LIBRARY_AUDIT_A.md.
- ACCOUNT_B_PACK refreshed with a full step-by-step README, new stills and queue.

## 2026-11-19 EP1 release cut v1
- renders/S01E01/EP1_CUT/EP1_v1.mp4 (7.12 min, 1280x720, -16 LUFS) + EP1_v1_cuts_list.md; built by tools/build_ep1_cut.py (re-run after any clip change). Director review: docs/EP1_DIRECTOR_REVIEW_FINAL.md. No blocking gaps; optional re-rolls listed there. Account B 317 credits; A about 18.

## 2026-11-19 EP1 v2 (re-edit after the user rejected v1)
- renders/S01E01/EP1_CUT/EP1_v2.mp4 (6.80 min, -15.9 LUFS, TP -0.4 dBFS) + EP1_v2_cuts_list.md + stems/ (dialogue, ambience, foley_fx, music). Tools: analyze_clips.py, build_ep1_v2_picture.py, build_ep1_v2_audio.py (run in that order). Diagnosis: docs/EP1_EDIT_DIAGNOSIS.md. Pickup-shot list (7 clips, 70 credits, B has 317) awaits approval; time-card wording awaits the user.

## 2026-11-20 EP1 v3
- renders/S01E01/EP1_CUT/EP1_v3.mp4 (7.60 min, -16.1 LUFS, TP -1.2): 7 pickups + hands-only insert. 5J1 (Subhan "Accha aadmi hai") still missing: Flow replaced the Agent button with an icon, patch flow-mcp (docs/EP1_V3_NOTES.md). B balance 277 after refunds.

## 2026-11-20 EP1_v3b
- 5J1 passed and inserted (5I3 -> 5J2). SAD1/SAD2 breakup walks (Subhan, silent, slowed 2x with minterpolate) inserted after 10I; song slot ~31 s kept clean.
- `renders/S01E01/EP1_CUT/EP1_v3b.mp4`, 493.1 s (8.2 min), -16.1 LUFS, true peak -1.5 dBFS (unlimited copy in `_v3b/`). v2/v3 kept. Cuts list: `EP1_v3b_cuts_list.md`.
- Credits: 5J1 -10, SAD1 -10, SAD2 -10 (30 total this stretch). Build: `EPVER=v3b` for build_ep1_v2_picture/audio.

## 2026-11-20 EP1_v4 (no stills)
- `EP1_CUT/EP1_v4.mp4`, 482.9 s (8.05 min), -16.1 LUFS, true peak -1.4 dBFS. 7C0/9C5a/9C5b now slowed real footage (`clips/*_MOTION.mp4`); 1F end trimmed; LEAD/TAIL holds 0.3 s. Freeze check: only cards plus four 0.3 s holds and one 0.6 s pre-title hold remain.

## 2026-11-24 EP1_v5 / v5b
- v5 (items 1-3,5-9) and v5b (rooftop 8G2/8H0/8K1R, slow-walk SAD6-8). `EP1_CUT/EP1_v5b.mp4` 496.0 s (8.27 min), -16.1 LUFS, -1.3 dBFS; unlimited copies in `_v5/`, `_v5b/`; v4 and earlier kept. Freeze check: only cards + holds <=0.4 s.
- Notes: docs/EP1_V5_NOTES.md; story log docs/STORY/CHANGELOG.md (2026-11-21 entry; v5b rooftop shots and walking montage replacement added in the notes file).

## 2026-11-24 EP1_v6
- `EP1_CUT/EP1_v6.mp4` 524.5 s (8.74 min), -16.0 LUFS, -1.5 dBFS. Song "O Bedardeya" from 10G (6:39.0 in v6; 6:41.9 in v5b) to 8:13 (95 s, fades 2.5/4 s, ducked under dialogue); SAD9/SAD10 added (20 credits); SC08 reordered 8F3, 8H, 8H0, 8G2, 8K1R, 8L. Notes: docs/EP1_V6_NOTES.md. v5b and earlier kept.

## 2026-11-24 EP1_v7
- `EP1_CUT/EP1_v7.mp4` 550.3 s, restaged SC08 (8 new clips, 80 credits), SAD7R + SAD11 (20 credits), SAD8 trimmed 1.0 s; song 6:58.1 to 8:39.7. Notes: docs/EP1_SC08_RESTAGE.md, docs/EP1_V7_NOTES.md. v6 and earlier kept.

## 2026-11-25 EP1_v8 / v9
- v8 (edit-only: music stop, CCTV scene to the present + TODAY tags, date cards, dialogue tail/OUT fixes, Kahani song, walk order) 539.2 s. v9 (stairs redo + six-clip breakup conversation, 70 credits) `EP1_CUT/EP1_v9.mp4` 558.2 s. Notes: docs/EP1_V8_NOTES.md, EP1_V9_NOTES.md, EP1_V8_REGEN_PLAN.md. Balance 57 on B.

## 2026-11-25 EP1_v10
- `EP1_CUT/EP1_v10.mp4` 549.0 s: new slap breakup (10S1-10S4, 40 credits), present = NOVEMBER 2026 cards (Aug 2019, Aug 2020, Nov 2022, Dec 2022), song at 7:04.2. Notes docs/EP1_V10_NOTES.md. Balance 17 on B.

## 2026-11-25 EP1_v11
- EP1_CUT/EP1_v11.mp4 557.0 s; breakup rebuilt; notes docs/EP1_V11_NOTES.md; slap review docs/EP1_SLAP_REVIEW/. A about 920 credits, B 17.

## 2026-11-25 EP1_v12
- EP1_CUT/EP1_v12.mp4 552.1 s: faster/flat breakup lines, taunt behind the stone bench, beep on the word, score removed under the breakup. Notes docs/EP1_V12_NOTES.md. A 880, B 17.

## 2026-11-26 EP1_v13
- EP1_CUT/EP1_v13.mp4 about 499 s; notes docs/EP1_V13_NOTES.md; A 830, B 17; Ep1 round 220/350.

## 2026-11-26 EP1_v14
- EP1_CUT/EP1_v14.mp4 499.8 s; notes docs/EP1_V14_NOTES.md; A 820; Ep1 round 230/350.

## 2026-11-26 EP1 FINAL (locked)
- `renders/S01E01/FINAL/EP1_FINAL.mp4` = EP1_v14 (499.8 s, -15.9 LUFS, -1.5 dBFS), read-only, SHA-256 178663b44a14446bdbdeff4fd90f4ab3529d2afd6451c0fcfde881e0ef0e6ba0 (EP1_FINAL.sha256). Cuts list, timeline and stems copied next to it. Do not modify; any change = new version on explicit user request (CLAUDE.md rule 13). Songs: commercial/cover, private edit only.

## 2026-11-26 Flow Studio packaged for repeat use / another PC
- New: `AGENTS.md` (rulebook for any agent), `docs/WORKFLOW_CHECKLISTS.md`, `docs/SETUP_NEW_PC.md`, `.claude/skills/subhan-episode-workflow/SKILL.md`, `README.md`, `.gitignore`, `.env.example`, `requirements.txt`.
- Flow Studio source vendored in `flow-mcp/` (upstream GTAI-1/flow-mcp @84b548f + local patches in `LOCAL_PATCHES.diff`); `config/characters.json` = lock text; `tools/start_flow_studio.cmd A|B|C|D`, `fetch_face_models.ps1`, `make_media_bundle.ps1`; `flowb.py` and `reconcile_flow.py` made portable (no hard-coded user paths).
- Secret audit: no credentials, emails or tokens in project text; Flow token/Chrome profiles live only in `~/.flow-mcp*` and are git-ignored. Media, songs, voice samples, face models excluded from git.
- No Flow credits spent. Story docs untouched (snapshot of `docs/STORY` as of this date is in git; the story thread owns later edits).

## 2026-11-26 External workflow review
- Reviewed a YouTuber's AI-film toolkit (Drive folder). Adopted ideas are in `AGENTS.md` sections 14-15, `docs/WORKFLOW_CHECKLISTS.md` section J, the skill; details and rejections in `docs/EXTERNAL_WORKFLOW_REVIEW.md`. Final Antigravity master prompt: `docs/ANTIGRAVITY_MASTER_PROMPT.md`.

## 2026-12-01 Season 1 rewrite v3 (story docs only)
- User rewrote S1 again (secret nikah to 15th-floor Pooldead reveal; Samreen no longer a hero or betrayer in S1). Proposal files in docs/STORY: S1_REVISED_OUTLINE_20261201.md, EP02_NIKAH.md, EP03_PINJRA.md, EP04_PANDRAHVI_MANZIL.md. Shots planned as 15 s clips (Omni 1.2 Flash, 360p drafts; model and cost unverified). "Sajan Sajan" = edit cue only. Old Ep2-Ep8 superseded, archived. No generation, no credits spent. Ep1 FINAL untouched. Waiting for the user's answers (outline section 6) before more screenplay.
- 2026-12-01 PM: S1 rewrite v3 reworked to the user's answers (2026 timeline, S1 finale in ice/locker, claw post-credit). Files in docs/STORY: outline + EP02_BHOOT, EP03_NIKAH, EP04_PINJRA, EP05_PANDRAHVI_MANZIL (78 clips x 20 cr = 1,560 cr for a 360p first pass). No generation. Open questions: outline section 5 (Q2 second nikah while married, Q3 what stays secret in S1 are the blockers).
- 2026-12-01 late: S1 rewrite v3 restructured to 6 episodes with every dropped beat restored, violence on screen (stylised, no gore) and English titles. Docs in docs/STORY: outline, VIOLENCE_AND_PROMPT_STYLE, EP02_THE_LEDGE .. EP06_FIFTEENTH_FLOOR (114 clips x 20 cr = 2,280 cr first pass at 360p). No generation. Blockers: second-nikah question and what stays secret in S1 (outline section 5).
- 2026-12-02: S1 rewrite v3.1 applied (khula, realistic fall, flashback dating question, new post-credit). 116 clips x 20 cr = 2,320 cr first pass. No generation. Blockers: jump-scene date (outline Q3), nikah-during-khula (Q1), what stays secret (Q2).
- 2026-12-02 later: S1 v3.2: Ep2 haunting-first, survival reveal moved to Ep3, wedding simplified, religious-legality question withdrawn. Open: jump-scene date (outline Q3), what stays secret (Q2), the fall depiction (Q4).
- 2026-12-02: S1 v3.3 director review applied; timeline moved to July 2027 for the finale; Ep3 and Ep4 rewritten. No generation. Open: Q1 date check (Dec 2023 jump), Q2 what stays secret, seven-episode option.
- 2026-12-02: Antigravity master prompt for S1 Ep2 written (docs/ANTIGRAVITY_MASTER_PROMPT_S1_EP2.md). Not committed. Ep2 draft pass = 24 x 20 = 480 credits at 360p.
