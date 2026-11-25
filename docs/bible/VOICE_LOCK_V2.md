# VOICE LOCK V2 — Flow preset voices (English)

**Date:** 2026-11-18 · **Status:** DRAFT, descriptors set; Flow-side assignment pending (see §1). Supersedes VOICE_BIBLE §6 (clone route, archived).
> **2026-11-18 PM LANGUAGE REVERSAL (user): dialogue is Hindi/Hinglish again, lines in Devanagari in Flow prompts.** The Flow preset voices below stay assigned; the descriptors' English tail becomes "natural colloquial Delhi Hindi (everyday Hindustani, not formal, not an English accent)". Final dialogue voices come from the three main characters' recorded voices, dubbed over muted clips (see docs/EP1_DUBBING_TRIAGE.md). The archived recorded voice files are back in play (check list there).

**Language (superseded):** clear Indian English, light Delhi accent, natural pace; Hindi words only as in `screenplay_v3_english.md`.

## 1. What Flow can and cannot lock (facts only, 2026-11-18)
| Question | Answer | Source |
|---|---|---|
| Does a Flow Character carry a voice? | **Yes, per the Flow UI**: a character page has "Select a voice" (presets, Preview, "Add to character") and "Customize performance" (free text). | Screenshots of the SUBHAN_COLLEGE character page sent by the user (relayed 2026-11-18); I have not yet clicked it myself |
| Can flow-mcp set a voice? | **At creation only**: `flow_character` has an optional `voice` parameter ("Flow voice name, e.g. Charon, Aoede"). `flow_character_edit` has **no** voice parameter. `flow_generate` has no voice parameter. | Tool schemas in this session |
| Preset voice names | 30 Gemini/Flow names, each with a one-word style (Achird "friendly", Algenib "gravelly", Autonoe "bright", Despina "smooth", Alnilam "firm", Charon "informative", Callirrhoe "easy-going", Aoede "breezy", Achernar "soft", Gacrux "mature", Sulafat "warm"…). Not heard yet by me. | `flow_voices` |
| Does Veo use the character's voice in a generated clip? | **UNVERIFIED.** Not tested. The English consistency test (§4) measures it. | — |
| Is there an enforced voice ID in clips from a text prompt? | **No evidence of one.** Earlier clips drifted with text descriptors only (VOICE_BIBLE §6 "no voice-ID lock"). | VOICE_BIBLE 2026-11-17 |
| Can I operate the Flow picker myself? | **Not right now.** flow-mcp's Flow window has its left menu hidden (`flow_characters` errors), and the only other browser I can click is the user's own Chrome, a different Google account ("Project not found"). | This session |

Picker labels seen in the user's screenshots (2026-11-18, not heard by me): Achird "Male, friendly, mid pitch"; Algenib "Male, gravelly, low pitch"; Alnilam "Male, firm, mid-low pitch"; Despina "Female, smooth, mid pitch"; Callirrhoe "Female, easy-going, mid pitch"; Charon "Male, informative, lower pitch"; Autonoe "Female, bright, mid pitch"; Achernar "Female, soft, high pitch". The picker has a Preview button, a "Sample dialogue" box and a "Customize performance" box above "Add to character". The SUBHAN_COLLEGE info text currently reads "Speaks Hinglish in a warm, slightly husky young male baritone with a Delhi accent" and must be changed to English.

## 2. Voice descriptors (paste verbatim into every dialogue prompt for that person)
Common tail for all: "speaks clear Indian English with a light Delhi accent, natural pace, clear enunciation".

| Person | Descriptor (verbatim) | Flow preset (picked from descriptions only, unheard) | Customize-performance text |
|---|---|---|---|
| **Subhan** (all ages/looks) | "a warm, slightly husky young male baritone, playful and soft, speaks clear Indian English with a light Delhi accent, natural pace" **Achird (friendly)**, user pick 2026-11-18 | "Indian English, light Delhi accent, natural pace, clear enunciation. Warm, playful, soft." |
| **Samreen** (all looks) | "a clear warm female alto, precise and controlled, speaks clear Indian English with a light Delhi accent, natural pace" **Despina (smooth), FINAL (user, 2026-11-18)** | "Indian English, light Delhi accent, natural pace, clear enunciation. Precise, controlled." |
| **Rehan** (past + present) | "a deep, slow male bass-baritone, polite on the surface, speaks clear Indian English with a light Delhi accent, natural pace" **Algenib (gravelly)**, user pick 2026-11-18 | "Indian English, light Delhi accent, natural pace, clear enunciation. Slow, heavy, politely menacing." |
| **Daadi** (about 70) | "a soft, frail, warm older woman's voice, gentle and unhurried, speaks clear Indian English with a light Delhi accent" **Callirrhoe**, user pick 2026-11-18 | "Indian English, light Delhi accent. Soft, warm, a little tired." |
| **Shera** (39–43) | "a clipped, steady male baritone, ex-army, few words, speaks clear Indian English with a light North-Indian hill accent" **Alnilam (firm)**, user pick 2026-11-18 | "Indian English, clipped, respectful, steady." |
| **Mrs. Siddiqui** | "a brisk, chatty middle-aged woman's voice, neighbourly and a little nosy, speaks clear Indian English with a light Delhi accent" | unused distinct voice (Zubenelgenubi/Sulafat) | "Indian English, light Delhi accent. Chatty, bright, nosy." |
| **Prof. Malhotra** | "a dry, mild male voice around 55, amused and unhurried, speaks clear Indian English" | unused distinct voice (Rasalgethi/Iapetus) | "Indian English. Dry, mild." (not in Ep1 v2/v3; he returns nowhere per the crisp cut) |
| Commentator (Ep1 4A) | "a loud cheerful male stadium announcer, speaks clear Indian English" | any unused | "Indian English, upbeat announcer." |

Rule: **no two speakers in the same scene share a preset.** Same person on every look/variant gets the same preset.

## 2b. SET IN FLOW (2026-11-18, done by script through the Flow window, verified after a page reload)
How: character page → Select a voice → pick preset → type Customise performance → Save new voice (named) → it attaches to the character; the character info text was edited from "Hinglish" to Indian English. A custom performance text turns "Add to character" into "Save new voice", so each variant has its own saved voice built on the same preset.
| Flow character | Look / age | Preset | Saved voice name | Performance text (age part) |
|---|---|---|---|---|
| SUBHAN_COLLEGE | 23 | Achird | SUBHAN Achird EN college | warm, playful, soft; lighter, quicker, more energetic |
| SUBHAN | 26–30 | Achird | SUBHAN Achird EN adult | warm, soft, calm; a little lower, slower, restrained, tired |
| SAMREEN_COLLEGE | 24 | Despina | SAMREEN Despina EN college | precise, controlled; dry, quick, deadpan |
| SAMREEN | 27–31 | Despina | SAMREEN Despina EN adult | precise, controlled; quieter, held back, tired |
| REHAN_PAST | 30 | Algenib | REHAN Algenib EN past | slow, heavy, politely menacing; calm, friendly on the surface |
| REHAN | 34 | Algenib | REHAN Algenib EN present | slow, heavy, politely menacing; colder, more controlled |
| DAADI (new) | about 70 | Callirrhoe | DAADI Callirrhoe EN | soft, frail, warm, unhurried |
| SHERA (new) | 39–43 | Alnilam | SHERA Alnilam EN | clipped, steady, respectful; light hill accent |
| SIDDIQUI (new) | ~55 | **Aoede** (breezy; Sulafat was off-screen in the list) | SIDDIQUI Aoede EN | brisk, chatty, nosy |
| Malhotra | — | Rasalgethi planned | not created | not in Ep1 v2/v3 |
Planned look characters (after the face gate; same persons keep the same voice): SAMREEN_COLLEGE_LOOSE/TRACK/HOME, SAMREEN_27, SUBHAN_COLLEGE_PLAID, SUBHAN_26 → copy the matching base voice above.
Not yet verified: whether Veo applies a character's attached voice. Flow's composer takes character references OR a first frame, never both, so first-frame clips cannot carry the character voice. See §4 test notes.

## 3. Flow-side assignment checklist (historical)
Characters to assign: SUBHAN, SUBHAN_COLLEGE, SUBHAN_26 / plaid / office variants, SAMREEN and every look, SAMREEN_COLLEGE, REHAN, REHAN_PAST, Daadi, Shera, Siddiqui, Malhotra. For each: Select a voice → Preview (note what is heard) → Add to character; Customize performance text from §2; edit the info text so "Speaks Hinglish" reads "Speaks clear Indian English with a light Delhi accent". **Status: NOT DONE** (blocker above).

## 4. Consistency test plan
English test clip 2E1/2E2 (10 credits each, Lite), then 2 clips each for Subhan, Samreen and Rehan in different scenes, same descriptor. Measure median f0 (librosa pyin) and spectral centroid on each clip's speech; report the spread per character. Results go to `renders/S01E01/voice_test_v001/VOICE_TEST_LOG.md`. Stop and report before spending past ~60 credits.

## 5. Archived (not deleted)
The cloned/recorded voices (Veena vinaya, the user's Rehan recording, Subhan option A, Kokoro, Chatterbox tests) are superseded; see ASSET_MANIFEST.md "Archived" table.
