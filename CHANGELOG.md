# CHANGELOG

## 2026-12-02 — Ep2 ("The Ledge") Gate 2 One-Page Shot Outline (0 credits)
- Authored `docs/EP02_OUTLINE.md` (24 clips mapped 1:1 to `docs/STORY/EP02_THE_LEDGE.md` + `EP03_THE_GHOST.md` setups: L/C/R geography axis, 4-piece Music Map + 0.7 s Clip 16 needle drop, `"Phiki Chai"` edit-only Clip 3 cue, Ghost rear/shadow staging with Clip 7 collar-ring suppression, Omni 3–15 s slider tuning = 301 s raw / `371 cr` draft budget vs `491 cr` w/ Veo 3.1 Lite dialogue pass).
- Ran two independent hostile Critic audits (`d4fd13ad`, `6976a9e3`), resolving all Gate 2 geography, plate-matching, lip-swap, theme-overlap, and duration-math fixes (`CRITIC SIGN-OFF: APPROVE WITH FIXES` — all 5 fixes applied in v3). Stopped at Gate 2 for owner approval; 0 paid credits spent.

## 2026-12-02 — Flow MCP fork switch & Ep2 ("The Ledge") Gate 1 sheets (0 credits)
- Switched MCP config (`.gemini/config/mcp_config.json`, `.claude.json`) and Studio daemon (`127.0.0.1:8787`, Account A, 870 credits) to `Honest-Ghost/flow-mcp-subhan` (`C:\Users\Irfan\flow-mcp-subhan`, built `dist/index.js` + `dist/studio.js`, 22 MCP tools). Updated `docs/TOOLS_INSTALLED.md` and `docs/FLOW_ACCOUNT_LEDGER.md`.
- Authored & Critic-approved `docs/EP2_SHEET_PLAN.md` and generated all Gate 1 Ep2 sheets at 0 paid credits: 11 character/costume/prop sheets (`renders/characters_v2/`: Samreen 30 & 27, Subhan 27, Daadi w/ tasbih & left-forearm bandage, Rehan 34 kurta + 31 kurta + 31 unhooded hoodie, Ramesh ~60 portrait & full-body, Ghost faceless mannequin, Silver ring on chain) + 7 location stills (`renders/locations_v2/`: Terrace A/B, Construction Site, Stairs A/B, Kitchen, Samreen Room).
- Ran `tools/face_gate.py` / `face_score.py` on all visible faces (`renders/S01E02/checks/face_gates/`), added 9 Ep2 look keys to `config/characters.json` (mirrored to `~/.flow-mcp/characters.json`), updated `docs/ASSET_MANIFEST.md`, and stopped at Gate 1 for owner approval.

## 2026-12-02 — Desi director lessons, draft tier, character sheet plan
- Reviewed third-party `desi-superhero-director` (clean; installed as reference skill for Claude Code and Antigravity). New `docs/DESI_DIRECTOR_LESSONS.md`.
- AGENTS.md sections 16-17 and skill: default draft = Omni 1.2 Flash, 360p, 15 s (20 credits); upscale only after owner approval via `flow_download quality=upscaled`. Verified live in Flow (3-15 s slider; cost table in AGENTS.md 16; 1.1 Flash/Veo Fast/Quality leave Dec 5).
- flow-mcp: found that upstream GTAI-1/flow-mcp 770e001 already supports Omni 1.2 Flash and the 3-15 s Length slider. Vendored `flow-mcp/` updated to upstream (src identical; only cosmetic Studio defaults kept in `LOCAL_PATCHES.diff`, default shot = Omni 1.2 Flash 360p 15 s). Live `~/flow-mcp` still runs an older base with an equivalent small patch (rebuilt, untested end to end). Probe script: `tools/flow_map_length_probe.mjs`.
- New `docs/CHARACTER_SHEET_PLAN.md` (plan only, no generation, about 82 free images, about 21 credits for 3 proof clips, awaiting go).

## 2026-11-26 — External workflow review folded in
- New docs/EXTERNAL_WORKFLOW_REVIEW.md, docs/ANTIGRAVITY_MASTER_PROMPT.md; AGENTS.md sections 14-15 (craft rules, new-episode gates); checklist J; skill updated.

## 2026-11-26 — Flow Studio packaged (repeatable workflow, GitHub-ready)
- Added AGENTS.md, docs/WORKFLOW_CHECKLISTS.md, docs/SETUP_NEW_PC.md, skill `.claude/skills/subhan-episode-workflow`, README.md, .gitignore, .env.example, requirements.txt.
- Vendored `flow-mcp/` source with UPSTREAM.md and LOCAL_PATCHES.diff; added config/characters.json, tools/start_flow_studio.cmd (accounts A-D), tools/fetch_face_models.ps1, tools/make_media_bundle.ps1.
- tools/flowb.py and tools/reconcile_flow.py: defaults now use the user's home folder (env FLOW_MCP_HOME, FLOW_MCP_OUT) instead of a hard-coded user path.
- start_flow_account_B.cmd now calls start_flow_studio.cmd B.

## 2026-11-18 (evening) — Round 8: back to Hindi
- User reversed the English switch. CLAUDE.md rule 1, PROJECT_CONTEXT and VOICE_LOCK_V2 record the Hindi rule (Devanagari lines in Flow prompts, English instructions). English files kept.
- Added `episodes/S01E01/screenplay_v5_hindi_short.md`, `FLOW_SHOTLIST_V006.json/.md` (`tools/make_shotlist_v006.py`), `docs/EP1_DUBBING_TRIAGE.md`. Cancelled 7 queued English clips; 3-clip Hindi proof queued.
- Tools: `tools/gate_stills.py`, `tools/review_clip.py`, `tools/submit_v004.py` (V006=1 uses Hindi prompts).

## 2026-11-18 — Round 7: 5–6 min standard, Ep1 short cut
- Episode length is now about 5–6 min each (user). Recorded in CLAUDE.md and PROJECT_CONTEXT. Added `episodes/S01E01/screenplay_v4_short.md` (~5:17) and `FLOW_SHOTLIST_V005.json/.md` (`tools/make_shotlist_v005.py`): 32 generated clips in the cut (16 already finished), 10 fallback shots. V003/V004 untouched. Cancelled the queued 4B clip (cut in V005).
- Face gate: `tools/face_score.py` (OpenCV YuNet+SFace from the official OpenCV Zoo, hashes in ASSET_MANIFEST), `tools/review_clip.py`; approved looks in `characters/looks/`.
- Flow voices set on all characters; `tools/start_flow_account_B.cmd` and `docs/FLOW_ACCOUNT_B_PLAN.md` prepared (on hold by user).

## 2026-11-18 — Round 6: English language switch + Flow voices
- **Language changed by the user to "English with a few Hindi words".** Recorded in CLAUDE.md rule 1 and PROJECT_CONTEXT (header + §3.1). Hinglish/Devanagari material kept.
- **Voice direction changed:** Flow/Veo's own preset voices become the dialogue voices. The cloned/recorded voices (Veena vinaya for Samreen, the user's Rehan recording, Subhan option A, Kokoro/Chatterbox tests) are ARCHIVED and SUPERSEDED, not deleted: marked in VOICE_BIBLE.md and ASSET_MANIFEST.md. `tools/voice/revoice_ep1.py` stays unused.
- Added `episodes/S01E01/screenplay_v3_english.md` (v2 untouched), `docs/bible/VOICE_LOCK_V2.md`.

## 2026-11-18 — Round 5: face audit, Devanagari dialogue, re-voice plan
- Added `renders/S01E01/FACE_AUDIT_V001.md` and `face_audit/*_sheet.png`. Finding: drift comes from stills whose look differs from the reference; Veo holds the face within a clip.
- Added `tools/add_devanagari_v003.py`. FLOW_SHOTLIST_V003 now has `dialogue_roman` and `dialogue_devanagari` for all 72 speaking shots. Backup kept.
- Added `tools/voice/revoice_ep1.py`: the Chatterbox re-voice plan with locked voices, fitted to the Veo word windows. Not run.
- Devanagari-prompt Lite test on 5C2 (`renders/S01E01/devanagari_test_5C2_prompt.json`).

## 2026-11-18 — Round 3: 12–15 min standard, Ep1 crisp cut, Lite test
- New episode-length standard, 12–15 min (user decision); noted in the treatment.
- Added `episodes/S01E01/screenplay_v2_crisp.md` (~12:00, with a cut log); approved by the user. Cut: Prof. Malhotra, the hostel stairwell, the app-coding shot, several duplicate exchange lines. Every signature beat and plant is kept.
- Added `episodes/S01E01/FLOW_SHOTLIST_V003.json/.md` and `tools/make_shotlist_v003.py` (92 clips, 5 reused).
- College picks marked LOCKED in CHARACTER_REFERENCES, the bible and the ledger.
- Veo 3.1 Lite test `renders/S01E01/facetest_v002/2E1_LITE_v001.mp4` (10 credits) with its verdict.

## 2026-11-18 — Round 2: character locks, shot list V002, frames-first test
- Added `characters/college/` (4 + 4 options; picks _3) and Flow characters SUBHAN_COLLEGE / SAMREEN_COLLEGE.
- Added `characters/rehan/` (Runway set; user approved option 1) and Flow characters REHAN / REHAN_PAST. CHARACTER_BIBLE and CHARACTER_REFERENCES updated: Rehan is fit and athletic (heavy-set rejected).
- Updated `C:\Users\Irfan\.flow-mcp\characters.json`: entries for subhan_college, samreen_college, rehan (new build) and rehan_past. The original backup is still `characters.backup_20261118.json`.
- Added `episodes/S01E01/FLOW_SHOTLIST_V002.json/.md` and `tools/make_shotlist_v002.py`, plus `tools/voice_pitch.py` for voice-gender QA.
- Added `renders/S01E01/frames_v001/` and `renders/S01E01/facetest_v002/` with their prompt files and verdicts; 120 Flow credits spent.
- Added `docs/FLOW_ACCOUNT_LEDGER.md`.

## 2026-11-18 — Flow face test v001
- Created Flow characters SUBHAN and SAMREEN (from clean present-day refs).
- Generated 3 test clips (S01E01 2D/2E/3A, Veo 3.1 - Fast, 60 credits) to `renders/S01E01/facetest_v001/`; status REVIEW.
- Edited local flow-mcp cache `C:\Users\Irfan\.flow-mcp\characters.json` (stale Samreen text replaced, Subhan added). Backup `characters.backup_20261118.json` in the same folder.

## 2026-11-17 — v0.1 story development
- Added `docs/STORY_AUDIT_S1.md` (proposal, not yet approved).
- Added `docs/SEASON_1_DEVELOPMENT_PLAN.md` (proposal, not yet approved).
- Added `PROGRESS.md`.
- Authoritative story source remains `docs/PROJECT_CONTEXT.md` until the user approves the proposals.
- User chose 'decide later' on the IP/name question: drafts use role tags until script lock; in-world naming logic (audit B3) still applies.
- Superseded: user decided no codenames. Dialogue uses Subhan / Samreen / Rehan only (e.g. "Usse chhod do, Rehan!"). Beats and costume roles unchanged.
- Audit and development plan approved by user (2026-11-17). Defaults adopted: KAALKOOT, 20–28 min episodes, quiet handling of Rehan's sexuality.
- Added `docs/SEASON_1_TREATMENT.md` v0.1 (proposal).
- Treatment approved (2026-11-17).
- Added `episodes/S01E01/screenplay.md` v0.1.
- Treatment edits: college song renamed "Phiki Chai" (avoids similarity to an existing film song title); Ep5 SC07 ring now kept by Subhan since the breakup (matches Ep1 SC10).
- Surnames locked: Samreen Khan, Subhan Ansari.
- Added `docs/FIGHT_REFERENCE_REVIEW.md`. Treatment + plan: Ep7 SC05 boots are now Subhan's real footsteps (decoy speaker removed), build lengthened to ~45–60 s with step/reaction cutting.
- User confirmed reuse rights for the remix audio. Extracted 2 WAVs to `assets/music/`, added `docs/ASSET_MANIFEST.md`, mapped cues M7.1 (Ep7 SC05) and M8.2 (Ep8 SC06–08); other cues stay original score.
- Ep1 screenplay approved (2026-11-17).
- Added `episodes/S01E07/screenplay.md` and `episodes/S01E08/screenplay.md` v0.1. New locks: yard crew = Shera + 9 guards + Bunty (unarmed tech, flees, arrested); Rehan's thermal monocle, net launcher, wrist hook-cutter; Subhan's new left-eyebrow scar; baby girl; Juhi's 4:00 AM packet; ACP Rathore, Inspector Gill, lawyer Ms. Kapoor.
- Ep7 and Ep8 screenplays approved (2026-11-17).
- Added `docs/CHARACTER_REFERENCES.md` from the user's `characters/` folder. Subhan: curls, thin moustache, sparse goatee, white hoodie + black neck gaiter (present day); clean-shaven in college. Samreen: long wavy hair, forehead mole (her right), gold hoops; photo kurta = COST_SAMREEN_KIDNAPPED. Ep1/3/5 screenplays and treatment updated to match.
- Added `episodes/S01E02`–`S01E06/screenplay.md` v0.1. Ring continuity fixed (jacket pocket on the night of the fall → hospital belongings bag → Ep3). Ep4 whisper locked to "Machine ki doctor" (treatment updated).
- User confirmed both character images are AI-generated. Clean plates made (Runway bg removal, 2 credits, + local checkerboard cleanup) in `characters/clean/`. Added `docs/FLOW_CHARACTER_LOCK.md` (manual Flow load: no Flow connector or linked browser). Allowed Runway CDN hosts in the cloud environment so outputs can be downloaded.
- Added `docs/bible/` (v0.1): character, costume, voice, location bibles + continuity ledger. Decisions: surnames/full names for Rehan (Mirza), Shera (Sher Singh Rawat), Bunty (Bhupinder Arora), ACP (Kavita Rathore); visual distinction for the 9 guards; yard light states; Ep7 layout (generator bay SW) supersedes the dev-plan sketch.
- Continuity fix in approved Ep7/Ep8: police arrival moved 3:55 AM → 3:05 AM; Ep7 SC01 Juhi now ignores the 4:00 rule and leaves at once (old version: alarm changed to 3:30, waited by the door). Reason: the old times left ~1 hour of dead time between the lockout (~2:50) and the police. Treatment SC10 updated.
- User approved Ep2–6 screenplays and the Phase C bibles (2026-11-17).
- Voice bible §6: free voice route (Flow in-clip dialogue + fixed voice lines → RVC voice conversion to one locked reference voice per character made with a commercially usable TTS). XTTS-v2 and MMS-TTS ruled out (non-commercial).
- Voice pipeline test (cloud CPU): Kokoro-82M reference voices + OpenVoice v2 conversion; RVC dropped (needs GPU). Results in voice bible §6.2; listening files in assets/voice_tests/; scripts in tools/voice/. Allowed Hugging Face, GitHub and PyTorch hosts in the cloud environment.\n
- Music: deleted the two extracted WAVs at the user's request; new source `assets/music/sajan sajan batman remix.opus` (262.7 s). M8.2 in-point found at 3:20.8 by waveform match; M7.1 in-point to choose. ASSET_MANIFEST, Ep7/Ep8 cue tables and continuity ledger updated.
- Voice round 2: Veena (Apache 2.0) and Chatterbox Multilingual (MIT) tested on cloud CPU; samples in assets/voice_tests/v002/; voice bible §6.3.\n
- 2026-11-17: Voice round 3. Samreen locked to Veena vinaya; Subhan and Rehan references cut from user-supplied recordings; 7 Chatterbox clone test lines in voice_tests/v003/ (VOICE_BIBLE §6.4).
- 2026-11-18: Samreen and Rehan voices approved. Subhan round 4: new livelier reference, options A/B in voice_tests/v004/ (VOICE_BIBLE §6.5).
- 2026-11-18: Subhan voice option A locked. Ep7 entrance + fight temp mix V001 built on the user's reference edit (first fist at 0:36, 148 hits on the beat, 7 knockdowns), hit map, stems; M7.1 in-point set; Ep7 SC06 now ends on the silence → first-fist slam. Old fight reference folder deleted from the PC (user choice).
- 2026-11-18: User decision: Ep7 fight uses the clean music only; all SFX come from the Veo clips. Rendered MUSIC_M7_1_FIGHT_EDIT_V001.wav (trim 0.574 s) and FIGHT_EP7_BEAT_CUT_MAP_V001.md (10 entrance + 35 fight shots cut on beats). Synth temp mix kept only as timing reference.

- 2026-11-18: Ep1 bridging clips 5I1/7E2/8C1/8L/10G added; FINAL_FOR_REVIEW rebuilt.

- 2026-11-19: audit only. Added EP1_GAPS_AND_FILL_PLAN, FLOW_QUEUE_V007 (Devanagari), FLOW_STUDIO_GUIDE, FLOW_LIBRARY_AUDIT_A; rewrote ACCOUNT_B_PACK README; trash sweep; no generation.

- 2026-11-19: reconcile step added (tools/reconcile_flow.py). New 1E and 7E2 recovered from the Flow library (the Studio had marked them failed). 4E re-roll kept trimmed with a flag.

- 2026-11-19: EP1_v1 release cut built (title and end cards, 120 ms crossfades, room-tone beds, synthetic cough, final loudnorm); tools/build_ep1_cut.py, docs/EP1_DIRECTOR_REVIEW_FINAL.md.

- 2026-11-19: EP1_v2 built (varied shot lengths, J-cuts, settle holds, synthesized score + ambience + foley, ducking, stems); EP1_v1 judged a failed first pass (docs/EP1_EDIT_DIAGNOSIS.md).

## 2026-11-20
- Added 5J1, SAD1, SAD2 clips; sequence/picture/audio tools accept SAD shots; built EP1_v3b; Flow Studio Agent-button selector patched (see TOOLS_CHANGELOG).
- v4: replaced still inserts with slowed real footage; holds 0.3 s (EPVER=v4).
- v5/v5b: 5J1/5J2/PK1H out, cards rewritten, Rehan theme, past grade, name captions, rooftop beat shots, slow-walk montage; tools: overlay_names.py.
- v6: song, SAD9/SAD10, SC08 reorder; analyze/picture regex accepts SAD10+.
- v7: SC08 restaged, natural sad walks, SAD8 trim; regexes accept SAD7R.
- v8/v9: see PROGRESS; new tools: overlay_names TODAY tag; analyze/picture regex accept PK4R and SAD7R.
- v10: new breakup exchange with slap; November 2026 anchored cards and TODAY tag.
- v11: breakup rebuilt (restrained lines, cut-on-action slap, palm-crack foley, song after her last word); tools/audio_bleed_check.py added; Studio Agent-button regex now case-insensitive.
- v12: censor beep + unbeeped stem, taunt compression, energy-based speech measurement (melody_check.py), no score under the breakup dialogue.
- v13: 12 edit items, opening cuddle, scooty/balcony, theme gating, song swap, cards 2015, English-only overlays, fonts; tools: overlay_names rewritten, cards fonts, melody_check, audio_bleed_check.
- v14: taunt 1.17x, beep +3.9 dB and fully covering, song from mid 10S4R, scooty 5A3.

## 2026-11-26: EP1 FINAL
- EP1_v14 locked as renders/S01E01/FINAL/EP1_FINAL.mp4 (read-only, SHA-256 recorded). CLAUDE.md rule 13 added.

## 2026-12-01
- Story: Season 1 rewrite v3 proposal (docs/STORY). Details in docs/STORY/CHANGELOG.md.

- 2026-12-02: added docs/ANTIGRAVITY_MASTER_PROMPT_S1_EP2.md (setup plus Ep2 gates, Omni 360p 15 s drafts); AGENTS.md section 17 now points to the 1 Dec rewrite v3.
