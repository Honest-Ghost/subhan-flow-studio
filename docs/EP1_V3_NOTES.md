# EP1_v3 notes (2026-11-20)

File: `renders/S01E01/EP1_CUT/EP1_v3.mp4` (v2 kept). 7.60 min, 1280x720, -16.1 LUFS, true peak -1.2 dBFS. Cuts list: `EP1_v3_cuts_list.md`. Stems: `EP1_CUT/stems_v3/`.

## Added since v2
Seven pickups (all passed face, cultural and text checks): hands-only typing insert (replaces the face version because Subhan is presumed dead), Subhan watching the rope climb, Rehan on the balcony, Samreen climbing the terrace stairs (first 4.6 s only: a long earring appears later), the dairy lane, a Lodhi Garden wide, Samreen arriving at the bench.

## Still missing: 5J1 (Subhan: "अच्छा आदमी है।")
Needed so Samreen's "हाँ, सब यही कहते हैं" has something to answer (see `docs/EP1_GAP_5J_DIAGNOSIS.md`). Three attempts, none charged: generic failure; a 12 min Studio timeout; then the Studio could not find the "Agent" button because Flow replaced it with an icon labelled "Flow Agent" (spark_off). Fix needed in `C:\Users\Irfan\flow-mcp\src\flow.ts` lines 800 and 1334 (and the compiled `dist\flow.js`): match the button name `/^(Flow )?Agent$/`, then restart the B Studio. Not done without the owner's OK because restarting the Studio may close the logged-in Chrome window. The first frame (face-gated 0.84) and the prompt are ready in `FLOW_QUEUE_V009_PICKUPS.json` (shot 5J1).

## Still confusing on a fresh watch (not fixable by editing)
1. The 5J2 reply with no setup (needs 5J1).
2. Time cards "7 YEARS AGO / 4 YEARS / 3 YEARS LATER" read as arithmetic (needs the user's wording).
3. 5G2 to 5I1: the kitchen wall changes from green to cream.
4. 6D: the monitor shows a "Samreen" portrait label.
5. Length: 7.6 min against the 5-6 min target.
6. The synthetic score is a placeholder.

## v3b update (2026-11-20)
- 5J1 generated (account B, 10 credits, passed) and inserted between 5I3 and 5J2: the exchange "Accha aadmi hai." / "Haan. Sab yahi kehte hain." now plays complete. Gap diagnosed in `docs/EP1_GAP_5J_DIAGNOSIS.md` is closed.
- Length: owner relaxed the 5-6 min target ("extend as much as you can, without wasting credits"). Nothing is cut for length; 3F, 4C/4D, 5I1/5I3 stay. Free edit-based breathing room only.
- Breakup montage (user-instructed): SAD1 + SAD2 (20 credits, one attempt each, both passed) follow 10I, before the THAT NIGHT card. Generated at normal walking pace, slowed 2x in the edit (ffmpeg setpts + minterpolate mci, 24 fps, clean). About 31 s of silent room tone with no score, kept clean for the user's breakup song (see `docs/EP1_SONG_SLOTS.md`). The synthetic score stops at the end of 10I and resumes at 11A.
- Build: `EPVER=v3b` -> `EP1_CUT/EP1_v3b.mp4`; v2 and v3 kept.
