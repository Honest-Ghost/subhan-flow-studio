# COSTUME BIBLE — SUBHAN: THE GHOST RETURNS (Season 1)

**Version:** v0.1 · **Date:** 2026-11-17 · **Source:** the 8 screenplays; `CHARACTER_BIBLE.md` for faces.
**Rule:** every costume has an ID. A shot prompt = identity block + costume block + state tags (damage, wet, etc.). Costume blocks are written to paste verbatim.

---

## 0. Design guardrails (IP and tone) 🔒
The three action looks keep their story *roles* (cowled vigilante in the dark; masked powerhouse with a breathing rig; agile masked rope fighter), but are **original designs**. Never generate or approve:
| Character | Never | Instead |
|---|---|---|
| Subhan's suit | Pointed ears on the cowl; any chest emblem/logo; scalloped or "wing" cape edge; yellow belt; white eye-slits | Rounded hood-cowl, no emblem, straight-cut weighted cape, matte charcoal belt, two **pale round low-light lenses** |
| Rehan's rig | Front tube-cage/grille over the mouth; tubes running into the face from the front; bare-chested look; luchador-style head mask | Lower-face respirator with **two side valves**, feed lines over the shoulders to a **neck coupling at the back**, worn over a tactical vest with an amber chest unit |
| Samreen's kit | Cat ears; goggles on the head; whip; zipper-front shiny catsuit | Matte compression base layer (reads as winter thermals), **soft cloth mask** for eyes/upper face tied at the back, grip gloves, rope reel with a weighted line |

Palette logic: the world is warm Delhi (sodium orange, faded pastels, fog); the three action looks are desaturated (charcoal, black, gunmetal) so they read as intrusions into it.

---

## 1. SUBHAN

### 1.1 Civilian
| ID | When | Costume block |
|---|---|---|
| `COST_SUBHAN_COLLEGE_LAB` | Ep1 SC02 | White cotton lab coat with a chemical-engineering department badge, blue ink pen-stain on the left breast pocket, checked shirt, jeans, canvas sneakers. |
| `COST_SUBHAN_COLLEGE_CASUAL` | Ep1 SC03–SC04 | Faded graphic T-shirt or flannel overshirt, jeans, sneakers, a cheap digital watch. |
| `COST_SUBHAN_OFFICE` | Ep1 SC05–SC11, Ep2 SC02 | Light-blue formal shirt, sleeves rolled, dark trousers, company ID on a lanyard, scooter helmet in hand. |
| `COST_SUBHAN_NOIDA_HOME` | Ep2 SC01, SC05 | Grey T-shirt, track pants, unwashed; stubble. |
| `COST_SUBHAN_FALL_NIGHT` 🔒 | Ep2 SC06–SC10 | Dark olive bomber jacket (scooter key + **silver ring in the right pocket**), black T-shirt, jeans, sneakers. Torn and sand-covered after the fall. |
| `COST_SUBHAN_HOSPITAL` | Ep2 SC12 – Ep3 SC05 | Faded blue hospital gown; later a plain kurta-pyjama from Juhi; left forearm cast (until Ep3 SC05). |
| `COST_SUBHAN_PUNE` | Ep3 SC06 | Rash guard + shorts (gym); black T-shirt + cargo pants (workbench). |
| `COST_SUBHAN_PRESENT` 🔒 | Ep3 SC07 → Ep6 | **White hoodie, black neck gaiter** (as in the reference), dark jeans, black trainers, backpack. At the bench: black T-shirt. |
| `COST_SUBHAN_EPILOGUE` | Ep8 SC11–SC13 | Grey sweatshirt, arm sling (SC11 only); plain blue kurta at home (SC13). |

### 1.2 `COST_SUBHAN_GHOST_V1` — the haunting outfit (Ep3 SC06 build; Ep4–Ep5 wear)
> Matte black hooded bodysuit of soft technical fabric, thin lightweight dark panels on the shoulders and chest, a soft rounded cowl that covers the head and upper face with two pale round low-light lenses glowing faintly, lower face visible, a long dark cloak hanging to the calves, black gloves, soft-soled black boots. No emblem, no ears, no logo.

States: `ghost_fog` (Ep4 terrace, mist round the hem), `ghost_breath` (Ep4 SC11: breath fog below the cowl), `ghost_unmasked` (Ep5 SC01: cowl pulled back, curls flattened, sweat).

### 1.3 `COST_SUBHAN_SUIT_ARMOURED_V1` — the rescue suit (Ep6 SC14 build; Ep7–Ep8 wear)
> Matte black technical bodysuit armoured with rigid matte charcoal plates: a contoured chest plate, left and right shoulder plates, forearm guards (the left one carrying a compact grapple launcher), knee guards; a straight-cut heavy black cape weighted at the hem, ankle length; a matte charcoal utility belt with a drone pod, two smoke pellets, a cutter and a strobe controller; a rounded hard-shell cowl covering head and upper face, lower face visible, two pale round low-light lenses. No emblem, no pointed ears, no logo.

**Damage progression 🔒** (each state supersedes the last; never reset mid-scene):
| State tag | From | Add to the block |
|---|---|---|
| `suit_clean` | Ep6 SC14 – Ep7 SC08 | Clean, dry (wet with rain from Ep7 SC04). |
| `suit_dent` | Ep7 SC09 | **Left shoulder plate dented and scorched** from a 12-bore blast. |
| `suit_arm_bleed` | Ep7 SC09 | Torn fabric and a bleeding pellet graze on the **left upper arm**. |
| `suit_cape_torn` | Ep7 SC06 (knife) | Cape torn at the lower left. |
| `suit_line_cut` | Ep7 SC14 | Grapple line cut by Rehan; launcher intact, no line. |
| `suit_lens_fog` | Ep7 end | Left lens fogged at the edge. |
| `suit_grapple_crushed` | Ep8 SC01 | Left forearm launcher crushed. |
| `suit_netted` | Ep8 SC01 | Weighted net torn off; scraps on the cape. |
| `suit_lens_cracked` 🔒 | Ep8 SC01 → end | **Left lens cracked, spidered white**; left-side POV shots are half-blind. |
| `suit_cowl_off` | Ep8 SC09 | Cowl in his hand; face bloodied, one eye swelling. |

**POV looks:** `LOW-LIGHT POV` green-grey, slight grain; `CRACKED POV` same with a white spider crack over the left half.

---

## 2. SAMREEN

### 2.1 Civilian
| ID | When | Costume block |
|---|---|---|
| `COST_SAMREEN_COLLEGE_LAB` | Ep1 SC02 | White lab coat with department badge, sleeves rolled, salwar kameez under it, **single tight braid with a bobby pin** (plant). |
| `COST_SAMREEN_MALLAKHAMB` | Ep1 SC04 | Fitted **navy tracksuit with a white stripe**, hair pinned up, chalked hands, bare feet. |
| `COST_SAMREEN_PRE` | Ep1 SC05–SC11 | Cotton salwar kameez in muted pastels, dupatta; hospital file for Daadi. |
| `COST_SAMREEN_BRIDE_PHOTO` | Ep2 SC01 (photos only) | Red-and-gold bridal lehenga, heavy jewellery; expressionless. |
| `COST_SAMREEN_MARRIED_EARLY` | Ep2 | Plain cotton suits, **wedding bangles**; a grey or brown woollen shawl at night. |
| `COST_SAMREEN_PRESENT_HOME` | Ep3 SC08 → Ep6 | Soft cotton suits in faded colours (dusty pink, sage, ivory), loose braid, chappals; woollen shawl at night and on the terrace. Gold hoops. |
| `COST_SAMREEN_TRAINING` | Ep6 SC02 | Old black tracksuit, braid pinned up, bare hands (calluses). |
| `COST_SAMREEN_KIDNAPPED` 🔒 | Ep6 SC11 → Ep8 SC02 | **Maroon cotton kurta with cream block-print motifs, cream embroidered placket and a notched neckline** (exactly as `characters/Samreen.png`), black salwar, **grey wool shawl** (mask sewn into the lining), single braid with the bobby pin. Under the kurta, invisible: black compression base layer + slim belt with reel. |
| `COST_SAMREEN_STATEMENT` | Ep8 SC11 | Plain salwar kameez (slate blue), low bun, shoulder bandage visible at the neckline. |
| `COST_SAMREEN_EPILOGUE` | Ep8 SC12–SC13 | Hospital gown (SC12); soft home kurta (SC13). Silver ring: on the chain at her throat through Ep8 SC10; **on her finger** in SC13 (bible decision, not yet in the script). |

### 2.2 `COST_SAMREEN_ACTION` — her kit (built Ep6 SC03; worn Ep8 SC02 → SC10)
> Black matte long-sleeved compression base layer from neck to ankle, close-fitting like winter thermals, a soft black cloth mask covering the eyes and upper face tied at the back of the head, thin black grip gloves, a slim black belt with a flat pouch and a small spring reel carrying a finger-thick braided black rope line with a small steel weight at the end, braid twisted up and pinned with a bent bobby pin, barefoot or thin black grip socks. No ears, no goggles, no logo.

**Key details:** the mask is visibly home-sewn (hand stitches at the edge); the shapes echo Subhan's panels but slimmer (she copied his book, then made her own).
**States:** `action_clean` (SC02–SC06); `action_shoulder` (SC07 →: scuffed, bruised left shoulder, she guards it); `action_unmasked` (SC09 →: mask pulled off; bruised cheek, wet hair).
**Rope line 🔒:** 8 m, braided black, steel weight; always pays out from the belt reel; mallakhamb wrap-and-slide moves only.

---

## 3. REHAN

### 3.1 Civilian
| ID | When | Costume block |
|---|---|---|
| `COST_REHAN_KURTA` | Ep1 SC05–SC09 | Off-white kurta-pyjama, black waistcoat for formal moments, gold watch, cigarette. |
| `COST_REHAN_NIGHT` | Ep2 SC07–SC11 | Grey vest, black track pants, phone in hand (SC07); black hoodie, hood up (SC10). |
| `COST_REHAN_PRESENT` | Ep1 SC01, Ep3 → Ep7 SC12 | Dark quilted jacket or black bomber over a black T-shirt, dark trousers, gold watch, thin silver chain. Bedroom (bible decision): white vest and dark lungi (Ep1 SC01, Ep4 bedroom scenes). |
| `COST_REHAN_CUSTODY` | Ep8 SC10–SC11 | Vest from the rig removed; black T-shirt, torn; handcuffs. |

### 3.2 `COST_REHAN_RIG` — under the jacket (Ep7 SC13)
> Reinforced black tactical vest with moulded panels, a palm-sized chest unit in its centre glowing dull amber, two flexible ribbed feed lines running from the unit up over the shoulders to a locking coupling at the back of the neck, a stubby net launcher and a wrist hook-cutter on the belt/forearm, a thermal monocle on a headband (Ep8).

### 3.3 `COST_REHAN_MASK` — the KAALKOOT mask (Ep7 SC13 → Ep8 SC09)
> Heavy angular gunmetal respirator covering the lower face from the bridge of the nose to the chin, two side valves at the cheeks, ports at the back where the feed lines lock in, clamped with straps behind the head. No front tubes, no grille cage.

**Sound lock:** deep amplified breathing with a regulator click on every exhale, every time he's masked.
**States:** `mask_on_amber` (normal); `mask_override` (Ep8 SC07: chest light flips to hard red, faster breathing); `mask_lockout` (Ep8 SC08: light dies, breathing chokes); `mask_off` (SC09, red pressure marks on his face).
**Case:** grey hard case, cut foam, handwritten label inside the lid "KAALKOOT — 10 MIN MAX — D." (Ep5 SC08, Ep7 SC03/SC13; police evidence in Ep8 SC10). Doc's second unit (Ep8 SC14) is the same silhouette but sleeker and matte white-grey.

---

## 4. Supporting cast
| ID | Costume block |
|---|---|
| `COST_JUHI_WORK` | Navy scrubs, grey cardigan, ID card on a retractable clip, rimless glasses. |
| `COST_JUHI_OFFDUTY` | Cotton kurta, jeans, black windcheater; Ep7–8: raincoat, brown envelope with a pen drive taped to it. |
| `COST_SHERA_SECURITY` (all crew) | Dark grey shirt, black cargo trousers, black windcheater with a small "SS" chest patch, black boots, radio with earpiece, torch; ponchos at the gate in rain. Shera adds an army-style wristwatch and a pistol holster. |
| `COST_BUNTY` | Oversized hoodie (logo blurred), cargo shorts or jeans, slides, cap (Ep5), laptop bag. |
| `COST_DAADI` | Light cotton suit, soft cotton dupatta over the head, cardigan, reading glasses on a cord, fistula bandage on the left forearm. |
| `COST_DOC_CLINIC` | Latex gloves, rolled shirt sleeves, cigarette (Ep5 SC08, hands only). |
| `COST_DOC_LAB` | Crisp white lab coat, grey shirt, gold-rimmed glasses (Ep8 SC14). |
| `COST_POLICE` | ACP Rathore: raincoat over Delhi Police uniform (SC10), kurta + blazer (SC11). Gill: uniform, dark blue turban. Constables: khaki, berets. |

---

## 5. Costume continuity by episode (quick lookup)
| Ep | Subhan | Samreen | Rehan |
|---|---|---|---|
| 1 | COLLEGE_LAB / CASUAL → OFFICE | COLLEGE_LAB / MALLAKHAMB → PRE | PRESENT (SC01) / KURTA |
| 2 | NOIDA_HOME → FALL_NIGHT → HOSPITAL | BRIDE_PHOTO → MARRIED_EARLY | KURTA / NIGHT |
| 3 | HOSPITAL → PUNE → PRESENT; GHOST_V1 built | PRESENT_HOME | PRESENT |
| 4 | PRESENT / GHOST_V1 | PRESENT_HOME | PRESENT |
| 5 | GHOST_V1 (unmasked) / PRESENT | PRESENT_HOME | PRESENT |
| 6 | PRESENT → SUIT_ARMOURED_V1 (SC14) | PRESENT_HOME / TRAINING → KIDNAPPED (SC11) | PRESENT |
| 7 | SUIT_ARMOURED_V1 (damage per §1.3) | KIDNAPPED | PRESENT → RIG + MASK (SC13) |
| 8 | SUIT (damaged) → EPILOGUE | KIDNAPPED → ACTION (SC02) → STATEMENT → EPILOGUE | RIG + MASK → CUSTODY |


## CULTURAL RULE (user, 2026-11-19)
Dress reads as a Muslim family where relevant: dupatta over the shoulders or head (Daadi, Siddiqui), no bindi, tilak, sindoor or mangalsutra on anyone, no Hindu festival or temple items.
