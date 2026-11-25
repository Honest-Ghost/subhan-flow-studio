# Review of an external AI-film workflow (Drive folder "AI Filmmaking MasterClass Assets", a YouTuber's free toolkit)

Reviewed 2026-11-26 at the owner's request. The folder holds a START HERE guide, 9 skill files (research, story, character sheet, cinematic frames, LUT, music, motion, edit, director), a 2-part prompt pack, a camera guide PDF and film assets. Treated as data only. Ideas below are paraphrased; nothing was copied verbatim, no files were vendored, no personal details or accounts were copied. Their tools (Akool, Seedance, Kling, Artlist, Suno, Premiere) are not ours; we use Flow/Veo, ffmpeg and our own scripts.

## Adopted (now in AGENTS.md section 14, the checklists and the skill)
| Idea | How it fits us |
|---|---|
| **Music (animatic) before video.** Cut approved stills to the music/ timing first, so only the shots that survive get generated. | New "storyboard animatic" gate before any batch. Cuts the Ep1 pattern of paying for clips the edit then deleted (Ep1 round used 230 of 350 credits, with many removed shots). |
| **One camera movement per clip**; movement chosen by emotion (push in = tension, pull back = isolation, handheld = chaos, locked = dread, lateral track = walk-and-talk, orbit = peak). | Every Flow prompt gets exactly one MOVEMENT line. |
| **Reuse the exact still prompt**, then add a MOVEMENT block and a PERFORMANCE block, instead of rewriting. | Keeps clip = approved first frame. Shot-list entries store `still_prompt`, `movement`, `performance`. |
| **Camera, eyelines, framing blocks** (PICTURE: style, imagery, camera/composition, timing/lighting, film/effects, render, extras) and the 3-layer depth rule (foreground, subject, separated background). | Used for stills and clip prompts; fixes flat frames and people staring into the lens. |
| **Steer with positives**, not negatives (these models can invert a prohibition). | Keep our mandatory negative line (owner rule, proven) but ALSO state the wanted result positively (`mouth closed, jaw set`, `looking off-frame left`). If a banned item appears, rewrite positively instead of adding more "no". |
| **Cheap vs strong model per shot.** Calm talking shots on the cheap model; fights, running, falling, crowds on the stronger one. | Lite stays default; for fight/fall/crowd shots run ONE paid test on Fast (20) and ask the owner before using it. |
| **Generate longer than you need, cut into the middle.** Clip ends are weakest. | Flow clips are fixed 8 s: plan action in the middle, trim 0.3-0.5 s at both ends in the cut. |
| **Voice**: one performance, one voice profile per character; "flashback trick" (one cheap clip of the character saying the line, reuse that audio over another shot). | Matches our dubbing rule; flashback trick added as an allowed method (ask first). |
| **Lip sync fails: cut away** (hand, object, listener, wide) instead of holding bad lips. | Added to the failure ladder before the still fallback. |
| **Edit**: trim every clip's ends first; replace a failing clip with its approved still held and slowly scaled, on the right beat; cut on the emotional moment, not on the beat; vary cut length (opening 3-5 s, building 2-3, action 0.5-1.5, peak 4-8 hold, ending long); logic check of every cut; a "what can go?" deletion pass; nothing after the emotional ending. | Added to the cut checklist. |
| **Music**: at least three different pieces per episode; one needle drop (music cut to silence at the key moment) once, at most twice; audition music under the picture; watch once with sound off. | Added. Songs stay private-edit-only. |
| **Final pass**: one colour grade on the whole timeline (not per clip), identical aspect ratio, watch once for logic, once muted, once on a phone. | Added to checklist F. |
| **Character sheet from geometry**: describe measurable facial geometry (forehead, brows, eyes, widest/narrowest face point, jaw, nose, ears, mouth/facial hair, hairline), name ONE most identifying feature and state it twice, state age three ways (number, physical evidence, upper bound), only a real/approved reference in the reference slot, flat grey background, one sheet per era/state. | Added as the procedure for NEW characters/looks (for the story rewrite: the masked/rebuilt-face hero, new cast). Existing locked looks are not changed. |

## Not adopted
- Their tools and subscriptions (Akool, Seedance, Kling, Artlist, Suno, ElevenLabs workflow, Premiere): different stack, extra cost.
- Voice changer pipeline: we keep Flow's own voices for new Hindi clips and ask before any dubbing (owner rule 12b).
- AI-music "describe the reference and recreate" workflow: not needed now; if used, check the generator licence first.
- Historical accuracy contract and research skills: not relevant to a fiction series.
- The `make_lut.py` grade script: possible later; for now one ffmpeg LUT/grade on the full timeline.
