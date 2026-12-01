# docs/STORY: the single source of truth for the story

**LOCKED. Change only on explicit user instruction.** Every shot list, clip, edit, storyboard and generation derives from these files. If a clip or an edit must deviate from them, ask the user first and log the change here.

## Files
| File | Episode | Status |
|---|---|---|
| `EP01_WAADA.md` | Ep1 "Waada" | written (approved Hindi short cut, about 5:17 + cards) |
| `EP02_GIRNA.md` | Ep2 "Girna" | written (5-6 min Hindi cut of the approved long screenplay) |
| `EP03_WAPSI.md` | Ep3 "Wapsi" | written (5-6 min Hindi cut) |
| `EP04_SAAYA.md` | Ep4 "Saaya" | written (5-6 min Hindi cut) |
| `EP05_CHEHRA.md` | Ep5 "Chehra" | written (5-6 min Hindi cut) |
| `EP06_RAAZ.md` | Ep6 "Raaz" | written (5-6 min Hindi cut) |
| `EP07_ANDHERA.md` | Ep7 "Andhera" | written (5-6 min Hindi cut) |
| `EP08_SAATH.md` | Ep8 "Saath" | written (5-6 min Hindi cut) |
| `CHANGELOG.md` | every change to any story file, with the user's instruction | live |
| `archive/` | copies of every older screenplay version, the Season Treatment, the Development Plan and the Story Audit | reference only |

## How each file is built
Logline, runtime target (5-6 min), characters and looks, scene-by-scene beats (location, time, who, purpose, signature beats), Hinglish dialogue with Devanagari for the lines that go into Flow prompts, a clip-by-clip storyboard (shot id, framing, what the viewer must understand, speaker, line, status), music and ambience cues, continuity, which clips exist, and a change log.

## Where the older material lives (nothing was deleted)
- Original approved long screenplays (written 17 Nov): `episodes/S01E0N/screenplay.md` (also copied to `docs/STORY/archive/EPNN_screenplay_v0.1_long.md`).
- Treatment: `docs/SEASON_1_TREATMENT.md`; plan: `docs/SEASON_1_DEVELOPMENT_PLAN.md`; audit: `docs/STORY_AUDIT_S1.md`; bibles: `docs/bible/`; master context: `docs/PROJECT_CONTEXT.md`.
- Fixed rules for all episodes: no superhero names on screen; Samreen is already kidnapped before the finale and never "arrives from home"; the finale order of Ep7/8 is fixed (blackout, heavy boots, the hero revealed, guards beaten one by one, only then Rehan's mask, Rehan nearly beats the hero, Samreen escapes and enters, she explains, they win together); Rehan is fit and athletic; keep faces, ages, costumes and injuries consistent.

## Conventions (added 2026-11-19, user)
- **Time cards are trilingual**: English / Hindi / Urdu, rendered by `tools/cards.py`. English and Hindi lines use English numerals (7 YEARS AGO / 7 साल पहले); the Urdu line uses Urdu numerals (۷ سال پہلے). Applies to every episode.
- **Full names**: Samreen Fatima, Subhan ur Rehman (final).
- **No dubbing**: all dialogue is generated in Hindi by Flow (English-speech clips are redone).

- **Numerals (user 2026-11-19 PM): English numerals (0-9) in ALL THREE card languages**, including the Urdu line (the earlier Urdu-numeral rule is withdrawn); the Urdu line is right-to-left so the number sits at the right end. Cards are cinematic (graded dark background, serif English with letterspacing, Devanagari, Nastaliq), fade in/out, 3 s.

## Cultural rule (added 2026-11-19, user)
The main characters are Muslim. No namaste/joined palms, bindi, tilak, sindoor, mangalsutra, aarti or other Hindu religious marks or gestures; use adab/salaam, hand on chest, a nod. Samreen has a mole, not a bindi. Dress per the costume bible; no temple or festival iconography unless the story needs it. A clip showing any of these FAILS the review gate.

## Daadi (user, 2026-11-19)
Ammi is now Samreen's DAADI (grandmother, about 70, dialysis patient). Spoken: अम्मी -> दादी, आंटी -> दादी. Samreen's parents are not mentioned (backstory TBD).

## Season 1 rewrite v3 (2026-12-01, user): PROPOSAL pending approval
Current structure: `S1_REVISED_OUTLINE_20261201.md`. New draft episodes: `EP02_NIKAH.md`, `EP03_PINJRA.md`, `EP04_PANDRAHVI_MANZIL.md` (15 s clips). Old `EP02_GIRNA` to `EP08_SAATH` and the 25 Nov outline are marked SUPERSEDED (copies in `_archive_pre_rewrite_20261201/`). Ep1 (EP1_v14 final) untouched. Clip length from now on: about 15 s.

**Update 2026-12-01 PM (user answers):** timeline now 2026 (Rehan's nikah in 2025; secret nikah Dec 2026). Files: `S1_REVISED_OUTLINE_20261201.md`, `EP02_BHOOT.md`, `EP03_NIKAH.md`, `EP04_PINJRA.md`, `EP05_PANDRAHVI_MANZIL.md` (the first 2019-timeline drafts moved to `_archive_pre_rewrite_20261201/draft_v1_2019_timeline/`). Old EP05_CHEHRA is superseded.

**Update 2026-12-01 late (user: show violence, restore dropped beats, 5-6 episodes, English titles):** current files are `S1_REVISED_OUTLINE_20261201.md`, `VIOLENCE_AND_PROMPT_STYLE.md`, `EP02_THE_LEDGE.md`, `EP03_THE_GHOST.md`, `EP04_SECRET_VOWS.md`, `EP05_THE_HOSTAGE.md`, `EP06_FIFTEENTH_FLOOR.md` (all PROPOSAL). The Bhoot/Nikah/Pinjra/Pandrahvi drafts are archived in `_archive_pre_rewrite_20261201/draft_v2_short_4ep/`.

**Update 2026-12-02 (director review):** files now: `DIRECTOR_REVIEW_S1.md`, `S1_REVISED_OUTLINE_20261201.md`, `VIOLENCE_AND_PROMPT_STYLE.md`, `EP02_THE_LEDGE.md`, `EP03_THE_GHOST.md`, `EP04_THE_TRUTH.md`, `EP05_THE_HOSTAGE.md`, `EP06_FIFTEENTH_FLOOR.md` (all PROPOSAL). Older drafts in `_archive_pre_rewrite_20261201/`.
