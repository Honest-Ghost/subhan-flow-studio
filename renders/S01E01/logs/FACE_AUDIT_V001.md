# S01E01 face-consistency audit V001 (2026-11-18)

**Contact sheets:** `face_audit/REHAN_sheet.png`, `SUBHAN_sheet.png`, `SAMREEN_sheet.png`. Row 1 is the locked reference. Each following row is one approved clip at 0.2 s, 4.0 s and 7.6 s.

**Scores:** HOLDS = reads as the reference. DRIFTS = same person but softened or aged. DIFFERS = reads as another actor. N/J = face too small to judge.

## Rehan (ref: MASTER_REF_PICK, 34, trimmed beard, side part)
| Clip | Score | Note |
|---|---|---|
| 1A | HOLDS | Beard a little fuller and grittier than the ref (night grade); same face |
| 1B | HOLDS | |
| 1C | HOLDS / N/J | Wide shot; the face goes dark at the end |
| 1E | HOLDS | Slightly longer face in the low key, acceptable |

## Subhan (ref: SUBHAN_COLLEGE pick, lean face, high cheekbones, big curls, prominent ears)
| Clip | Setting | Score | Note |
|---|---|---|---|
| 2D | lab, lab coat | HOLDS | |
| 2E1 | lab | HOLDS | |
| 2G | lab | HOLDS | |
| 3A1 | canteen, plaid shirt | **DRIFTS** | Rounder, softer, "prettier" face; cheekbones and ears reduced |
| 3B | canteen | **DRIFTS** | Same as 3A1 |
| 4B | sports hall | N/J | Wide shot |
| 4F1 | hall steps, golden hour | **DIFFERS** | Younger and rounder, different jaw |
| 4G | hall steps | **DIFFERS** | Same as 4F1 |

## Samreen (ref: SAMREEN_COLLEGE pick, braid, soft oval face, mole on her right)
| Clip | Setting | Score | Note |
|---|---|---|---|
| 2D, 2E2, 2F, 2G | lab, braid, lab coat | HOLDS | |
| 3A1, 3A2, 3B | canteen, **loose hair**, beige dupatta | **DIFFERS** | Fairer and more glamorous, different nose and face shape, mole not visible |
| 3F | bedroom night, **loose braid**, black tee | **DIFFERS** | Reads 32–35, a different woman |
| 4C | rope climb | N/J | Wide shot |
| 4F2 | steps, **bun**, tracksuit | **DRIFTS / DIFFERS** | Older, sharper face |
| 4G | steps, bun | DRIFTS | Closer to the canteen face than to the ref |

## Pattern (the evidence points to one cause)
1. **Inside each clip the face is stable.** All three samples in every row match each other. Veo (Lite) holds whatever face is in the first frame, so **the animate step and the Lite model are not the cause.** Lite vs Fast makes no difference here.
2. **Drift is created at the still (first-frame) step, whenever the scene changes hair, wardrobe or lighting away from the reference.** Every lab shot (braid, lab coat, flat daylight, matching the reference sheet) HOLDS. Every non-lab shot (loose hair, bun, plaid shirt, tracksuit, warm or night light) drifts or differs. The image model treats "hairstyle follows the scene" as licence to redraw the face.
3. **Conflicting age text.** The flow-mcp CHARACTER LOCK appends "Samreen 24 / Subhan 23", but scene prompts for scenes 5+ say "27/26". Two ages in one prompt push faces around (5C2 v001 was aged to 35+).
4. Wide shots and two-character shots are not the problem in themselves: 2D (two characters, medium-wide) holds.

## Proposed fix (no credits: stills are free)
1. **Per-look face references.** From each locked pick, make one approved still per costume and hair look, keeping the face and changing only hair and clothes:
   - Samreen: loose-hair canteen; bun with tracksuit; home loose-braid tee; age-27 pastel suit.
   - Subhan: plaid overshirt; office shirt at 26.

   Approve each look side by side with the pick at the same scale (eyes, nose, jaw, ears, mole), then register each as a Flow character (`SAMREEN_COLLEGE_LOOSE`, `SAMREEN_COLLEGE_TRACK`, …). Every frame then uses the reference for its look, so the model never has to redraw a face.
2. **One age per prompt.** Update the characters.json lock text so ages follow the scene (college 24/23, present 27/26) and stop hard-coding 24/23. Backup first.
3. **Face gate in still review.** No still is approved until a side-by-side crop against the pick passes. This is added to the review checklist.
4. **Re-dos:** 3A1, 3A2, 3B, 3F, 4F1, 4F2, 4G. That is 7 clips × 10 credits = **70 Lite credits**, after the new stills pass. 4G and 3A1 were user-approved, so the user decides whether to re-do them.
5. **Held until the gate passes:** all remaining Samreen and Subhan face and dialogue clips. Rehan, Ammi and wide no-face shots can proceed.

**Credits spent on this audit:** 0.
