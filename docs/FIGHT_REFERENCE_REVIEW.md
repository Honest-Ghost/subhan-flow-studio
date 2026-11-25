# Fight & Entry Reference Review

**Date:** 2026-11-17 · **Folder reviewed:** `Fight scene reference song and fight inspiration/` (4 files)
**Method:** frame contact sheets and audio loudness profile, extracted with ffmpeg. Every file was viewed.

## 1. What the files are

| File | Length / format | Content (identified from frames) |
|---|---|---|
| `Subhan Entry.mp4` | 62.8 s, 720×400 | A scene from *The Batman* (2022): the painted-face gang on a subway platform, the hero walking out of the dark, a boots-in-puddle insert, then the first takedown. Carries a fan-channel watermark. |
| `Subhan Entry song sync.mp4` | 24.8 s, 720×1280 vertical | A fan edit of the same scene, red-graded and cut to music. |
| `Subhan and bane fight.mp4` | 21.0 s, 704×400 | A scene from *The Dark Knight Rises*: the brute and the hero in a dark hall full of practical lights, ending on a close-up of a masked woman. |
| `Batman and Bane Fight background complete music.mp4` | 44.5 s, 720×400 | A montage of the Nolan Batman trilogy over that film score. |

## 2. Rights: what these can and can't be used for

- **OK:** private reference for mood, pacing, lighting and staging grammar. This is how real productions use reference reels.
- **Not OK:** using the music in our episodes; recreating shots one for one; feeding these frames or clips into Flow, Runway or any other generator as references. A reference image steers the output toward that actor, that suit and that frame, which breaks both the IP rule and our own character locks.
- **Update 2026-11-17:** the user states they hold reuse rights for the **remix audio** in two of these files. Those audio tracks are now approved for the edit (see `ASSET_MANIFEST.md`). The **video** in all four files stays reference-only. Keep the licence document on file for the release gate; platforms' automated content matching may still flag the underlying melody, so the licence needs to be at hand to dispute a claim.
- These files stay in their folder. They are not copied into `assets/` and never get an asset ID.

## 3. What to take from them (staging grammar, not copies)

### From the entry clip → Ep7 SC05 (blackout and reveal)
1. **The audience waits a long time.** Loudness stays low and flat for ~24 s, then lifts at ~24–25 s when the walk begins, and holds high after. **Target: ~45–60 s from the power cut to the silhouette reveal.** The treatment currently compresses this.
2. **Cut each footstep to a reaction.** Step, guard's face, step, torch beam shaking, step, Shera's eyes. The fear comes from the guards, not from the hero.
3. **One low insert of the boots** landing in water. We already have rain leaking through the roof sheets; add puddles on the hall floor as a continuity lock.
4. **The hero stops and lets them come to him.** Stillness reads as confidence. The first attacker gets one decisive move, not a flurry.
5. **The gang reads as a group with a leader.** Our Shera plays that role. Rehan stays above, in the control room.

### From the vertical sync edit → marketing, not the episode
- Hard red grade and cuts on the beat suit a **9:16 teaser**. That's a separate deliverable after the episode is cut. The episode keeps the approved palette (hard shadows, sodium orange, cold blue backlight).

### From the brute fight clip → Ep7 SC12–13 and Ep8 SC01–04
1. **A wide master with backlight.** Dozens of small practical lights behind the fighters, haze, water spray. Silhouettes stay readable even when faces are dark. That matches our "readable geography" rule. **Add to the yard bible:** a string of caged work lamps along the catwalk, plus roof leaks.
2. **The brute walks; the hero rushes.** The brute's patience reads as power. Use this for Rehan in the mask.
3. **The woman's close-up behind bars** is a good grammar for Samreen. In Ep8 SC02, frame her through the catwalk railing or the container gaps while she's freeing herself, before her entry.

### From the trilogy music montage
- Mood only: low brass and strings, a ticking pulse, very few melodic notes. See the score brief.

## 4. One change I recommend to the treatment: the boots are real

Treatment Ep7 SC05 currently makes the boots on the catwalk a **decoy speaker**. Having watched your reference, that undercuts the moment you care about most. In the reference, the walk is the hero's.

**Proposed fix (keeps the realism):** the boots are Subhan's real steps on the hall floor, walking in the open. Only he can see (low-light lenses); the guards' torches are blinded by smoke and the strobe. The strobe reveals him **for real**. When the strobe dies and they open fire, they fire at where he *was*: he's already moving to cover in the dark. The decoy speaker is cut.

This keeps rule 3 (sound before face), rule 16 (gunfire is dangerous: they nearly hit him), and makes the iconic image genuine. **I've made this change in the treatment.** Tell me if you'd rather keep the decoy.

## 5. Music plan

### 5a. Licensed remix cues (user-supplied)
| Cue | Asset | Placement | Fit notes |
|---|---|---|---|
| M7.1 "Andhera" | MUSIC_REMIX_SAJAN_FULL_V001 from 0.574 s (set 2026-11-18 from the user's new reference edit; see `audio/fight/FIGHT_EP7_HIT_MAP_V001.md`, which supersedes the timing notes in this row) | Ep7 SC05, from the first boot step to the strobe reveal and "Maaro" | The track's loudness lifts at ~11 s and peaks ~16 s and ~22 s. The full SC05 build is 45–60 s, so the first ~25–35 s (power cut, generator dying, torches) runs on Foley and room tone only, and the track enters with the first footstep. Strobe reveal lands on its peak. |
| M8.2 "Saath" | MUSIC_REMIX_SAJAN_FULL_V001 from 3:20.8 (44.5 s) | Ep8 SC06–SC08, coordination to lockout | ~2 min scene vs 44.5 s track: use it for the final coordinated phase (Samreen's override line → lockout), and cut to silence on the lockout for the moral choice. |

### 5b. Original score for the remaining cues

| Cue | Where | Length | Brief |
|---|---|---|---|
| **M7.2 "Saaya"** | Ep7 SC06–SC10 | ~3 min | A ticking pulse in 4/4, around 110–120 BPM (to be set with the cut). Percussion is metallic (pipe, chain, tin), matching the yard. Drops out completely during the shotgun hit. |
| **M7.3 "Mask"** | Ep7 SC12 | ~45 s | No melody. The mask's mechanical breath *is* the rhythm. A low choir pad. |
| **M8.1 "Billi"** | Ep8 SC04 | ~20 s | One sharp metallic hit on the rope crack. A fast, light string ostinato, different in colour from Subhan's theme. |
| **Theme seed** | All | — | Build from the "Phiki Chai" melody (Ep1). A slowed, minor-key fragment of it becomes Subhan's theme. That ties the action score to the love story, and it's ours. |

Tempos are a starting proposal, not measured from the reference. The final tempo is set to the edit.

## 6. Follow-ups
- Treatment updated: Ep7 SC05 (real boots, longer build) and Ep7 SC09 (decoy line removed).
- Yard location bible must include: puddles on the floor, roof leaks, caged work lamps along the catwalk, haze.
- When Ep7 is storyboarded, the SC05 shot list will follow the step → reaction rhythm in Section 3.
