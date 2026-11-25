# EP1 edit diagnosis: why v1 felt like a recap (2026-11-19)

The user rejected EP1_v1 ("a kid merged clips in random order, a recap, story in fast forward, no music, no effects"). This is an honest look at why, from the cut points (`renders/S01E01/checks/cuts/`), per-clip speech timing (`EP1_CUT/analysis.json`) and the story file.

## Order check
The cut order matches `docs/STORY/EP01_WAADA.md` exactly (62 of 62 items, same relative order, nothing missing or extra). The problem is **not** the order of shots. It is how they are cut and what is missing between them.

## Why it felt like a recap
1. **Every shot is the same size of unit.** 48 of the 56 clips run the full 7.9 s and the average is 7.3 s. Shot lengths never vary, so there is no rhythm, only a metronome.
2. **Every cut lands on a line start.** 24 of the 38 speech clips begin speaking in the first 0.4 s. v1 cut hard from the end of one line to the start of the next, so nobody ever reacts, listens or breathes. A real edit lets the next line begin under the previous picture (J-cut) and lets the last word ring out over the listener (L-cut).
3. **No geography.** Scenes are told in 2-5 close or medium shots with no establishing shot, so the viewer is told who is talking but not where they are or who else is in the room. The worst cases: scene 5 (lane, door, living room, kitchen in nine clips), scene 8 (room to terrace with no walk between), scene 10 (a garden we never see until the faces).
4. **No sound design.** v1 had room-tone hiss and nothing else: no score, no layered ambience, no foley, no bridges. Each clip's own Veo ambience jumped in level and character at every cut, which is exactly what makes a cut feel like a splice.
5. **Abrupt scene changes.** Scene changes were 0.5 s dissolves or a card, with no sound carrying across.
6. **Confusing time cards.** "7 YEARS AGO", then "4 YEARS", then "3 YEARS LATER" read as arithmetic the viewer cannot do. The story file's intent (college, then the later years) is never stated on screen. This needs the user's word to change (the cards are in the locked story).
7. **Continuity breaks that make it feel assembled:** the green kitchen (5G2) becomes a cream kitchen (5I1-5J2); 7C is cool dusk and 7E1/7E2 are warm gold; 11B ends where 11C begins.
8. **Uniform coverage.** Many consecutive shots are the same two-shot or close-up, so the eye gets no change of scale.

## Scene by scene
| Scene | What v1 did | What is missing (needs footage) | What the edit can do |
|---|---|---|---|
| SC01 cold open | five hard cuts, the horror hook has no sound but hiss | none | tick, heater hum, heartbeat, low drone, soft stair foley; the photo (1F) alone on a quiet theme |
| SC02 lab | five 8 s dialogue shots back to back | an establishing wide of the lab | settle hold on entry, J-cuts on the exchanges, lab fan/hum bed, warm light score |
| SC03 canteen | canteen, then board, then a bedroom | canteen wide; a bridge into her room | crowd bed bridging into the next scene, music carries the jump |
| SC04 rope | announcer, shout, three rope shots, steps | Subhan's reaction to the rope; steps establishing | hall ambience, pulse rising through 4C-4D, release at the landing, tender theme on the steps |
| SC05 neighbours | nine clips across three rooms | Rehan's close watching from the balcony; a hallway/room establishing | lane to home bed change, warm to menace score, heartbeat under Rehan |
| SC06 | one shot | none | cold pulse, office hum |
| SC07 ring | cool-to-warm light mismatch | ring close-up (made from 7C, free) | warmed 7C, theme swells on the promise |
| SC08 parapet | room, terrace, no walk | Samreen climbing the stairs | heartbeat building to the wrist grab, music drops out for "Haan" |
| SC09 morning | gossip, then four single-speaker shots | dairy lane establishing; Daadi's room establishing | sparse sad piano, silence for the cough |
| SC10 garden | faces only, never the garden | Lodhi Garden wide; Samreen arriving | birds and wind bed, minor theme, swell on the ring |
| SC11 | duplicate frame at the 11B/11C join | none | wind, low drone, a slow swell on the reveal |

## What v2 changes (edit-only, zero credits)
- Shot lengths now vary (1.9 s to 7.9 s); each out point is the end of the line plus a reaction hold.
- Hard cuts inside a scene, J-cuts where the next line starts at once, a 0.7 s settle hold when a scene opens, a freeze tail on the last shot, 0.8 s dissolves on place changes.
- A continuous synthesized score (recurring theme, pad, drone, heartbeat) that rises and drops with the story, ducked 10 dB under speech.
- Scene-specific ambience beds with 1 s bridges across scene changes, light foley (steps, clock, riser and boom at each card, cough) and a mild per-scene grade.
- Stems are separate in `renders/S01E01/EP1_CUT/stems/` (dialogue, ambience, foley_fx, music) so the music can be replaced.

## What only more footage or a licensed score can fix
- The missing establishing shots and reactions above. A lean pickup list of 7 clips (70 credits; Account B has 317): (1) Subhan typing the "machine ki doctor" message, (2) Subhan reacting to the rope climb, (3) Rehan watching from the balcony, (4) Samreen climbing the stairs to the terrace at night, (5) the dairy lane with Samreen approaching with the milk can, (6) Lodhi Garden wide with Subhan waiting on the bench, (7) Samreen arriving at the bench. Not generated; waiting for approval.
- The time cards (needs the user's word).
- The synthesized score is a placeholder: piano-like tones, pads, a drone and a heartbeat. A composed or licensed score will always beat it. I cannot judge it by ear, only by measurement.
