# CHARACTER BIBLE — SUBHAN: THE GHOST RETURNS (Season 1)

**Version:** v0.1 · **Date:** 2026-11-17 · **Source of truth:** the 8 screenplays in `episodes/` (Ep1, Ep7, Ep8 approved; Ep2–6 v0.1). Where this bible and a screenplay disagree, the screenplay wins; log the fix here.
**Companion files:** `COSTUME_BIBLE.md`, `VOICE_BIBLE.md`, `LOCATION_BIBLE.md`, `CONTINUITY_LEDGER.md`, `../CHARACTER_REFERENCES.md`, `../FLOW_CHARACTER_LOCK.md`.
**Naming rule:** no superhero names anywhere on screen. On screen the leads are only Subhan, Samreen and Rehan. "Saaya" exists only as mohalla gossip.

---

## 0. How to use this bible in generation
1. Every shot prompt starts with the character's **identity block** (§ per character), copied word for word. Don't paraphrase it.
2. Add the **variant tag** for the period/injury state (e.g. `SUBHAN_PRESENT_EP3` = hairline scar + knuckle scar + thinner face).
3. Add the **costume ID** block from `COSTUME_BIBLE.md`.
4. Attach the locked reference image(s): `characters/clean/` now; `characters/locks/` once Flow lock tests pass.
5. Reject any output that breaks a **hard lock** (marked 🔒). Re-roll at most twice; then flag it.

### Identity IDs
| ID | Who | Age(s) | Reference status |
|---|---|---|---|
| CHAR_SUBHAN_COLLEGE | Subhan ur Rehman | 19–23 | Derived from PRESENT ref |
| CHAR_SUBHAN_NOIDA | Subhan | 26–27 | Derived |
| CHAR_SUBHAN_PRESENT | Subhan | 30 | 🔒 `characters/clean/CHAR_SUBHAN_PRESENT_REF_V001.png` |
| CHAR_SAMREEN_COLLEGE | Samreen Fatima | 20–24 | Derived |
| CHAR_SAMREEN_PRE | Samreen | 27–28 | Derived |
| CHAR_SAMREEN_PRESENT | Samreen | 31 | 🔒 `characters/clean/CHAR_SAMREEN_PRESENT_REF_V001.png` |
| CHAR_REHAN_PAST | Rehan Mirza | 30–31 | To generate (§3) |
| CHAR_REHAN_PRESENT | Rehan | 34 | To generate (§3) |
| CHAR_JUHI | Juhi Mathew | 32–35 | To generate |
| CHAR_SHERA | Shera (Sher Singh Rawat) | 39–43 | To generate |
| CHAR_BUNTY | Bunty (Bhupinder Arora) | 26 | To generate |
| CHAR_DAADI | Zubeida Khan | about 70 | To generate |
| CHAR_DOC | Victor D'Souza | ~50 | To generate (hands/voice only until Ep8 SC14) |
| CHAR_ACP_RATHORE | ACP Kavita Rathore | ~45 | To generate |
| Minor | see §9 | | Prompt-only |

**Decisions made in this bible (new):** Rehan's surname **Mirza**; Shera's full name **Sher Singh Rawat**; Bunty's **Bhupinder Arora**; the ACP's first name **Kavita**. None are spoken on screen except where a script already has them.

---

## 1. SUBHAN UR REHMAN — protagonist

**Core:** a gentle, funny engineer who was pushed off a roof and came back quieter, harder and still decent. His arc: grief → revenge-by-haunting → truth → choosing not to become Rehan.
**Want:** the truth about the night he fell. **Need:** to stop hiding and let Samreen choose for herself.
**Tells:** fidgets with small tools; jokes when nervous (college), goes silent when nervous (present); rubs the scarred left knuckles when thinking.
**Register:** college: playful, teasing ("machine ki doctor"); present: short sentences, dry, never shouts. Full voice notes in `VOICE_BIBLE.md`.

### 1.1 Identity block — CHAR_SUBHAN_PRESENT (paste verbatim) 🔒
> Indian man, 30, lean oval face, defined cheekbones, warm medium-brown skin, thick voluminous black curly hair longer on top and tight at the sides, a few loose strands on the forehead, thin moustache, sparse goatee, light jaw stubble, dark brown slightly hooded eyes, noticeably prominent ears, calm faintly wry expression.

**Hard locks 🔒:** curls (never straight/short), prominent ears, moustache + *sparse* goatee (never a full beard), skin tone, eye shape.
**Body:** 5'10", lean, wiry; noticeably thin in Ep3–4 (post-rehab), filled out and stronger by Ep6–8.
**Movement:** slight hitch in the right leg (from Ep3 on), more visible when tired or cold. Fights like a trained amateur: good defence, economical, ugly when hurt.

### 1.2 Variants
| Tag | Episodes | Changes from the identity block |
|---|---|---|
| `SUBHAN_COLLEGE` | Ep1 SC02–SC04 (7 yrs before) | Age 23, softer fuller face, **clean-shaven**, curls messier and slightly longer, no scars, bright open grin. |
| `SUBHAN_NOIDA` | Ep1 SC05–SC11, Ep2 | Age 26–27, clean-shaven or light stubble (Ep2 grows heavier stubble as he stops eating), tired eyes by Ep2. |
| `SUBHAN_HOSPITAL` | Ep2 SC12, Ep3 SC01–SC05 | Shaved patch + stitched wound at the hairline, swollen bruised face (Ep2 SC12), left hand in plaster, gaunt; hair cropped short in hospital, grows back through rehab. |
| `SUBHAN_PUNE` | Ep3 SC06 | Thin, curls growing back, beginnings of moustache/goatee, cane early then none. |
| `SUBHAN_PRESENT_EP3` | Ep3 SC07 – Ep5 | Identity block + thin healed **hairline scar**, long pale **surgical scar across the left knuckles**, face slightly thinner than the reference. |
| `SUBHAN_PRESENT_EP6` | Ep6 | As above, face fuller (happier, eating). |
| `SUBHAN_HURT_EP7` | Ep7 SC09 → Ep8 | Pellet graze bleeding on left upper arm; sweat; limp worse; after Ep8 SC09 cowl-off: blood, one eye swelling shut. |
| `SUBHAN_EPILOGUE` | Ep8 SC11–SC13 | Arm in a sling (SC11), **new thin scar through the left eyebrow** (SC12 on), sling gone by SC12. |

### 1.2a College reference (2026-11-18)
`characters/college/CHAR_SUBHAN_COLLEGE_REF_V001_PICK.png` is the Flow character SUBHAN_COLLEGE. **LOCKED** (user approved 2026-11-18). See `docs/CHARACTER_REFERENCES.md`.

### 1.3 Prompt sheet (to generate the turnaround once the Flow lock passes)
- `CHAR_SUBHAN_PRESENT_LOCK_front`, `_34left`, `_34right`, `_profile`, `_fullbody` — grey background, soft key, white hoodie + black neck gaiter.
- `CHAR_SUBHAN_COLLEGE_LOCK_front` — reference the PRESENT lock + "seven years younger, clean-shaven, fuller cheeks, messier curls, white lab coat".

---

## 2. SAMREEN FATIMA — co-lead

**Core:** the smartest person in every room she's been in, who spent four years being made small. Her arc: guilt and fear → anger → truth → choosing to act, with a plan and training, not luck.
**Want:** to undo the night of the fall. **Need:** to stop letting other people decide what she's allowed to be.
**Tells:** precise hands; fixes things when anxious; touches the ring on the chain at her throat (from Ep5 SC07); short dry sentences when afraid.
**Skills (all planted):** batch topper in chemical engineering, process-control instinct, rope mallakhamb champion (Ep1 SC04), sewing (Daadi's machine).

### 2.1 Identity block — CHAR_SAMREEN_PRESENT (paste verbatim) 🔒
> Indian woman, 31, soft oval face, fair-to-wheatish complexion, full cheeks, gentle smile, very long wavy black hair with a centre parting falling below the chest, brown almond-shaped eyes, defined brows, small mole high on the forehead on her right side, small gold hoop earrings.

**Hard locks 🔒:** the **forehead mole on her right (viewer's left)**, long *wavy* hair with centre parting, gold hoops (except the Ep8 action sequence, where she has removed them: decide per shot that they're off from Ep8 SC02 alcove on), face shape.
**Body:** 5'4", athletic-slim (gymnast's shoulders and forearms under ordinary clothes).
**Hair rule 🔒:**
| State | When |
|---|---|
| **Open** (default for scenes the scripts don't specify) | Outdoor/emotional day scenes, e.g. Ep1 SC07, SC10; Ep5 SC07; Ep6 SC01 montage; Ep8 SC12–SC13. |
| **Single braid** (scripted) | At home and teaching (Ep3 SC08 "loose braid"), the lab (Ep1 SC02 "braid tight"), and every scene where the bobby pin matters: Ep6 SC11 → Ep7 → Ep8 SC02. |
| **Pinned up** (scripted) | Mallakhamb and rope training: Ep1 SC04, Ep6 SC02. |
| **Braid twisted up and pinned with the bobby pin** | Ep8 SC02 alcove → end of Ep8 SC10. |
| **Low bun** | Crime Branch statement, Ep8 SC11. |

### 2.2 Variants
| Tag | Episodes | Changes |
|---|---|---|
| `SAMREEN_COLLEGE` | Ep1 SC02–SC04 | Age 24, slightly rounder face, braid in the lab, navy tracksuit with white stripe for mallakhamb, bright and confident. |
| `SAMREEN_PRE` | Ep1 SC05–SC11, Ep2 | Age 27 — must read only ~3 years older than college: youthful, same face (use the college pick as the face reference; the PRE sheet reads too old). Ep2 visibly thinner and hollow-eyed after the nikah. |
| `SAMREEN_PRESENT` | Ep3 onward | Identity block. |
| `SAMREEN_PREGNANT` | Ep6 SC07 → Ep8 | ~6–8 weeks: **no visible bump**. Choreography rule: never trades blows with Rehan; protects her belly by instinct. |
| `SAMREEN_HURT_EP8` | Ep8 SC07 → SC11 | Bruised shoulder; SC11 shoulder bandage under a plain salwar kameez. |
| `SAMREEN_EPILOGUE` | Ep8 SC12–SC13 | Hospital gown, exhausted, hair open (SC12); home clothes, ~7 months later (SC13). |

---

### 2.2a College reference (2026-11-18)
`characters/college/CHAR_SAMREEN_COLLEGE_REF_V001_PICK.png` is the Flow character SAMREEN_COLLEGE. **LOCKED** (user approved 2026-11-18). Mole rule: one mole only, high on her own right side (viewer's left); never a bindi.

## 3. REHAN MIRZA — antagonist

**Core:** a self-made, unlettered security-agency owner who confuses owning people with being loved. Reasonable on the surface, transactional underneath ("maine bhara"). Never a cartoon. One wordless humanising moment (Ep6 SC06: the old photo).
**Want:** control. **Fear:** being seen as small, stupid or weak. **Arc:** fear of the ghost → contempt once he learns it's a man → he builds himself into something stronger → defeated, unmasked, alive.
**Tells:** counts on his fingers when he's making a point (paid off in Ep7 SC13); straightens objects on tables; checks his CCTV monitors compulsively.
**Sexuality:** quiet, never a twist, never stated aloud in S1. The Ep6 SC06 photo carries it.

### 3.1 Identity block — CHAR_REHAN_PRESENT (to generate the reference) 
> Indian man, 34, fit athletic build, broad shoulders, lean waist, angular face with sharp jawline, close-trimmed full black beard with a neat line, short black side-parted hair with slight grey at the temples, wheatish-brown skin, heavy brows, small cold watchful dark eyes, a faint polite half-smile that never reaches the eyes, a gold watch on the left wrist, a thin silver chain at the throat.

**LOCKED 2026-11-18 (user approved option 1).** Made in Runway (220 image credits). Reference files are in `characters/rehan/`:
- `CHAR_REHAN_MASTER_REF_PICK.png`: age 32 master
- `CHAR_REHAN_34VIEW_REF_V001.png`: 3/4 view
- `CHAR_REHAN_PRESENT_REF_V001.png`: age 34, grey temples; Flow character **REHAN**
- `CHAR_REHAN_PAST_REF_V001.png`: age 30, no grey; Flow character **REHAN_PAST**

**Build change (user decision):** the user rejected heavy-set. Rehan is now **fit and athletic, broad-shouldered, lean waist**. Every prompt that still says "heavy-set, thick neck" is out of date and must be updated before generation, including all of `FLOW_SHOTLIST_V001`/`V002`.

**Hard locks 🔒:** beard shape and neatness, the fit athletic build (he must still read as physically stronger than Subhan even unmasked), grey at the temples, gold watch.
**Distinguish from Subhan:** straight short hair (Subhan: curls), full trimmed beard (Subhan: moustache + sparse goatee), broad athletic frame (Subhan: lean and slighter).
**Variants:**
| Tag | When | Changes |
|---|---|---|
| `REHAN_PAST` | Ep1 SC05–SC11, Ep2 (age 30–31) | No grey, slightly leaner face, kurta (off-white) or vest + track pants at night (Ep2 SC07). |
| `REHAN_PRESENT` | Ep1 SC01, Ep3 onward | Identity block; under-eye shadows grow through Ep3–4 (no sleep). |
| `REHAN_MASKED` | Ep7 SC13 → Ep8 SC08 | Mask + vest rig (`COSTUME_BIBLE.md` §3.3); neck veins raised; posture taller. |
| `REHAN_DEFEATED` | Ep8 SC09 → SC11 | Unmasked, gasping, red pressure marks from the mask, a cut over one brow; handcuffed in SC10. |

### 3.2 Reference generation plan
Generate in Flow with the identity block, grey background, 4 views. Choose one front image as `characters/locks/CHAR_REHAN_PRESENT_LOCK_front_V001.png`; derive the rest from it. No reference photo of a real person is to be used.

---

## 4. JUHI MATHEW — the conscience

**Role:** trauma-ward nurse who keeps the unidentified patient alive, becomes his only friend, argues against the haunting, and carries the packet to Crime Branch at 4:00 AM.
**Identity block:**
> Indian woman (Malayali), 35, petite, dusky brown skin, round face, short shoulder-length straight black hair usually tied back, small silver nose stud, rimless rectangular glasses, tired kind eyes, quick wry smile.

**Ages:** 32 (Ep2–Ep3 early), 35 (present). **Wardrobe:** navy scrubs + cardigan (hospital); kurta + jeans + windcheater (off duty); raincoat (Ep8 SC10).
**Register:** Hinglish with a light Malayali lilt in English words; blunt; uses "yaar" and "Subhan, sun".

## 5. SHERA (Sher Singh Rawat) — crew lead
> Indian man (Garhwali), 43, ex-army, upright, compact and muscular, salt-and-pepper close-cropped hair, thick salt-and-pepper moustache, clean-shaven chin, weathered face, steady eyes.
- 39 in Ep1 SC06 (moustache darker). Uniform: Shera Security dark grey shirt, black cargo trousers, black windcheater with a small "SS" patch; pistol.
- The one disciplined fighter in the yard. Respects Subhan by the end of their fight (one look, no words).

## 6. BUNTY (Bhupinder Arora) — the tech guy
> Indian man, 26, skinny, pale-wheatish skin, messy gelled hair, patchy thin beard, small silver earrings in both ears, oversized hoodie (brand logo blurred), cheap smartwatch, restless hands.
- Plants the SIM camera (Ep5 SC01), audits the network (Ep4), changes passwords (Ep5 SC06), runs the jammer in the yard, flees, caught in the bushes (Ep8 SC10).

## 7. DAADI (Zubeida Khan) — Samreen's grandmother (Ep1–Ep2)
> Indian Muslim woman, about 70, frail and thin, soft wrinkled face, grey hair under a light cotton dupatta, reading glasses on a cord, a dialysis fistula bandage on the left forearm.
- Warm with Subhan ("beta"). Dies in the time jump (Ep3 obituary insert).

## 8. DOC (Victor D'Souza) — the rig-maker
> Goan Indian man, ~50, slim, grey stubble, gold-rimmed glasses, neat greying hair, long precise fingers.
- Ep5 SC08: hands and voice only (dingy back-room clinic, latex gloves, a cigarette). Ep8 SC14: full reveal, crisp lab coat, clean Mumbai lab. Never in the same frame as Rehan in S1.

## 9. ACP KAVITA RATHORE and police
- **ACP Rathore (~45):** tall, composed, hair in a low bun, raincoat over uniform (Ep8 SC10); plain-clothes kurta + blazer in the interview room (SC11). Never raises her voice.
- **Inspector Gill (~40):** Sikh, turban (dark blue), trimmed beard, pistol drawn in SC10.
- **Ms. Kapoor (~40):** Samreen's lawyer, sharp black blazer, file under her arm (SC11).
- **Constable Yadav (~45):** Ep3 statement scene; moustache, khaki, a cheap pen.

## 10. Minor cast (prompt-only, no reference lock)
| Character | Ep | One-line look |
|---|---|---|
| Professor Malhotra (~55) | 1 | Half-moon glasses, cardigan over a shirt, clipboard. |
| Mrs. Gupta (~60), landlady | 2 | Cotton sari, cardigan, steel tiffin. |
| Manager (~40) | 2 | Office shirt, lanyard, phone glued to ear. |
| Ramesh (~60), night guard | 2 | Muffler round head, old army-surplus jacket, transistor radio. |
| Dr. Bedi (~55), trauma surgeon | 2, 3 | Brisk, grey hair, white coat over scrubs. |
| Counsellor | 3 | Voice only (calm woman). |
| Gym coach (~35), Pune | 3 | Shaved head, rash guard, taped knuckles. |
| Mrs. Siddiqui (~54) | 1, 4 | Mohalla gossip; printed suit, cardigan, dupatta. |
| Dairy wala (~50) | 4 | Woollen cap, steel milk cans. |
| Maulvi Sahab (~65) | 4 | White beard, white kurta, prayer beads; played straight and respectful. |
| Tuition kids: Ayaan ~10, Zoya ~9, Kabir ~11 | 3–6 | School sweaters; Zoya with two plaits. |
| Van men: Javed, Kaalu | 6–7 | Shera Security uniforms (also crew). |

## 11. The yard crew (Ep7–Ep8) — visual distinction rule
Each guard must be identifiable in a 1-second torch-lit shot. All wear the Shera Security uniform; distinction comes from build, head and one accessory.
| Name | Weapon | Distinguishing look | Fate |
|---|---|---|---|
| Pappu | 12-bore | Very tall, bald, gold kada on right wrist | Beside the chair; first taken, dragged into the dark (SC07) |
| Kaalu | Pistol | Short, stocky, dark skin, woollen cap | Container stack (SC08) |
| Javed | 12-bore | Wiry, long hair in a band, beard | Container stack; blasts the empty container, taken (SC08) |
| Monty | Pistol | Young, spiky hair, earphone always in | Press side; runs for the stairs, taken (SC10) |
| Sukhi | 12-bore | Sikh, black patka, big build | Pincer shot (SC09); taken in the steam (SC10) |
| Raju | Pistol | Thin, pockmarked cheeks, cigarette behind ear | Pincer from the east shutter; taken in the steam (SC10) |
| Bablu | Pistol | Chubby, moustache, poncho (fence walker in SC05) | Pincer from the east shutter; taken in the steam (SC10) |
| Tony | 12-bore | Tattoo on neck, buzz cut | Catwalk; aims down into the steam, taken (SC10) |
| Gurmeet | Pistol | Sikh, grey turban, older (~50) | Last on the catwalk; fires blind, taken (SC10) |
Shera and Bunty: §5–6. Count lock: Shera + 9 guards + Bunty = 11; Rehan's "das aadmi" = Shera + 9.

## 12. Relationship map (knowledge-state lives in `CONTINUITY_LEDGER.md`)
- Subhan ↔ Samreen: college love, broken by blackmail, reunited Ep5–6, team in Ep8, parents in the epilogue.
- Rehan → Samreen: legal husband (nikah Ep2), separate rooms, video leash (Ep2 SC11); khula filed (Ep6 SC09 / Ep8).
- Rehan → Shera: employer; Shera's loyalty is professional, not personal.
- Juhi ↔ Subhan: friend, nurse, sister figure; no romance.
- Doc → Rehan: paid supplier; escapes.


## CULTURAL RULE (user, 2026-11-19)
Subhan, Samreen, Rehan, Daadi and family are Muslim. No namaste/joined palms, bindi, tilak, sindoor, mangalsutra, aarti or other Hindu marks/gestures. Samreen: a small natural mole high on the right forehead, NO bindi, no jewel at the forehead. Greetings: adab/salaam, hand on chest, nod.
