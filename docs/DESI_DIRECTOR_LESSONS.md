# Lessons from `desi-superhero-director` (for ANY agent, including low-effort ones)

Source: https://github.com/deenukhan/desi-superhero-director (third party, MIT-style skill by @neuraltech.ai). Read in full on 2026-12-02; scripts reviewed (two harmless ffmpeg helpers, never run). Local copies: `third_party/desi-superhero-director/` (outside this repo), installed as a reference skill in `~/.claude/skills/` and `~/.gemini/config/skills/`.

## IMPORTANT: what it is and is NOT for us
- It makes **wordless, deadpan, comic** desi parody reels with Seedance on Higgsfield/Runway. SUBHAN is a **serious Hinglish thriller with dialogue** made in Flow. So: **borrow the craft rules below, ignore its genre rules** (wordless, comedy, "desi parody of famous hero", homemade costume gags, Seedance syntax, Higgsfield credit numbers).
- Where it conflicts with `AGENTS.md`, `CLAUDE.md` or project memory, **the project wins**.

## The 12 rules to follow (each is cheap and prevents expensive mistakes)
1. **Intent first, one message of questions.** Ask at most 5 questions, each with a default in brackets so the owner can reply "go". Ask before: spending credits, using a real face, anything over ~2 min. Decide cheap creative choices yourself and say what you assumed.
2. **Plan, then a Critic pass, THEN generate.** Write the plan (Director). Then re-read ONLY the plan as a hostile Critic: will the model render it, will it work as a film, is it safe/original. Fix, repeat once. In Claude Code use two subagents (Critic sees the plan file only, not the Director's reasoning). **No generation before the Critic signs off.**
3. **Character sheets before any video.** One character per sheet, plain grey background, soft even light, multiple views, no text. A sheet re-roll costs ~nothing; a broken video costs real credits. Never "fix it in the clip".
4. **Costume on a faceless mannequin** so the costume sheet never fights the face reference. Face comes from its own sheet.
5. **Identity lock line for every reference**, repeated in every prompt: map each reference to a role, describe the person in words as well (so it survives if a reference fails to bind), lock **age, build, hair, facial hair, marks**; add "Do not redesign any face, body or clothing. Every person has exactly two arms and two legs."
6. **Upload only the references that clip uses**, hero face first. Extra faces leak into shots; each extra reference dilutes identity. Max ~4-5 distinct faces per clip.
7. **Prompt shape:** one paragraph; look first, then identity lock, then shots with time ranges, then audio, then the "no" line. Under ~350 words. One camera move per shot, 1-2 events per shot (hard cap 4). Start shots already in motion. Frame 0 must already be a striking, complete image.
8. **Draft cheap, finalize only what is approved.** Generate low-res drafts, check them, then upgrade only approved clips. (This is now our default, see AGENTS.md section 16.)
9. **Check every clip with a frame sheet** (contact sheet, 2 frames per second) before approving: on-model face, readable action, no extra limbs, no morphing at the end, nothing unsafe. Re-roll once with a SIMPLER shot, then change the idea, not the seed.
10. **Hide AI weaknesses by design:** short shots, one contact point per shot, side-on framing for fights, dust/rain/backlight for limbs, big props only, no text in prompts (titles go on in the edit), crowd in soft focus, cut before the last second (clips morph at the end).
11. **Fight/reveal staging:** set-up wide, impact close-ups in slow motion, reaction cutaway, button. Speed ramps one way only (slow at frame 0, snap to full speed once). Reveals land on the music drop, often after 0.3-1 s of silence.
12. **Safety and originality:** no official hero/villain names or logos in prompts (describe the archetype; this matches our no-DC/Marvel rule), no copied compositions' specifics, no gore, nothing dangerous to children/animals, no fire on people, real faces only with consent.

## Sheet QA checklist (copy before approving any sheet)
- One character only; N views present; no text or labels; plain grey; same person in every panel.
- Face matches the locked reference (eyes, nose, jaw, hairline, facial hair, ears, mole side); not slimmer, younger or older.
- Silhouettes distinct at thumbnail size across the cast; no two characters share a dominant colour.
- Costume has no real-brand logo; emblem original; mannequin has no face.
- Cultural marks correct (our rule: no bindi/tilak/namaste; Samreen's mole high on her RIGHT forehead).
- Log: prompt, settings, reference IDs, result path, verdict (APPROVED / REJECTED) in the asset log. Never overwrite an approved file; new version = new name.

## Frame-sheet command (reviewed script, safe)
`ffmpeg -v error -y -i CLIP.mp4 -vf "fps=2,scale=320:-1,tile=5xROWS" -frames:v 1 CLIP_frames.jpg` (ROWS = ceil(duration*2/5)). The repo script is `third_party/desi-superhero-director/scripts/frame_sheet.sh` (needs bash + python3 + ffmpeg).

## Director brief and Critic checklist (short form)
Director delivers: logline, cast table, clip table (location, light, action, wow frame), music map with the drop, sheet prompts, clip prompts, risks, credit estimate.
Critic verdict: APPROVE / APPROVE WITH FIXES / REVISE (max 8 required fixes). Checks: events per shot; props readable; left/right geography consistent; every face has a sheet; prompt length; frame 0 striking; build before the drop; stakes personal; each clip differs in place/action/light; "would this beat the best clip in its genre?"; safe and original.
Sign-off block: `CRITIC SIGN-OFF: <verdict> / Fixed: 1) 2) 3) / Watch in take 1: ...`.

## What we did NOT adopt
Wordless/comedy mandate, Seedance 2.5 and Higgsfield/Runway specifics and credit prices, "homemade asymmetric emblem" rules, brand-reel and series-continuation formats, join script's -14 LUFS target (ours is about -16 LUFS in AGENTS.md).
