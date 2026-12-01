# Character sheet plan (PLAN ONLY, nothing generated yet)

Status: **waiting for the owner's "go"**. Written 2026-12-02. Follows the industry-standard model-sheet pack plus the sheet rules in `docs/DESI_DIRECTOR_LESSONS.md`. Story truth: `docs/STORY/S1_REVISED_OUTLINE_20261125.md` (5-episode rewrite: Pooldead mask, Samreen's alter-ego suit, no DC/Marvel names, no "Bane/Batman/Catwoman" on screen). Where old `CLAUDE.md` still says Batman/Bane, the 26 Nov rewrite and project memory win.

## 1. What a complete pack contains (per LOOK, not per person)
A "look" = one age + hair + facial hair + wardrobe state. Each look gets:

| Sheet | Content | Why |
|---|---|---|
| A. Turnaround | full body, neutral A-pose, grey studio: front, 3/4 left, left profile, back, 3/4 right (5 panels, one image) | silhouette, build, costume from every side |
| B. Face sheet | head-and-shoulders: front, 3/4 left, 3/4 right, left profile, right profile, slight look-up, slight look-down (7 panels) | the identity anchor; the face gate compares against this |
| C. Close-ups | 3 single big close-ups (front, 3/4, profile) at 3:4, plus macro of the one most identifying feature | face drift is worst in close-ups |
| D. Expression sheet | 8 panels, same head angle: neutral, calm, warm smile, anger, grief/tears-held, fear, cold smirk, shock | emotional range for dialogue shots |
| E. Costume sheet | garment on a faceless mannequin: front, side, back, detail inset (hero suits, masks only) | costume never fights the face reference |
| F. Detail/prop strip | marks, scars, jewellery, watch, props (vials, rope), at readable size | continuity of small things |
| G. Light test (optional) | same face in 3 lights: soft day, warm lamp, cold night | tells us how the face holds in the show's real lighting |

Rules for every sheet: one person, plain mid-grey, soft even light, no text or labels, same person in every panel, "original fictional person, not a real person" wording, age stated three ways (number, descriptive, skin/hair cue), the ONE most identifying feature stated twice, build lock, approved face only in the reference slot. Culture line on every prompt: no bindi, no tilak, no namaste gesture.

## 2. Looks to build (from the rewrite and existing locks)
Existing refs we keep as the identity masters (never overwrite): `characters/Subhan.png`, `characters/Samreen.png`, `characters/clean/*`, `characters/college/*_PICK.png`, `characters/rehan/*`.

**Subhan** (identity: prominent ears + thick curls; ears stated twice)
1. S-COLLEGE 23: clean-shaven, swept-up curls. (master exists; build B, D, A)
2. S-26 (nikah/Noida, thinner): `CAND_SUBHAN_26_v2.jpeg` exists; build A, B.
3. S-PRESENT 30 "ghost skin": thin moustache and sparse goatee, white hoodie + black neck gaiter, slightly thinner older face (the life-like skin). A, B, C, D.
4. S-REAL-FACE (Ep4 reveal): his actual damaged face, tasteful, healed scars only, no gore. Needs your sign-off before building. B, C only.
5. POOLDEAD suit: matt crimson/charcoal jagged-diagonal full mask, amber slit visors, white brow seam, vial bandolier, no chest emblem. E on mannequin, plus A on Subhan's body with mask (face hidden, so no face gate).

**Samreen** (identity: mole high on RIGHT forehead + very long wavy hair; mole stated twice)
1. SA-COLLEGE 24 (braid/lab, track bun, loose, home braid variants exist as looks): A, B, D for the braid master.
2. SA-27 (`CAND_SAMREEN_27_v1.jpeg` exists): A, B.
3. SA-PRESENT 31, maroon kurta with cream block print, hair open and braided variants: A, B, C, D.
4. SA-ALTER-EGO suit: slate-grey and bronze climbing suit, dupatta-style hooded headwrap, steel-mesh half face-guard, harness, coiled rope, no cat ears or whip. E on mannequin; A with her body and face-guard; B with guard on and off.

**Rehan** (identity: sharp jaw + trimmed black beard + cold half-smile)
1. R-PAST 30, no grey (master exists): B, D.
2. R-PRESENT 34, grey temples, fit athletic, off-white kurta, gold watch left wrist, thin silver chain (master exists): A (existing 3/4 only), B, C, D.
3. Civilian variants only (jacket/work wear) unless the owner wants a combat look for the Ep5 fight: ask. The old Kaalkoot/Bane mask is dropped by the rewrite.

## 3. Image count and credits
Flow image generation (Nano Banana models, `flow_generate type=image`, `flow_agent_images`, `flow_character`) costs **0 credits** per the flow-mcp notes and project ledger. Plan, assuming 2 attempts per sheet:

| Character | Looks | Sheets (A-F counted) | Images with 2 attempts |
|---|---|---|---|
| Subhan | 5 | about 17 | about 34 |
| Samreen | 4 | about 15 | about 30 |
| Rehan | 2-3 | about 9 | about 18 |
| **Total** | 11-12 | **about 41** | **about 82 images, 0 credits** |

Time: Agent mode did 20 images in about 204 s, so the whole pack is roughly 15-25 minutes of Flow time plus our review. Paid items are only the proof clips: Omni 1.2 Flash at 360p costs 10 credits for 10 s and 20 for 15 s (measured live 2026-12-02). Proposed validation: one 15 s Omni 1.2 Flash 360p face-hold clip for each of 3 main look packs, **60 credits total** (30 if you prefer 10 s), to prove the sheets survive motion before any episode generation. Hard cap I will set: 60 credits. It is also the first end-to-end test of the patched flow-mcp length slider.

## 4. Method and review gates
1. Per look: write sheet prompts from the bible (`docs/bible/CHARACTER_BIBLE.md`, `COSTUME_BIBLE.md`, `config/characters.json` lock text) with the identity-lock block from `docs/DESI_DIRECTOR_LESSONS.md`.
2. Critic pass (second agent or separate pass) on the prompt list before generating.
3. Generate sheets at 0 credits into `renders/characters_v2/<character>/<look>/` named `CHAR_<NAME>_<LOOK>_<SHEET>_vN.png`; never overwrite approved files.
4. Review: run `tools/face_sheet.py` against the master reference for every face; run the Sheet QA checklist; check the mole side (Samreen), ears (Subhan), beard line (Rehan); culture check. Verdict logged in `docs/ASSET_MANIFEST.md`.
5. Approved sheets become Flow characters (`flow_character image=...`, free, same names and voice presets: Subhan Achird, Samreen Despina, Rehan Algenib) and the sheet files are the upload references.
6. Owner reviews a contact sheet of the lot, then approves. Only then does anything else (storyboard, clips) start.

## 5. Decisions needed from the owner (defaults in brackets)
1. Build the whole pack above, or main looks first? [main looks first: Subhan present + ghost skin + Pooldead, Samreen present + alter-ego, Rehan present]
2. OK to depict Subhan's real damaged face in a tasteful, healed-scar way? [yes, healed scars only, your sign-off on the first still]
3. Does Rehan need a combat look for the Ep5 fight? [no, civilian only]
4. Spend about 60 credits on three 15 s Omni 1.2 Flash 360p proof clips afterwards? [yes, cap 60; or 30 with 10 s clips]
