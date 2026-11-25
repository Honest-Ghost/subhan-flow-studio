# FACE GATE V001 (2026-11-18)

**Rule:** no still becomes a first frame, and no clip is approved, until it passes side by side against the locked pick for its look: eyes, nose, jaw, ears, mole, build, age. One age per prompt. Reject and redo anything that fails.
**Tool:** visual review of contact sheets made by `tools/face_gate.py` (pick on the left, two candidates to the right). **No face-embedding model is installed on this PC** (installed: opencv-python-headless 5.0, onnxruntime, torch, numpy, scikit-learn; no insightface/deepface/face-recognition weights). OpenCV's SFace recogniser would give a numeric similarity but needs a ~37 MB model download, which needs the user's OK. Until then the gate is visual only and no similarity numbers are claimed.

## Candidate look references (made free, from the locked pick; saved in `characters/looks/CAND_*`)
| Look | Pick | Candidates | My visual read (NOT yet approved by the user) |
|---|---|---|---|
| SUBHAN_COLLEGE_PLAID (23, plaid over grey tee) | SUBHAN_COLLEGE pick | v1, v2 | Both keep the lean face, high cheekbones, heavy brows, prominent ears, curls. v1/v2 look 23-25. Looks right. |
| SUBHAN_26 (26, light stubble, blue shirt, lanyard) | same | v1, v2 | Same face; stubble light; v1 reads slightly older than v2. Prefer v2. |
| SAMREEN_COLLEGE_LOOSE (24, loose hair, lavender kameez, sage dupatta) | SAMREEN_COLLEGE pick | v1, v2 | Mole on viewer's left, hoops, soft cheeks match; slightly more polished than the pick. v1 closer. |
| SAMREEN_COLLEGE_TRACK (24, bun, navy tracksuit) | same | v1, v2 | Mole and hoops kept; face a little leaner/older than the pick. v1 acceptable, flag. |
| SAMREEN_COLLEGE_HOME (24, loose braid, black tee) | same | v1, v2 | Not yet reviewed in detail. |
| SAMREEN_27 (27, loose hair, dusty-rose suit) | same | v1, v2 | Same face, a little leaner; reads 27, not 35. v1 acceptable. |
| REHAN | locked | — | Rehan held in every earlier clip (FACE_AUDIT_V001). No new look needed for Ep1. |

Sheets: `characters/looks/GATE_SUBHAN_PLAID_26.png`, `GATE_SAMREEN_LOOSE.png`, `GATE_SAMREEN_TRACK_v1.png`, `GATE_SAMREEN_HOME.png`, `GATE_SAMREEN_27.png`.

## Rejected for production
- `renders/S01E01/voice_test_v001/2E2_EN_R2V_v001_REJECTED.mp4`: reference-mode clip. Subhan and Samreen faces drift away from the locked picks, and the transcript is wrong ("The Wives Engineer"). **Reference mode is not used for production.**

## Why Subhan's face changed (finding)
1. In reference mode (character attached, no first frame) Veo redraws the faces; this is what the user saw in the r2v clip.
2. In first-frame mode the face inside a clip holds, but the face in the **still** drifts whenever hair, clothes or light differ from the pick (FACE_AUDIT_V001: 3A1, 3B, 4F1, 4G). Fix: one approved reference per look (above) and the gate.
3. The old lock text added a second age to scene prompts; fixed (ages now stated once).

## Numeric score (added 2026-11-18, `tools/face_score.py`)
Tool: OpenCV YuNet detector + SFace recogniser (cosine similarity), official OpenCV Zoo models in `tools/face_models/` (see ASSET_MANIFEST). **A similarity heuristic for AI faces, not proof of identity.** Scores are the best match of any face found against the pick's front or 3/4 face.

| Item | Score vs locked pick | Note |
|---|---|---|
| Subhan plaid v1 / v2 | 0.956/0.944, 0.922/0.941 | studio-pose sheets |
| Subhan 26 v1 / v2 | 0.922/0.910, 0.925/0.947 | v2 preferred and approved |
| Samreen loose v1 / v2 | 0.938/0.933, 0.940/0.920 | v1 approved |
| Samreen bun v1 / v2 | 0.922/0.917, 0.896/0.919 | v1 approved (flagged leaner) |
| Samreen home braid v1 / v2 | 0.949/0.921, 0.948/0.915 | approved |
| Samreen 27 v1 / v2 | 0.923/0.923, 0.931/0.945 | v1 approved (flagged leaner) |
| Control: other college options (Samreen _1, _2, _4) | 0.80–0.94 | same person, other renders |
| Control: Samreen PRE sheet (visually reads ~30+) | 0.90–0.92 | **the score does not catch ageing** |
| Control: different people (Rehan or Samreen vs Subhan) | 0.21–0.47 | |
| Clip mid-frames, good clips (Subhan 2G, 2E1, EN 2E1; Samreen 2F) | 0.47–0.66 | in-scene faces score lower than studio sheets |
| Clip mid-frames the audit called DRIFT/DIFFERS (Subhan 3A1, 4F1, 4G; Samreen 3A2, 4F2, 3F) | 0.49–0.69 | **the score does not catch these** |
| REJECTED reference-mode clip (Subhan / Samreen) | 0.36–0.43 / 0.41-0.43 | clearly lower |

**Thresholds chosen:** still vs pick (same studio pose) reject below **0.85**; clip mid-frame (25/50/75%) reject below **0.45**. Why: the lowest same-person studio render scored 0.80 and different people top out around 0.47; the one clip that visibly failed (reference-mode) sat at 0.36–0.43 while good clips were 0.47+. **Limit:** the audit's visual DRIFT cases (3A1, 4F1, 3A2, 3F) score as high as good clips, so the number only catches gross identity failure. Visual side-by-side review of contact sheets stays mandatory for every still and every clip.
