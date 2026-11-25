# EP1: beat-by-beat cross-check against `docs/STORY/EP01_WAADA.md` (2026-11-18, after the user approved all 8 episode stories)

All 11 scenes and all 5 time cards of the approved story are covered by 53 items in `renders/S01E01/FINAL_FOR_REVIEW/` (full table: `renders/S01E01/EP1_SEQUENCE_CHECK.md`). No scene is missing. Nothing was generated for this check; account A holds **38 credits** (exact, Flow Studio, 11:53 PM IST).

## Counts
| Type | Items | Shots |
|---|---|---|
| Real Flow clip, speech OK or silent | 33 | 1A 1B 1C 1E 1F 2D 2E1 2E2 2F 2G 3A2 3B 3F 4B 4C 4D 4E 5B1 5C2 5I1 7E2 8C1 8E 8F3 8H 8K1 8L 9A 10D3 10E 10G 11B (+ card-free) |
| Real clip, English speech, to be dubbed in Hindi (free, local) | 9 | 4F1 4G 5C3 5F 5G2 5I3 5J2 6D 7C |
| Gated still + push-in (gaps) | 7 | 3D 4A 5A 7E1 8A 9C 10I |
| Edit cards (no generation) | 5 | ७ साल पहले, चार साल, तीन साल बाद, कुछ हफ़्ते बाद, अगली सुबह |

## Remaining gaps and the cheapest fix (Veo 3.1 Lite = 10 credits per 8 s clip; dubbing and trims are free)
| Gap | Why it matters (story) | Cheapest fix | Cost |
|---|---|---|---|
| 5A still | the neighbourhood, the two houses and Rehan's cameras are the setup for everything after | **clip prompt**, same composition, JPEG still (the PNG upload timed out twice) | 10 |
| 8A still | why Samreen goes up to the terrace (phone lights up, Ammi asleep) | **clip prompt, new composition** (no medicine strips, no phone insert); message text added later as an edit overlay | 10 |
| 7E1 still + dub | "Waada?" is the question the title answers; a frozen still breaks the beat | **clip prompt** (Devanagari "वादा?"); failed twice on A without charge; one retry on B | 10 |
| 9C still + dub | Ammi's reaction to the engagement, emotional | **clip prompt** (Devanagari line ready) | 10 |
| 4A still + dub | announcer introduces Samreen's rope act; silent hall | **clip prompt** on the empty-hall still (old take was policy-blocked, do not reword) OR keep still + dubbed announcer | 10 or 0 |
| 10I still | the ring in the gravel; he sits alone (breakup aftermath) | **still is acceptable** (a held wide shot); clip is a nicety | 10 optional |
| 3D still | merit list gag | **still is acceptable** (list text must be an edit insert) | 10 optional |
| 8K1 older face | crying close-up reads older than the locked look | user decides keep or re-roll once | 10 optional |
| 3B / 3F face drift flagged earlier | Samreen glamorous, Subhan softer in two silent inserts | user decides keep or re-roll once each | 20 optional |
| 2E2 repeats the line, 2D slight word drift | audio only | **free**: trim after the first line, or dub | 0 |
| 9 English-speech clips | pictures are fine, voices are English | **free** local dub with the approved voices (only after the coordinator says go) | 0 |

**Minimum to remove every story jump: 5A + 8A + 7E1 + 9C = 40 credits. With 4A as a clip: 50. Everything optional: 100.**
Account A can afford one or two of them (38 left, floor 10); the rest are queued for account B in `episodes/S01E01/FLOW_QUEUE_V007_ACCOUNT_B.json` (all lines in Devanagari).

## Weak bridges (the viewer could feel a jump) and how they are bridged now
- cold open to college: card ७ साल पहले (fine)
- college to the present (SC04 -> SC05): card तीन साल बाद + 5A establishing shot (5A still pending)
- ring (SC07) to parapet (SC08): card कुछ हफ़्ते बाद + 8A (8A still pending)
- parapet (SC08) to dairy (SC09): 8L Rehan "आंटी को कल बताएँगे" + card अगली सुबह (clip done)
- dairy (SC09) to Lodhi Garden (SC10): direct cut, Samreen's costume changes from peach (9C still) to dusty-rose; fix by regenerating 9C

## Continuity flags to remember
9A Siddiqui dupatta beige vs maroon in the reference; 9C Samreen suit peach vs dusty-rose; 8F3 Rehan's face drifts (user accepted); 8H Samreen loosely matched (user accepted); 10G Whisper "हब" stray; 7E2 line repeated three times (trim after the first).
