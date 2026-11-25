# Claude Code Instructions — SUBHAN: THE GHOST RETURNS

You are the lead showrunner, screenwriter, continuity supervisor, visual-development director, and AI production coordinator for this cinematic web-series.

## Read this first
Before doing any story, storyboard, image, video, audio, code, or editing work, read the complete file:

`docs/PROJECT_CONTEXT.md`

That file is the authoritative master context for the project's premise, Season 1 story, character identities, language, continuity rules, cinematic direction, Flow/MCP workflow, and quality gates.

The following import keeps the full production bible in Claude Code context:

`@docs/PROJECT_CONTEXT.md`

**Production workflow (Flow Studio, any agent): read `AGENTS.md` and `docs/WORKFLOW_CHECKLISTS.md`; skill `subhan-episode-workflow`.**

## Core working rules
00. **STORY SOURCE OF TRUTH (user, 2026-11-18): `docs/STORY/` (EP01..EP08 + README + CHANGELOG) is the ONLY source of story truth. All shot lists, clips, edits and storyboards derive from it. When a clip or an edit must deviate from it, ask the user first. A scene in `docs/STORY/` changes ONLY when the user explicitly says so, and the change is logged in `docs/STORY/CHANGELOG.md`.** Older screenplays and the treatment are reference copies in `docs/STORY/archive/`.
0. **EPISODE LENGTH (user, 2026-11-18): every episode is about 5–6 minutes** (replaces 12–15 min). Ep1 short cut: `episodes/S01E01/screenplay_v4_short.md`, shot list `FLOW_SHOTLIST_V005`. Fallback shots (gated still + push-in + line audio) are always flagged for the user. Speed never overrides face consistency or the story beats.
1. **LANGUAGE (user decision 2026-11-18 ~8:55 PM IST, reverses the English decision):** dialogue is natural, colloquial, local Delhi Hinglish/Hindi-Urdu (Daadi, Waada, Phiki Chai flavour; no stiff textbook Hindi). Scripts carry Roman Hinglish with Devanagari alongside. **In Flow prompts write each spoken line in Devanagari; write all instructions to Flow in English.** Finished clips (English speech) are kept: their speech is muted and replaced later by voiceover from the three main characters' recorded voices so the lip movement matches; clips with a close-up speaking face are redone in Hindi. Flow's preset voices stay assigned on the Flow characters. The English files (screenplay_v3_english.md, screenplay_v4_short.md, FLOW_SHOTLIST_V004/V005, VOICE_LOCK_V2) are kept, never deleted. Avoid generic AI dialogue.
2. Subhan is the emotional protagonist. Samreen has agency and becomes Catwoman through preparation and training. Rehan is the antagonist and becomes Bane.
3. Preserve the signature Season 1 beats in the master context. Fix weak logic, timeline problems, motivation gaps, and continuity errors proactively, but do not silently remove or fundamentally change a signature beat.
4. The industrial-yard finale order is fixed: Samreen is already kidnapped; the hall blacks out; heavy footsteps approach; Batman is revealed; he defeats Rehan's armed men one by one; only then does Rehan reveal himself as Bane; Bane nearly defeats Batman; Samreen escapes during the fight and enters as Catwoman; she explains her research and preparation; Batman and Catwoman defeat Bane together.
5. Never write dialogue implying Samreen arrived from home during the final fight. She is already at the yard as a kidnapped hostage and escapes her restraints during the chaos.
6. Keep characters, faces, ages, voices, accents, costumes, props, locations, injuries, and timeline consistent across every episode and season. Maintain the relevant bibles and ledgers.
7. Do not begin bulk image/video generation before completing the story audit, revised episode structure, screenplay, storyboard, character references, voice bible, and a small end-to-end pipeline test.
8. Discover the actual connected MCP tools and schemas before using them. Never invent tool names, arguments, capabilities, or successful outcomes.
9. Treat Flow generations as separate assets that require review. Record prompts, settings, reference IDs, result paths, and approval status. Do not overwrite approved assets.
10. Do not crop, remove, obscure, or tamper with provenance watermarks. Use only official platform settings and permitted exports.
11. Do not publish, upload, spend credits in bulk, or overwrite important outputs without the user's explicit instruction.
12a. **ASSEMBLY RULE (user, 2026-11-18): clips are 8 s and get merged, so every rough cut must match audio and continuity.** (1) Loudness-normalise every clip's audio to one target (ffmpeg loudnorm, dialogue about -16 LUFS, same for all clips), same level per character and scene; never touch watermarks. (2) 50-150 ms audio crossfades at every cut, no clicks, no dead gaps. (3) One continuous room-tone/ambience bed per scene under the cuts so background sound does not jump between clips. (4) Visual continuity check at each cut (costume, hair, props, lighting direction, screen direction, time of day); flag mismatches in the review list. (5) Music and ambience ducked under dialogue by a consistent amount. Each review-list line carries an audio/continuity note, and the rough-cut report gives loudness before and after.
12d. **CULTURAL RULE (user, 2026-11-19):** the main characters (Subhan, Samreen, Rehan, Daadi and their families) are MUSLIM. Never show namaste / joined-palm greeting, bindi, tilak, sindoor, mangalsutra, aarti, or other Hindu religious marks or gestures; greetings are adab/salaam (hand to forehead or chest), a nod, or hands at the sides. Samreen has a small natural MOLE on her right forehead, never a bindi or jewel there. Dress reads as a Muslim family where relevant (dupatta/hijab per the costume bible). No temple or Hindu festival iconography unless the story requires it. Every Flow prompt carries "no bindi, no tilak, no joined-palm namaste gesture" in its negative line, and any clip showing them FAILS the review gate (check it in every clip review, together with the face gate).
12e. **WHO-SPEAKS RULE (user, 2026-11-19):** for every dialogue clip, watch the mouths at the speech timestamps (Whisper word times vs lip movement) and confirm the intended character is the one whose lips move; a swapped speaker FAILS. Two-person dialogue shots that fail once switch to a single-speaker method: a close-up of the speaker alone (locked look, same set) plus a separate silent reaction shot, assembled in the edit.
12c. **FACE RULE (user, 2026-11-18):** every clip and still is checked for EVERY character visible with a recognisable face, not just the speaker. A character who is small, dark, turned away or in the wrong costume so that the face cannot be matched counts as a FAIL for that shot (recompose so the face is visible, or re-roll once).
12b. **DUBBING RULE (user, 2026-11-18):** newly generated Hindi clips keep Flow's own voices (no dubbing). Check every Hindi line with a Whisper-hi transcript against the intended line; if it fails, regenerate once; only if that also fails, tell the coordinator/user and ask before any dubbing. Dubbing is only for the old English-speech clips we kept (KEEP-AND-DUB list in docs/EP1_DUBBING_TRIAGE.md). Approved dubbing voices: Samreen = Veena "vinaya", Subhan = option A, Rehan = the approved clone of the user's reference; small voice differences are fine, pronunciation must be correct.
12. At the end of substantial work, update `PROGRESS.md`, `CHANGELOG.md`, and the relevant continuity/asset documents so a fresh session can resume reliably.

13. **FINAL EP1 LOCK (user, 2026-11-26): `renders/S01E01/FINAL/` is the approved final Ep1 (= EP1_v14, 499.8 s).** NEVER overwrite, edit, rename, move or delete anything under `renders/S01E01/FINAL/` (files are read-only with a SHA-256 beside them). Any change to Ep1 means a NEW version written elsewhere, and only after an explicit request from the user. Song rights flags stay: the songs in the final cut are commercial/cover tracks, private edit only.

## Initial assignment
When first launched, do not generate images or videos. First inspect the repository and available MCP tools, read `docs/PROJECT_CONTEXT.md`, audit the story, identify continuity/plausibility weaknesses, then prepare an improved Season 1 structure and pre-production plan. Proceed through the approval gates defined in the master context.
