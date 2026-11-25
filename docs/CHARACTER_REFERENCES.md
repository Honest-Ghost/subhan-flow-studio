# Character Reference Images — Review & Identity Locks

**Date:** 2026-11-17 · **Folder:** `characters/` (2 files) · **Status:** user-supplied, **AI-generated (user confirmed 2026-11-17)**, adopted as the primary identity references. Clean plates done: `characters/clean/`. Flow loading kit: `docs/FLOW_CHARACTER_LOCK.md`.

## 1. Files

| File | Size | Format | Background | Usable as a generation reference? |
|---|---|---|---|---|
| `Subhan.png` | 1254×1254 | RGB, **no alpha** | A grey-white checkerboard **painted into the pixels** (fake transparency) | **Not as-is.** Generators can copy the checkerboard into outputs. Needs a clean version on a plain neutral background first. |
| `Samreen.png` | 1086×1448 | RGB, no alpha | Solid black | Yes, though a mid-grey background is safer for lighting-neutral references. |

## 2. Checks (resolved 2026-11-17)
1. **Origin:** both images are AI-generated (user). No real-person consent needed.
2. **Clean plates:** Runway background removal (2 credits) on both, then a local pass removing leftover checkerboard bits from Subhan's curls, composited on RGB 128 grey. Files: `characters/clean/CHAR_SUBHAN_PRESENT_REF_V001.png`, `CHAR_SAMREEN_PRESENT_REF_V001.png` (+ `_alpha` cutouts). Originals untouched.

## 3. Identity locks (from the images)

### CHAR_SUBHAN_PRESENT (age 30) — `characters/Subhan.png`
- **Face:** lean, oval, defined cheekbones, straight nose, warm medium-brown skin.
- **Hair:** thick, voluminous **black curls**, longer on top, tight at the sides, a few loose strands on the forehead.
- **Facial hair:** **thin moustache** and a **sparse goatee** with light stubble on the jaw.
- **Eyes:** dark brown, slightly hooded; calm, faintly wry expression.
- **Ears:** noticeably prominent (keep this; it's a strong identity marker).
- **Signature civilian look:** **white hoodie + black neck gaiter** (from the photo). Adopted as his present-day look (Ep3 onward).
- **Added by the story (not in the photo):** a thin healed scar along the hairline (Ep2 fall), a long pale surgical scar across the left knuckles, a new scar through the left eyebrow (Ep8 epilogue only). Slightly thinner face in Ep3–4 than the photo.

### CHAR_SUBHAN_COLLEGE (age 23) — derived
- Same face, younger and softer, **clean-shaven**, same curls (slightly messier), no scars.
- **Reference: LOCKED 2026-11-18 (user approved):** `characters/college/CHAR_SUBHAN_COLLEGE_REF_V001_PICK.png` (= option _3 of 4), front and 3/4 views on grey, made in Flow Agent mode for 0 credits. I picked it because its loose, swept-up curls match the present-day photo, unlike the tight ringlets in _1, _2 and _4. It has the same heavy brows and long narrow face, prominent ears, and no facial hair. Flow character: **SUBHAN_COLLEGE** (account A).

### CHAR_SAMREEN_PRESENT (age 31) — `characters/Samreen.png`
- **Face:** soft oval, fair-to-wheatish complexion, full cheeks, gentle smile.
- **Hair:** **very long, wavy black hair**, centre parting, falling below the chest.
- **Eyes:** brown, almond-shaped, defined brows.
- **Marks:** a **small mole high on the forehead, on her right** (viewer's left). Lock it.
- **Jewellery:** small gold hoop earrings.
- **Wardrobe in the photo:** **maroon kurta with cream block-print motifs and a cream embroidered placket, notched neckline**. This matches `COST_SAMREEN_KIDNAPPED` (Ep6–8) exactly. Adopted as that costume.
- **Hair rule for continuity:** worn **open** in emotional/day scenes (as in the photo); in a **braid** at home, while teaching, and in every scene where the bobby pin matters (Ep1 lab, Ep6 SC11 onward, Ep7, Ep8 until SC02, where she twists it up and pins it).

### CHAR_SAMREEN_COLLEGE (age 24) — derived
- Same face, slightly younger; braid for the lab, tracksuit for mallakhamb.
- **Reference: LOCKED 2026-11-18 (user approved):** `characters/college/CHAR_SAMREEN_COLLEGE_REF_V001_PICK.png` (= option _3 of 4), front and 3/4 views on grey. It is the only option with a single mole on her right (viewer's left) in **both** views; _1 and _4 show a second mole, and _2 flips sides in the 3/4 view. It also has the braid with bobby pin, gold hoops, no bindi, and the closest face to the photo. Flow character: **SAMREEN_COLLEGE** (account A).

### Still needed (no reference yet)
- ~~Rehan~~ **LOCKED 2026-11-18** (see below). Still needed: **Juhi**, **Shera**, **Bunty**, **Daadi**, **Doc**, **ACP Rathore**. I'll write prompt sheets for these in the character bible. Tell me if you have reference photos for any of them.

## 4. Script changes made to match these images
- Ep1 SC02: Subhan in college is "a mop of thick black curls, clean-shaven" (was "hair too long").
- Ep3 SC07 / SC09 / notes, Ep5 SC01, treatment: present-day Subhan is "curls, thin moustache, sparse goatee" with the white hoodie and black neck gaiter (was "beard, short hair, grey hoodie").
- Ep3 notes: Samreen's look updated (long wavy hair, forehead mole, gold hoops).
- No story changes.

### CHAR_REHAN (locked 2026-11-18, user approved option 1)
- Made in Runway. Files in `characters/rehan/`: `CHAR_REHAN_MASTER_REF_PICK.png` (32, master), `CHAR_REHAN_34VIEW_REF_V001.png` (3/4 view), `CHAR_REHAN_PRESENT_REF_V001.png` (34, slight grey temples), `CHAR_REHAN_PAST_REF_V001.png` (30, no grey).
- **Build: fit, athletic, broad-shouldered, lean waist.** The user rejected heavy-set. Angular face, sharp jawline, close-trimmed full black beard with a neat line, short side-parted black hair, heavy brows, small cold eyes, a polite half-smile. Gold watch on the left wrist, thin silver chain, off-white kurta.
- Flow characters (account A): **REHAN** (from the PRESENT ref) and **REHAN_PAST** (from the PAST ref).
