# Google Flow — Character Lock Kit (Subhan, Samreen)

**Date:** 2026-11-17 · **Status:** ready to load into Flow. Clean plates done; Flow loading is manual (see §0).

## 0. Why this is manual
- No Google Flow connector is available to this project, and no Chrome browser is linked, so I can't open Flow or sign into your Google account. Signing in is something only you should do anyway.
- Everything below is prepared so loading takes ~5 minutes. Flow's UI labels change often; where I name a button, check it against what you see.

## 1. Files to upload (in `characters/clean/`)
| File | Use |
|---|---|
| `CHAR_SUBHAN_PRESENT_REF_V001.png` | **Main identity reference** for Subhan (mid-grey background, 1254×1254). |
| `CHAR_SAMREEN_PRESENT_REF_V001.png` | **Main identity reference** for Samreen (mid-grey background, 1086×1448). |
| `*_alpha.png` | Transparent cutouts. Keep for compositing/thumbnails; use the grey ones in Flow (some tools render transparency as black or white). |

Originals in `characters/` are untouched. Cleaning: Runway background removal (2 credits), then a local pass removing leftover checkerboard bits from Subhan's curls, then composited on RGB 128 grey.

## 2. Loading steps
1. Open Flow and create a project named **SUBHAN S1 — Character Lock**.
2. Add both grey PNGs as image ingredients/references. Name them exactly `CHAR_SUBHAN_PRESENT` and `CHAR_SAMREEN_PRESENT`.
3. Run the **lock tests** in §4 (images first, they're cheapest). Video only after the stills pass.
4. Save the passing outputs to `characters/locks/` on the PC as `CHAR_<NAME>_LOCK_<view>_V001.png`. Those become the turnaround set every later shot references.

## 3. Fixed identity text (paste with every prompt for that character)
**CHAR_SUBHAN_PRESENT:** Indian man, 30, lean oval face, defined cheekbones, warm medium-brown skin, thick voluminous black curly hair longer on top and tight at the sides, a few loose strands on the forehead, thin moustache, sparse goatee, light jaw stubble, dark brown slightly hooded eyes, noticeably prominent ears, calm faintly wry expression. White hoodie, black neck gaiter.

**CHAR_SAMREEN_PRESENT:** Indian woman, 31, soft oval face, fair-to-wheatish complexion, full cheeks, gentle smile, very long wavy black hair with a centre parting falling below the chest, brown almond-shaped eyes, defined brows, small mole high on the forehead on her right side, small gold hoop earrings. Maroon cotton kurta with cream block-print motifs, cream embroidered placket, notched neckline.

**Negative / avoid (both):** checkerboard pattern, watermark, text, logo, extra fingers, changed face shape, different hairstyle, beard (Subhan present: only moustache + sparse goatee), straight hair (Samreen).

## 4. Lock tests (pass = same person at a glance in all of them)
| # | Test | Prompt add-on |
|---|---|---|
| T1 | Front, neutral light | "front view, head and shoulders, soft studio light, mid-grey background" |
| T2 | Three-quarter left | "three-quarter view facing left, same lighting" |
| T3 | Profile | "side profile, same lighting" |
| T4 | Night, sodium light | "night, warm sodium street light from the side, Delhi terrace" |
| T5 | Emotion | Subhan: "tired, guarded"; Samreen: "tearful, holding back" |
| T6 | Full body | "full body, standing, same outfit" |

**Reject a test if:** the face shape drifts; Subhan's ears shrink or his curls flatten; Subhan grows a full beard; Samreen's mole moves or vanishes; her hair goes straight; the kurta print changes. Re-roll at most twice per test, then flag it to me with the output.

## 5. Variants built from the locks later (Phase C)
- `CHAR_SUBHAN_COLLEGE` (23): same face, younger and softer, clean-shaven, messier curls, no scars.
- `CHAR_SAMREEN_COLLEGE` (24): same face, slightly younger; braid; tracksuit for mallakhamb.
- Story marks: Subhan's hairline scar (from Ep3), knuckle scar, Ep8 eyebrow scar; Samreen's braid-with-pin look.
- Rehan and supporting cast: prompt sheets to be written; no reference images yet.

## 6. Credit note
Flow uses your Google AI plan's credits. Tests T1–T3 are stills; T4–T6 can be stills too. Don't move to video until all six stills pass for both characters.
