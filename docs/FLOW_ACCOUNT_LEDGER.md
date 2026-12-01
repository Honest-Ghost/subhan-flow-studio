# Flow account ledger

There are 4 Google AI Pro accounts, labelled **A, B, C and D** (about 1000 credits each). This file never holds emails or passwords.
Every character and shot below can be rebuilt on any account using only the files on this PC:
- the reference PNG listed for each character
- the identity text in `docs/bible/CHARACTER_BIBLE.md`, also mirrored in `C:\Users\Irfan\.flow-mcp\characters.json`
- the prompts in `episodes/S01E01/FLOW_SHOTLIST_V00x.json` and the first-frame stills in `renders/S01E01/frames_v00x/`

## Account A

**Flow project:** "Subhan: The Ghost Return" (project id 8a108534-5f05-46b0-9cc2-bae5e92ee1fe), plan PRO.

### Characters created in this project
| Flow character | Built from (file on PC) | Date | Status |
|---|---|---|---|
| SUBHAN | `characters/clean/CHAR_SUBHAN_PRESENT_REF_V001.png` | 2026-11-18 | Present-day test only (age 30 with moustache); not for college shots |
| SAMREEN | `characters/clean/CHAR_SAMREEN_PRESENT_REF_V001.png` | 2026-11-18 | Present-day test only |
| SUBHAN_COLLEGE | `characters/college/CHAR_SUBHAN_COLLEGE_REF_V001_PICK.png` (= option _3) | 2026-11-18 | LOCKED (user approved) |
| SAMREEN_COLLEGE | `characters/college/CHAR_SAMREEN_COLLEGE_REF_V001_PICK.png` (= option _3) | 2026-11-18 | LOCKED (user approved) |
| REHAN | `characters/rehan/CHAR_REHAN_PRESENT_REF_V001.png` (made in Runway) | 2026-11-18 | LOCKED (user approved option 1) |
| REHAN_PAST | `characters/rehan/CHAR_REHAN_PAST_REF_V001.png` (made in Runway) | 2026-11-18 | LOCKED |

### Generations
| Date | What | Model | Count | Credits before → after |
|---|---|---|---|---|
| 2026-11-18 | Face test v001: S01E01 2D, 2E, 3A (`renders/S01E01/facetest_v001/`) | Veo 3.1 - Fast | 3 clips | 788 → 728 |
| 2026-11-18 | College reference stills, 4 per character (`characters/college/`) | Agent mode, images | 8 images | 728 → 728 |
| 2026-11-18 | Rehan test sheets, 4 (`C:\Users\Irfan\flow-mcp-out\rehan_master_v001\`); not used, because Rehan moved to Runway | Agent mode, images | 4 images | 728 → 728 |
| 2026-11-18 | First frames for 2D, 2E1, 2E2, 3A1, 3A2 (`renders/S01E01/frames_v001/`, prompts in FRAME_PROMPTS.md) | Nano Banana 2.1, images | 6 images (1 rejected) | 728 → 728 |
| 2026-11-18 | Face test v002: 2D, 2E1, 2E2, 3A1, 3A2 + 1 re-roll of 3A2 (`renders/S01E01/facetest_v002/`, prompts in ANIMATE_PROMPTS.md) | Veo 3.1 - Fast, first-frame | 6 clips | 728 → 608 |
| 2026-11-18 | Lite test: 2E1_LITE_v001.mp4 (same frame and prompt as 2E1) | Veo 3.1 - Lite, first-frame | 1 clip | 608 → 598 |

**Outside Flow:** the Rehan references were made in Runway from the cloud side and used 220 Runway image credits (free plan; 243 left).


### Account A credit log, 2026-11-18 (exact readings from flow_status / the Flow page)
| Reading | Credits | Note |
|---|---|---|
| Start of Round 3 | 598 | Lite test (2E1_LITE) |
| After Devanagari failures | 448 | read after refunds of failed tiles |
| Right after the Studio restart (English tests done) | 408 | |
| Hindi decision time (after English clips 2D, 2F, 5B1, 5C2, 5G2, 4F1, 4G, 5I3, 5J2, 6D, 7C, 3A2 rejected take, voice tests, Hindi proof ×3) | **208** | read 2026-11-18 ~9:35 PM IST |
| Queued now: 11 Hindi clips (3A2, 7E1, 7E2, 8E, 8F3, 8H, 8K1, 9A, 10D3, 10E, 11B) | −110 expected | stop at ~60 left |
Earlier PROGRESS entries that said "~390 credits" were wrong; 208 is the figure from the Flow page. Rule: log the exact balance before and after every batch.


### CHECKPOINT 2026-11-18 ~10:30 PM IST (account A)
Balance read from the Flow page: **98 credits**. Queue empty; nothing in flight. All finished clips are on this PC (`renders/S01E01/clips_en/`, `clips_hi/`, `clips_v001/`, `voice_test_v001/`); verdicts in `docs/EP1_CLIP_MANIFEST.md`. Hindi clips made after the language reversal: 5C2 (proof), 3A2, 8E, 8F3 (2 takes), 8H (rejected), 8K1, 9A, 10D3, 10E, 11B, plus the 3 proof clips (30 credits).
Account A stays signed in; do not spend below about 60.

## Account B (label only, no email)
**Status:** not set up yet. Pack ready at `D:\Subhan The Ghost Returns\ACCOUNT_B_PACK\` (README_ACCOUNT_B.md). When the user switches: Claude logs the first balance reading here, recreates the 12 characters and voices from the pack (free), and submits `B_QUEUE.json` in tier order. Credit readings will be logged here before and after each batch.

## How to switch accounts without losing anything
Nothing the production depends on lives only inside a Flow account. Flow is just the renderer; the master copies are on this PC:
- Character looks: `characters/clean/`, `characters/college/*_PICK.png`, `characters/rehan/`
- Identity text: `docs/bible/CHARACTER_BIBLE.md`, mirrored in `C:\Users\Irfan\.flow-mcp\characters.json`, which is local and works with any account
- Shot prompts: `episodes/S01E01/FLOW_SHOTLIST_V002.json`
- Approved first frames and their exact prompts: `renders/S01E01/frames_v00x/` (FRAME_PROMPTS.md)
- Finished clips and their prompts: `renders/S01E01/facetest_v00x/` (ANIMATE_PROMPTS.md)
- What was done where, and the credit counts: this file

**Switch steps:**
1. **User:** in the Flow Chrome window, sign out, then sign in with the next account (B, C or D). Create or open a project named "Subhan: The Ghost Return" and leave it open. Claude never types passwords.
2. **User:** tell Claude "switched to account B".
3. **Claude:** runs `flow_status` to confirm sign-in, project and credits, and adds a new "Account B" section here.
4. **Claude:** recreates the Flow characters from the PICK files with the same names: SUBHAN_COLLEGE, SAMREEN_COLLEGE, REHAN, REHAN_PAST, plus the present-day ones when needed. This costs 0 credits and takes about 2 minutes.
5. **Claude:** continues from the next un-made shot in the shot list. Approved frames from any account are passed as local `first_frame` files, so shots look the same whichever account renders them.

Rule: every Flow output is copied into the project folder and logged here right away. Nothing is kept only in a Flow project.
| 2026-11-18 ~18:06 UTC | before 5A retry + 8A new composition | 38 (exact, flow_status) |

### 2026-11-18 late (coordinator go for 5A retry + 8A new composition)
Balance before: **38**. 5A retried twice (PNG, then JPEG): both failed at upload processing (not charged). 8A new composition: failed at Flow (not charged). Balance after: **38** (exact, Flow Studio badge, 11:53 PM IST). The user then said: no new generation; 38 credits stay for the audit; queue for account B is `episodes/S01E01/FLOW_QUEUE_V007_ACCOUNT_B.md`.

After 8A (-10) and 5A (-10) with 4A failing uncharged: expected balance **18** (not yet read from the badge). 4A failed 6 times in total, never charged.

### Account B (label only, no email)
2026-11-19 ~14:10 IST: first balance read from flow_status: **647 credits**, plan PRO, project open (empty). Studio B on port 8788.

Account B: 12 characters created with voices (SUBHAN_COLLEGE, SUBHAN_COLLEGE_PLAID, SUBHAN_26 Achird; SAMREEN_COLLEGE, _LOOSE, _TRACK, SAMREEN_27 Despina; REHAN, REHAN_PAST Algenib; AMMI Callirrhoe; SHERA Alnilam; SIDDIQUI Aoede). Balance 647 before the first batch.

B: 7E2 first attempt failed twice with "Audio generation failed" (refunded, pending); retried once with a compact dialogue-only prompt. Balance read 517 before the retry.

B balance read 347 after the redo batch (started at 647). Spent about 300 incl. earlier takes; failures refunded. 7E2 failed audio three times (all refunded).

B balance 317 before the pickup batch (7 clips planned, 70 credits).

### 2026-11-21 to 11-24 (account B, Studio 8787 after the device restart)
Balance read 277 on 2026-11-21 (before item 6), 247 on 2026-11-24 before the v5b batch. Spent: PK6R + SAD3-5 + SAD5 re-roll = 50; 8G, 8H0, 8J = 30; then 8K1R 10, SAD6-8 30, 8G2 10 (expected about 167 after). Studio 8788 (old B Studio) is not running; 8787 is attached to the signed-in Chrome.
2026-11-24: SAD9 + SAD10 = 20 credits (v6).
2026-11-24: v7 SC08 8 clips = 80 credits; SAD7R + SAD11 = 20 credits.
2026-11-25: v9 regen PK4R + 10D3R/10R1/10ER/10R2/10GR/10R3 = 70 credits; B balance 127 -> 57.
2026-11-25: v10 10S1-10S4 = 40 credits; B 57 -> 17.

### 2026-11-25 evening: account switch (labels only, no emails)
- The user switched the Chrome/Flow login on Studio 8787 (profile .flow-mcp) to **account A**: the account panel reads **1,050 credits (resets 24 Dec)**, PRO. A's project id is 8a108534-5f05-46b0-9cc2-bae5e92ee1fe (a different project from B's a8ff9db5...). Studio 8788 (profile .flow-mcp-B, started by me) is attached to **account B**: real balance **17** after the 40-credit v10 spend (the badge on 8788's page may still show a stale 127). 
- Rule from now: videos for the breakup re-shoots (v11) are paid on A; first frames (free images) were made on B because A's Flow Agent-mode toggle could not be switched on by the Studio (locator timeout), so every free frame batch for A goes through B (8788) and the finished JPEG is then used as the local first frame on A. Every spend below carries its account.
- v10 (40 credits: 10S1-10S4): account B. 

### Account A spend log (label only; started 2026-11-25 at 1,050)
v11 breakup re-shoots on A: 10S3R, 10S4R, 10U1, 10U2, 10U3 = 50; slap attempt 1 (10SA, 10SB; 10SC failed, uncharged) + 10U3R + 10U1R = 40; slap attempt 2 (10SA2, 10SB2; 10SC2 timed out, uncharged) = 20; attempt 3 (10SB3) = 10. Total 120 -> A reads 930. Ep1 cap this round 250 (120 used). Account B: 17 left, untouched since v10.
2026-11-25: A total spend 130 (breakup/slap); 10U3R2 re-roll 10 (unused).
2026-11-25: A reads 880 after v12 takes (10U2R, 10U3S, 10U3T, 10U3U, 10U3R2 = 50 more than v11's 120; 10S4R2 failed uncharged). Ep1 cap 250: 170 used.
2026-11-26: v13 clips 1X, 5A2, 12A (unused), 1X2, 12B = 50 credits; A reads 830; Ep1 round 220/350.
2026-11-26: v14 5A3 = 10 credits; A reads 820; Ep1 round 230/350.

### EP1 FINAL (2026-11-26)
Ep1 FINAL = v14 locked. Ep1 spend on account A since the account switch: 1,050 -> 820 = 230 credits (breakup/slap re-shoots and takes, v13 opening/scooty/ending, v14 scooty). Account B: 17 left. (Before that, Ep1 and all earlier work were on B and the first account: B started at 647 on 2026-11-19.) Balances now: A 820, B 17.

### 2026-12-02 Ep2 pre-production start (Account A, after `flow-mcp-subhan` Studio restart)
- **Active Studio:** Account A (`http://127.0.0.1:8787`, `~/.flow-mcp`, CDP `9333`), project `8a108534-5f05-46b0-9cc2-bae5e92ee1fe` ("Subhan: The Ghost Return"), plan `PRO`.
- **Exact balance reading (`flow_status` & `flowb.py status`, 2026-12-02 ~03:01 IST):** **870 credits** (composer: `Video · 360p · 15s crop_16_9 x1`). *(Note: +50 credits vs 820 logged on 2026-11-26, likely refund/credit adjustment; no new generations run today.)*
- **Gate 1 free image batches (`S01E02_sheets_b1`, `S01E02_sheets_b2`, `S01E02_sheets_b3`, `S01E02_sheets_loc`):** 18 free Nano Banana 2 stills generated (`credits: 0` each: 11 character/costume/prop sheets + 7 location stills, plus 1 local Daadi reference crop `source_crop_ammi_front.png`; zero paid credits deducted).
- **Post-Gate 1 balance reading (`flow_status detailed=true`, 2026-12-02 ~03:57 IST):** **870 credits** (0 spent).
- **Existing Flow characters in Account A (`flow_characters`):** `SIDDIQUI`, `SHERA`, `AMMI`, `SAMREEN`, `SUBHAN_COLLEGE`, `SUBHAN`, `REHAN`, `REHAN_PAST`, `SAMREEN_COLLEGE`.
- **Episode 2 credit estimate (not yet approved):** 24 clips × 20 credits (Omni 1.2 Flash, 360p, 15 s) = **480 credits** first pass (stop at ~60 left on Account A -> ~810 spendable on A before switching). No video generation until owner sets the cap.
