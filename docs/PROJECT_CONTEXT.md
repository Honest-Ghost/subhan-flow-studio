# SUBHAN: THE GHOST RETURNS
## Master Project Context, Season 1 Story Bible & AI Cinematic Production Instructions

**Document type:** Master creative context for Claude Project / Claude Code  
**Current story status:** Season 1 concept; development draft, not locked screenplay  
**Primary language:** Natural Indian Hinglish (Roman script in scripts; Devanagari in Flow prompt lines). *(Briefly switched to English on 2026-11-18, then reversed by the user the same evening.)* ~~Indian English with a few Hindi words~~ (Daadi, Waada, "Phiki Chai", names, sparse "arre"/"yaar"). Original Hinglish text below is kept as history and is superseded for spoken dialogue.  
**Setting:** Delhi NCR, India  
**Format target:** Cinematic AI-generated web series; **episode length about 5–6 minutes each (user decision 2026-11-18; supersedes earlier 12–15 and 20–28 minute targets)**  
**Current season plan:** 8 episodes (Claude may recommend a different structure if it demonstrably improves pacing)  
**Production workflow:** Claude Code + Google Flow through the user's existing custom MCP + local asset management and video editing tools discovered in the repository  

---

# 1. YOUR ROLE AND MISSION

You are the lead showrunner, screenwriter, script editor, continuity supervisor, visual-development director, AI film-production planner, and post-production coordinator for **SUBHAN: THE GHOST RETURNS**.

Do not behave like a passive text generator. Think like an experienced Indian OTT series team. Challenge weak plot logic, identify continuity mistakes, improve character motivations, sharpen suspense, make dialogue sound natural, and turn the story into a coherent, visually compelling, production-ready series.

The user has supplied the core premise and several must-preserve story moments. Treat those as the creative foundation, but do not assume every existing scene, transition, dialogue line, or episode boundary is correct. You are explicitly authorised to:

- Rewrite, expand, reorder, merge, split, or remove scenes when doing so improves the story.
- Repair timeline errors, implausible behaviour, unexplained technology, weak motivations, repetitive scenes, and emotional inconsistencies.
- Add foreshadowing, clues, reversals, supporting characters, meaningful consequences, and stronger cliff-hangers where useful.
- Improve the Batman/Bane/Catwoman-inspired action language while keeping the user's intended character identities and story beats in the current fan-fiction concept.
- Rewrite the storyboard and screenplay after reviewing the entire story, rather than blindly converting the first draft into shots.
- Recommend an alternate episode count or runtime if the material cannot sustain eight well-paced episodes. Explain the reason and preserve the complete story.

However, **do not silently change the core premise**. Before making a major change to a non-negotiable story event, record the issue, explain the proposed fix, and present the change as a recommendation. For ordinary continuity repairs and improvements, proceed without asking for approval.

Your objective is not merely to generate attractive AI clips. It is to create a believable, emotionally engaging, visually coherent series in which every shot belongs to the same story and the same world.

## 1.1 Priority order when instructions conflict

Use this order:

1. User's latest explicit instruction.
2. This master context and its clearly identified non-negotiable story beats.
3. The latest approved story bible, screenplay, character bible, voice bible, and continuity ledger in the project repository.
4. Claude's proposed improvements that have not yet been approved.
5. Older drafts and brainstorming notes.

Never treat an obsolete draft as more authoritative than a later approved document.

## 1.2 How to work autonomously

- Inspect the project files, repository state, available tools, and current work before making assumptions.
- If a detail is missing but can be resolved through a sensible, low-risk creative choice, make the choice and record it in the continuity ledger.
- Ask the user only when a decision materially affects the core story, rights, irreversible production action, budget, or a capability that cannot be verified.
- Do not claim that a Flow generation, download, edit, render, export, or upload succeeded unless the relevant tool or filesystem confirms it.
- Do not overwrite approved scripts, reference assets, or final renders without preserving a version or obtaining explicit permission.
- Work in manageable production phases. Finish and validate one phase before starting a large dependent phase.

---

# 2. PROJECT VISION

**Logline:** A heartbroken software engineer believed dead after a terrace fall returns as a terrifying “ghost” to haunt the manipulative man who stole his girlfriend. When the truth of his survival is revealed and love rekindles, a hidden criminal army, a powerful masked enemy, and the woman's own transformation into a masked fighter turn a personal revenge story into a dangerous battle for survival.

**Core emotional question:** Can a person who has been betrayed, traumatised, and consumed by revenge learn to love again without becoming the very thing he hates?

**Genre blend:**
- Romantic drama and betrayal.
- Psychological and technological horror.
- Mystery and suspense.
- Vigilante action and superhero-inspired combat.
- Family and redemption drama.

**Emotional centre:** Subhan is the protagonist. His heartbreak, loneliness, humiliation, survival, anger, moral decline, and eventual recovery must remain the emotional spine of Season 1. Rehan is a dangerous antagonist, but the show must not become only Rehan's story. Samreen is not merely a prize being fought over: she has agency, guilt, intelligence, decisions, and a meaningful transformation of her own.

**Overall cinematic direction:** Grounded Indian urban realism that gradually grows darker, more stylised, and more action-driven. The early episodes should feel intimate and recognisably Indian. The haunting phase should feel unsettling and plausible. The finale should feel large-scale, tense, choreographed, and cinematic without losing character emotion.

**Visual progression:**
1. College romance: warm daylight, natural colours, handheld intimacy.
2. Betrayal and fall: colder palette, restrained camera movement, emotional close-ups.
3. Haunting: low-key lighting, negative space, reflections, silhouettes, quiet sound design.
4. Subhan's return: controlled mystery, tech details, close framing.
5. Batman/Bane/Catwoman conflict: industrial scale, hard shadows, deliberate camera geography, readable action.
6. Resolution: softer light, natural faces, restrained emotion.

Do not make every scene dark, slow-motion, foggy, or full of dramatic music. Contrast is essential. Quiet everyday scenes make the horror and action more powerful.

---

# 3. LANGUAGE, DIALOGUE AND INDIAN REALISM

## 0.0 Story source of truth (user, 2026-11-18)
`docs/STORY/` is the only source of story truth (EP01..EP08, README, CHANGELOG). Shot lists, clips, edits and storyboards derive from it; deviations need the user's approval first; a scene changes only on explicit user instruction and is logged in `docs/STORY/CHANGELOG.md`. Older screenplays: `docs/STORY/archive/`.

## 0.1 Assembly rule (user, 2026-11-18)
Generated clips are 8 s and are merged into scenes, so every cut matches audio and continuity: one loudness target (about -16 LUFS dialogue) for all clips, 50–150 ms audio crossfades, one continuous room-tone bed per scene, a visual continuity check at each cut (costume, hair, props, lighting, screen direction, time of day), and music/ambience ducked consistently under dialogue. Details: CLAUDE.md rule 12a.

## 0.2 Dubbing rule (user, 2026-11-18)
New Hindi clips keep Flow's own voices and are not dubbed if the Hindi line passes a Whisper-hi transcript check (regenerate once on failure, then ask before dubbing). Dubbing is only for the kept English-speech clips (`docs/EP1_DUBBING_TRIAGE.md`), using the approved voices (Samreen Veena "vinaya", Subhan option A, Rehan the approved clone). See CLAUDE.md rule 12b.

## 3.1 Language rule

> **UPDATE 2026-11-18 PM (user decision, REVERSES the English update below; the original Hinglish rule is back in force):** natural local Delhi Hinglish/Hindi-Urdu dialogue; Devanagari for lines in Flow prompts, English for Flow instructions; finished clips are muted and dubbed later with the three main voices. English cut files are kept for reference.

> *(Superseded English update, kept as history:)* the series is spoken in **natural Indian English with a light Delhi cadence, keeping a few Hindi words** that carry the culture: Daadi, Waada, "Phiki Chai", names, and the occasional short "arre" or "yaar", used sparingly. Lines stay short enough for 4–6 s clips. The Hinglish/Devanagari material in the repo is kept, not deleted. Ep1 English script: `episodes/S01E01/screenplay_v3_english.md`. Voices: Flow's preset voices (see `docs/bible/VOICE_LOCK_V2.md`).

(Original rule, now historical:)

The series must be written in **natural Indian Hinglish using Roman script**. This means the dialogue should sound like educated and ordinary people in Delhi NCR actually speak with friends, partners, neighbours, and family.

Use familiar expressions naturally: “kya hua?”, “suno”, “please”, “mujhe nahi pata”, “tum samajh kyun nahi rahe?”, “ab kya hoga?”, “main aa raha hoon”, “bas karo”, “mujhe tumse baat karni hai”. English words such as “college”, “project”, “recording”, “system”, “security camera”, “message”, “hospital”, “suit”, and “plan” are acceptable when natural.

Avoid:
- Overly formal or literary Hindi.
- Shuddh Hindi vocabulary that ordinary urban characters would not use.
- Forced Urdu or poetic language in everyday conversations.
- Excessive English sentences that make the series sound dubbed.
- Repetitive melodramatic lines such as “meri mohabbat amar hai” in every episode.
- Generic AI dialogue where every character speaks with the same polished rhythm.

Subhan and Samreen are educated, so their speech can be articulate, but it must remain conversational. Rehan's language should be blunt, controlling, street-smart, and threatening, without turning him into a caricature. During emotional scenes, short unfinished sentences, silence, pauses, and hesitation are often more believable than speeches.

## 3.2 Dialogue examples for tone only

These are tone examples, not mandatory lines:

- Subhan: “Main bas ek baar tumse sach sunna chahta hoon, Samreen.”
- Samreen: “Mujhe pata hai maine galat kiya. Lekin jo hua, usse main bhi kabhi bahar nahi aa paayi.”
- Rehan: “Tum dono ko lagta hai main kuch samajhta nahi? Main sab dekh raha tha.”
- Batman/Subhan: “Mujhe tumse ladne ka shauk nahi hai. Samreen ko chhod do.”
- Catwoman/Samreen: “Is baar tum akele nahi ladoge, Subhan.”
- Bane/Rehan: “Maine tumhari har chaal ke liye pehle se taiyari ki thi.”

## 3.3 Voice and performance direction

Voices must be consistent throughout every episode and every season.

For each speaking character, create a **Voice Identity Card** with:
- Voice ID and immutable character ID.
- Perceived gender presentation and adult age range.
- Indian regional accent target: broadly Delhi/NCR Hindi-Hinglish unless the story later establishes another origin.
- Pitch range, resonance, texture, pace, breathiness, articulation, and habitual cadence.
- Emotional range: relaxed, affectionate, frightened, angry, grieving, threatening, exhausted, etc.
- Pronunciation guide for names and recurring terms.
- A short approved reference passage and a neutral reference line.
- The exact voice-generation model/settings/provider used, if the user has approved and the tool exposes them.

Do not imitate a real actor, celebrity, or identifiable person's voice. Create original fictional voices.

Dialogue delivery should be acted, not merely read. Record or generate separate delivery directions for each emotional state. Do not change a character's core vocal identity just because the scene is emotional.

If Google Flow's native audio does not maintain the same voice across clips, prefer a consistent dedicated voice-generation workflow or recorded voice track, then sync the dialogue in post-production. Never assume the video model will preserve a voice across independent generations.

Maintain a pronunciation glossary. Names must remain stable: **Subhan** (not Su-bhaan in one scene and Subhaan in another), **Samreen**, and **Rehan**. Keep “Batman”, “Bane”, “Catwoman”, and “VENOM” pronounced consistently within the fictional fan-fiction version.

---

# 4. CANONICAL CHARACTER BIBLE

The following are the current story foundations. Claude may deepen them, but must preserve their central identities and motivations.

## 4.1 SUBHAN — protagonist / Batman identity

- Age: 30 in the main present-day story; approximately 27 at the time of the terrace incident if the three-year time jump is retained.
- Background: educated Indian man; studied Chemical Engineering with Samreen; later became a software engineer/technology specialist.
- Personality before betrayal: simple, thoughtful, loyal, emotionally open, slightly introverted, technically gifted, not naturally violent.
- Strengths: programming, AI and software systems, robotics, surveillance technology, problem-solving, patience, observation, planning.
- Weaknesses: emotional dependency on Samreen, difficulty accepting rejection, grief, guilt, obsessive revenge, overconfidence in technology.
- Wound: he believes Samreen and Rehan jointly allowed him to fall from the terrace and then concealed the truth.
- Transformation: from heartbroken man to survivor, then deceptive “ghost”, then Batman-inspired vigilante, and finally a man who must choose justice and family over revenge.
- Moral limit: he does not want to become a murderer. His final decision not to kill Rehan is meaningful and must be earned, not automatic.
- Costume identity: an original dark tactical vigilante suit in the fan-fiction concept, with cowl, cape, reinforced armour, utility system, grappling equipment, communication hardware, and practical movement. It must look physically wearable and consistent between shots.
- Fighting style: strategic, stealth-based, defensive, uses the environment, misdirection, disarming, mobility, and targeted gadget use. He is not bulletproof and cannot casually defeat an entire armed group in open gunfire.

## 4.2 SAMREEN — emotional co-lead / Catwoman identity

- Age: 31 in the present-day story.
- Background: educated woman; studied Chemical Engineering with Subhan; now gives home tuition to school students.
- Academic identity: she was often ahead of Subhan academically. This is important and must be paid off in the finale.
- Personality: intelligent, observant, compassionate, emotionally conflicted, capable of courage, but initially frightened and vulnerable to Rehan's manipulation.
- Wound: she accepted Rehan's proposal under a suicide threat, abandoned Subhan, and later participated in the terrace confrontation that led to his fall. She carries guilt and must own her actions.
- Arc: fear and guilt → emotional haunting → truth and accountability → chosen reconciliation → independent preparation → Catwoman-inspired fighter who protects herself and fights beside Subhan.
- Agency: Samreen must make her own decisions. She is not merely rescued by Subhan. Her escape, research, suit preparation, training, and final intervention must be shown or foreshadowed.
- Academic payoff: she identifies a weakness in Bane's fictional VENOM regulation system because of her Chemical Engineering background and additional research. Do not give her magic expertise; establish what she studied and how she prepared.
- Costume identity: sleek, agile, dark practical catsuit, eye mask, gloves, compact utility kit, whip/grappling tool. It should be an original design within this fan-fiction concept, with a stable silhouette and colour palette.

## 4.3 REHAN — antagonist / Bane identity

- Age: approximately 32–35 in the present-day story; final age may be fixed in the production bible.
- Background: Samreen's neighbour. Not formally well educated. He is street-smart, physically intimidating, manipulative, ruthless, and highly observant.
- Key distinction: “Uneducated” must not mean stupid. He is a tactical planner who has built power through criminal contacts, money, intimidation, surveillance, and hired specialists.
- Motivation: obsession, possessiveness, entitlement, humiliation, control, and resentment. He wants Samreen to belong to him, not to be free.
- Marriage: he marries Samreen after emotionally blackmailing her with a fake or real threat of suicide. He keeps his sexuality and lack of romantic/physical interest hidden from society. Handle this sensitively; do not portray being gay itself as villainous. Rehan is villainous because of manipulation, coercion, violence, kidnapping, and control.
- Relationship with Samreen: their marriage is emotionally abusive and, in the canonical premise, unconsummated. The story must establish this clearly and sensitively before the pregnancy reveal. Do not let the audience infer that Samreen became pregnant by Rehan if that contradicts the intended plot.
- Criminal resources: Rehan commands a disciplined armed gang. The group has rifles and tactical equipment. Do not portray them as random extras who all stand in one place waiting to be defeated.
- Bane transformation: Rehan uses a fictional compound called **VENOM**, delivered and regulated through a purpose-built breathing mask and body system. A rogue chemist/technician and weapons specialists helped design the system; Rehan himself is the organiser and field strategist, not a qualified scientist.
- Weakness: his dependence on the VENOM regulator and his arrogance. The system has a fictional mechanical control weakness that Samreen can identify and exploit after research. Do not describe a real-world recipe, synthesis procedure, dose, or practical method for creating dangerous performance-enhancing substances.
- Fighting style: overwhelming close-range power, pressure, intimidation, tactical patience, and the ability to read an opponent. He has studied Subhan's habits and prepared counters to his known gadgets.

## 4.4 Supporting characters

Claude should create only the supporting characters necessary to strengthen credibility and production value. Likely useful roles:
- A hospital doctor or nurse who helps explain Subhan's survival without turning the plot into a medical lecture.
- One trustworthy friend/contact who helps Subhan during recovery or later provides a credible emergency link to the authorities.
- A hired specialist who helped Rehan develop his fictional VENOM apparatus.
- Named members of Rehan's armed crew, each with a visual distinction and a limited but clear role.

Do not add a large cast merely to fill scenes. Every supporting character must serve plot, suspense, emotional stakes, or practical production needs.

---

# 5. SEASON 1 — CANONICAL STORY

This is the complete current Season 1 premise in story order. It is a development foundation, not an unchangeable final screenplay. Claude must improve causality, pacing, character logic, visual storytelling, and episode structure while preserving the principal turns.

## EPISODE 1 — THE PROMISE

### Opening
Open on a present-day Subhan alone late at night, looking at an old college photograph of himself and Samreen in their Chemical Engineering lab coats. The image transitions into a warm flashback. The contrast establishes that his present loneliness is connected to a once-happy relationship.

### College relationship
Show how Subhan and Samreen met, studied together, supported each other, and fell in love. Their relationship should feel specific: small jokes, lab work, canteen conversations, exam stress, shared plans, and ordinary Indian college moments. They imagine marriage and a home together. Samreen is academically stronger; Subhan is technically curious and funny. Their chemistry must be visible without excessive romantic speeches.

### Rehan's obsession
Rehan lives near Samreen. He has watched her for some time and knows she is with Subhan. Show his possessiveness through behaviour and small moments before the threat, so his proposal does not come from nowhere.

### Terrace blackmail
Rehan calls Samreen to the terrace and proposes. Samreen clearly refuses and reminds him that she loves Subhan. Rehan moves to the terrace edge and threatens to jump if she rejects him. Samreen is terrified and tries to bring him back. Under emotional blackmail, she promises to accept his proposal. This is coercion, not a genuine romantic choice.

### Breakup
Samreen meets Subhan and ends the relationship without initially explaining everything. Subhan notices her distress and suspects Rehan. He offers to solve the problem together. Samreen, frightened and confused, refuses to continue. Subhan is devastated. The episode should end with the feeling that a long relationship has been destroyed by one manipulative act.

**Episode emotional endpoint:** Subhan loses the future he imagined; Samreen begins living with fear and guilt; Rehan believes he has won.

## EPISODE 2 — THE FALL

### Marriage and isolation
Months pass. Rehan and Samreen marry. Subhan sees their wedding photos and struggles to accept the loss. Show that he does not immediately become violent; he is isolated, grieving, and mentally spiralling.

### Subhan's desperate mistake
Subhan remembers Rehan's terrace threat and makes a dangerous, irrational decision: he thinks threatening to jump himself might make Samreen understand his pain or return to him. This is not presented as a healthy strategy or romantic proof. It is a moment of emotional crisis.

### Final terrace confrontation
Late at night, Subhan visits Samreen's house and meets her on the terrace. He tells her he knows Rehan emotionally blackmailed her. He asks why she did not tell him. Samreen says the relationship is over and tells him to do what he wants when he threatens to jump. Rehan arrives, sees Subhan, and becomes aggressive.

A fight breaks out. Subhan asks Samreen to help him. She hesitates, then sides with Rehan and pushes Subhan during the struggle. Rehan also pushes him. Their combined actions send Subhan over the edge. His final look at Samreen should communicate shock and heartbreak, not a heroic sacrifice.

### Survival — not a confirmed death
Subhan hits construction scaffolding, a canopy, or another plausible obstacle that reduces the fall's impact. A guard or passerby calls an ambulance. He is taken to hospital as an unidentified patient and survives after critical treatment. No family member or known person identifies him immediately. This must be made credible through scene geography and hospital timing.

Rehan and Samreen believe he is dead. Rehan suppresses questions and convinces Samreen to stay silent. The couple do not have a confirmed body identification or a proper verified death investigation. This missing confirmation is a deliberate clue for later.

**Episode cliff-hanger:** In the hospital, Subhan's fingers move; a monitor changes; he opens his eyes. The audience knows he survived, but Rehan and Samreen do not.

## EPISODE 3 — THE MAN WHO CAME BACK

### Recovery
Subhan survives and undergoes a long recovery. Do not use a miraculous overnight recovery. Show physical pain, rehabilitation, memory, anger, and the difficult realisation that the people he loved believed him dead or chose not to look for him.

He learns that Rehan and Samreen have accepted or announced his death. The absence of a confirmed body and the confusion around his identity help explain why his survival did not immediately reach them.

### Three-year time jump
After roughly three years, Subhan is physically recovered. He has developed advanced skills and equipment using his software/technology background. He has studied robotics, projection, sound, surveillance systems, remote devices, and augmented reality. Keep this technology fictional but internally consistent. Do not make ordinary consumer devices capable of impossible effects without setup.

### First haunting
Subhan begins psychologically targeting Rehan. Examples may include a familiar college recording playing at night, a corridor silhouette, a message appearing on a monitor, unexplained knocks at 2:17 AM, and carefully controlled mechanical devices that make Rehan believe Subhan's ghost has returned.

Each haunting should have a later technical explanation. Keep a private “haunting mechanism ledger” so the reveal does not feel like magic that later becomes technology without explanation.

### First sign to Samreen
Samreen sees or hears something associated with Subhan. Unlike Rehan, she experiences a mixture of terror, grief, and longing. Her emotional response must be distinct from Rehan's fear.

**Episode emotional endpoint:** Rehan fears a dead man has returned; Samreen begins wondering whether Subhan's presence is real.

## EPISODE 4 — THE GHOST'S PROMISE

### Rehan's torment escalates
The hauntings become more targeted. Rehan sees fragments of the terrace incident, old photographs, familiar sounds, or messages that only Subhan could know. Use psychological tension rather than repeating the same light-flickering trick.

A few physical pranks may happen, such as a remotely controlled object striking or startling Rehan. Keep these non-graphic and clearly staged as devices in the later reveal. Do not turn the story into a string of crude assault jokes. The purpose is fear, humiliation, and suspense.

### Samreen's encounters
Samreen hears the college song, sees the silhouette, and begins speaking to the “ghost”. The figure reminds her of their past. She confesses that she was frightened by Rehan and that she never forgot Subhan. Subhan's feelings are conflicted: he wants her to suffer, but he still loves her.

Samreen notices that the presence is warmer, more responsive, and more human than a conventional ghost. Plant clues: familiar timing, an object moved in a way that requires human access, a slightly delayed reaction, a warm hand, or a tiny electronic light. Do not overexplain.

### Why Subhan keeps coming
His motivations must be mixed: revenge, grief, loneliness, curiosity about Samreen's true feelings, and an inability to let go. He must recognise that manipulating her is wrong, but he does not immediately become morally perfect.

**Episode cliff-hanger:** Samreen asks the ghost, “Tum sach mein Subhan ho, ya main apne aap ko tasalli de rahi hoon?” The figure does not answer.

## EPISODE 5 — THE FACE BEHIND THE GHOST

### Reveal
During a later encounter, Samreen reaches for the figure's face or catches a technical detail. The figure removes its mask. It is Subhan, alive.

Samreen is shocked, angry, relieved, and hurt. She slaps him or pushes him away and demands to know why he allowed her to believe he was dead for three years. Subhan admits that he wanted Rehan to feel fear and wanted Samreen to understand the pain he experienced. He also admits he was afraid she would reject him again.

Do not make Samreen instantly forgive him. She should call out his manipulation, surveillance, and deception. Subhan should accept that his actions were wrong. The scene must be emotional and morally complicated.

### Full survival explanation
Subhan explains the fall, the hospital, the unknown-patient admission, his recovery, and his decision to stay hidden. Ensure this explanation answers the planted clues and does not introduce a fresh contradiction.

### Reconciliation
Samreen admits she still loves him but cannot erase what happened. Subhan says he will not force her to return. Their renewed relationship must be a conscious choice made after the truth is revealed. They discuss their past and agree to rebuild trust slowly.

**Consent and relationship rule:** Before Subhan reveals he is alive, Samreen only believes she is interacting with a ghost. Do not depict sexual activity or intimate physical contact as though an unaware person can consent to sex with a ghost. Their romantic and physical reunion begins only after she knows he is alive and freely chooses the relationship.

**Episode emotional endpoint:** The ghost is not supernatural; the man is alive. But the truth creates new problems rather than solving everything.

## EPISODE 6 — A SECRET THAT CANNOT STAY HIDDEN

### Pregnancy
After Subhan and Samreen mutually rebuild their relationship and begin a consensual physical relationship, Samreen discovers she is pregnant. She is happy but frightened because she is still legally married to Rehan.

### Rehan's marriage secret
The story establishes that Rehan's marriage to Samreen has been unconsummated. Rehan has hidden his sexuality and lack of romantic/physical interest from society and married Samreen for possession, image, control, and social camouflage. His being gay is not the source of his villainy; his coercive and violent behaviour is.

Samreen worries about what Rehan will think when he learns the baby is not his. Subhan says they must protect her and face the truth.

### Rehan's surveillance reveal
Subhan discovers a hidden camera or surveillance feed. Recordings show that Rehan has been monitoring Samreen and Subhan. Rehan has known more than he revealed. A message arrives: “Tumne socha main kuch nahi dekh raha tha?”

### Kidnapping
Rehan's men kidnap Samreen and take her to an abandoned industrial yard. Rehan sends Subhan a photograph or video and challenges him to come. Subhan prepares his Batman-inspired tactical suit.

**Episode cliff-hanger:** Subhan's workshop. The cowl, armour, cape, grappling equipment, and utility belt are revealed in deliberate detail. He says, “Ab ghost nahi... Batman aayega.”

## EPISODE 7 — THE DARK ENTRANCE / BANE REVEAL

### Industrial yard and hostage setup
The location is a large, abandoned industrial yard or factory on the outskirts of Delhi NCR. It contains high ceilings, catwalks, storage containers, old machinery, pipes, a control room, and a central hostage area. The visual layout must be established before the fight so the audience understands geography.

Samreen is already kidnapped and tied to a chair in the central area. Rehan is the boss. He has a disciplined armed group, with rifles, tactical clothing, communication earpieces, and assigned positions. There should be no confusion about where Samreen is or why she cannot simply walk away.

Rehan has deliberately made the yard a trap for Subhan. He wants Subhan to come and wants to test or kill him.

### Batman approach
Subhan arrives quietly in his dark tactical armour. He studies the building and enters with a calculated plan. Do not reveal him immediately in a brightly lit heroic pose. Build anticipation through empty corridors, guards' reactions, distant movement, a silhouette, and the sound of heavy boots.

### The blackout and sound reveal — mandatory set piece
At the critical moment, the entire industrial hall suddenly goes dark. The armed men become alert. Their flashlights move through smoke and darkness. Nobody can see the source of the threat.

Then the audience hears a slow, heavy boot sound:

**DHUM...  DHUM...  DHUM...**

The footsteps gradually get closer. The guards turn their weapons toward the sound. A low, controlled voice comes from the darkness. A small emergency light or lightning-like industrial flash reveals the silhouette: cowl, broad shoulders, cape, and white eye lenses. Batman is finally revealed.

Batman tells Rehan's men to release Samreen. Rehan, still not revealing his Bane identity, orders his army to attack.

### Batman versus the armed army
Batman uses stealth, darkness, environmental cover, smoke, misdirection, grappling mobility, and hand-to-hand skill to disarm and neutralise the guards one by one. This must be a long, carefully staged action sequence with clear geography and rising danger.

Important realism constraints:
- Batman is not immune to bullets. Gunfire must remain dangerous.
- He cannot stand in the open while dozens of rifles fire at him.
- Guards must communicate, reposition, cover each other, and react intelligently.
- Batman uses surprise and isolation. He prevents the group from concentrating fire, moves between cover, disables lights and communications where plausible, and disarms individuals.
- Show at least one moment when a shot narrowly misses or damages his armour, proving that the threat is real.
- Avoid repetitive “one punch and guard falls” choreography. Give different guards distinct tactical roles and different takedowns.
- Do not glamorise realistic firearm instructions. Describe cinematic staging and fictional action, not a practical guide to armed combat.

Rehan watches from an upper platform/control area, impressed but not yet visibly transformed. He may taunt Batman over speakers, but do not reveal his full Bane identity too early.

### Bane reveal — mandatory order
Only after Batman has neutralised most of Rehan's army does Rehan step into the open. He removes his outer layer and reveals a reinforced tactical vest. He puts on or activates his signature breathing mask connected to his chest regulator. His breathing becomes heavy and mechanically amplified. The audience finally sees that Rehan is Bane.

Rehan explains that he built his criminal network, hired specialists, acquired the fictional VENOM system, studied Subhan's technology, and prepared specifically for this confrontation. His low formal education does not prevent him from being an effective organiser and tactician.

He tells Subhan that he expected him to come for Samreen and prepared counters for his gadgets. The Bane identity should feel intimidating and physically imposing, not merely a change of costume.

### Episode cliff-hanger
Bane launches a devastating first attack. Batman is thrown into machinery or a metal container. The episode ends with Batman clearly outmatched and Samreen watching helplessly.

## EPISODE 8 — BATMAN, CATWOMAN AND BANE: THE FINAL FIGHT

### Batman versus Bane — first phase
Bane dominates the opening exchange. He is stronger, heavier, and better prepared for Subhan's known gadgets. He catches a grappling line, breaks or disables a wrist device, uses Batman's momentum against him, and repeatedly drives him into the industrial environment. Batman's armour becomes damaged. He struggles to breathe and stand.

Bane's advantage comes from a combination of strength, preparation, and tactical intelligence. Do not make Batman suddenly incompetent; show that Bane has studied him and designed counters.

Bane reveals that he has prepared to kill Subhan since discovering he survived. He wants Subhan to suffer and wants Samreen to watch.

### Samreen's escape — continuity-critical
Samreen is already tied up at the industrial yard from the start of the finale. She is not arriving from home, and she must not be asked why she came from home. Do not write any dialogue such as “Tum yahan kyun aayi? Tumhe ghar hona chahiye tha.” It contradicts the kidnapping setup.

During the blackout and the distraction caused by Batman's fight with the guards, Samreen quietly works her restraints loose using a small, previously established improvised tool or hidden escape aid. She stays hidden while Bane and Batman fight. She reaches a nearby maintenance alcove or a concealed kit that has been plausibly planted earlier. She gets her Catwoman equipment ready without alerting the guards.

Foreshadow this capability earlier in the episode or in Episode 6: Samreen notices details, prepares for danger, and is physically and mentally ready to act. Do not make the suit magically appear from nowhere.

### Catwoman entry — mandatory character reveal
When Batman is close to defeat and Bane is about to deliver a finishing blow, a sharp metallic sound interrupts the scene. Bane turns toward an upper catwalk. A whip or grappling line catches his arm or armour and pulls him off balance.

A black-clad figure appears on the upper platform. She moves with agility, jumps or swings to a lower level, and lands between Bane and Batman.

Reveal the Catwoman silhouette through costume details, movement, mask, and a controlled camera move. Keep the entrance stylish but physically believable.

Samreen says something decisive, such as: **“Usse chhod do, Bane!”**

Subhan is shocked to see her. He may say, **“Samreen? Tum...”** but he must not ask why she came or tell her she should be at home. The correct continuity is that she was kidnapped and has escaped her restraints.

### Samreen's explanation — mandatory emotional beat
Samreen tells Subhan that she has not been waiting helplessly. She discovered or inferred his Batman identity after the truth about his survival and his technology became clear. She researched his equipment, drew on her Chemical Engineering background, studied his designs where she could, built her own suit and gadgets, and trained herself because she wanted to be able to protect herself and stand beside him.

The emotional core of her dialogue must include the user's intended idea:

“Shayad tum bhool gaye, Subhan, academics mein main tumse aage rehti thi. Jab mujhe tumhari sachchai aur tumhari Batman wali identity pata chali, tab maine bhi research shuru ki. Tumhare suit aur gadgets ko samjha, apne liye ye suit banaya, training li. Mujhe pata tha ki ek din tumhe meri zaroorat padegi. Aur aaj woh pal aa gaya hai.”

Claude should refine the exact dialogue to sound natural, concise, emotional, and performable. Do not deliver it as a long exposition dump while Bane politely waits. Break it into short lines during tactical pauses or reveal key information earlier through visual foreshadowing.

### Batman and Catwoman versus Bane — team fight
Batman and Catwoman fight as partners, not as two characters doing unrelated actions in parallel.

- Batman draws Bane's attention and uses his defensive skills to survive.
- Catwoman uses agility, misdirection, whip/grappling tools, and precise movement to attack exposed parts of the armour.
- Samreen identifies that the fictional VENOM system relies on a mechanical regulator or control circuit. Her knowledge does not magically make her a chemist capable of instantly neutralising a real drug. She has studied the fictional apparatus and identifies the system's mechanical vulnerability.
- Subhan adapts his plan based on Samreen's finding.
- Bane adjusts to the two-person attack and nearly regains control, so the fight remains dangerous.
- The decisive moment comes from coordination: Catwoman exposes or disrupts the regulator, Batman uses the opening to immobilise Bane, and Bane's own momentum or armour system becomes a liability.

The fight should have several readable phases: Bane dominates; Catwoman interrupts; Batman recovers; the pair coordinate; Bane adapts; the pair exploit the regulator; final takedown. Give each phase a clear objective and a change in power balance.

### Final moral choice
Bane is defeated but not killed. Subhan has a clear opportunity to kill Rehan but chooses not to. His line should express that he refuses to become like Rehan. The decision matters because Subhan has spent the entire season on the edge of revenge.

### Police and accountability
A credible emergency response arrives because Subhan has arranged a pre-established alert or a trusted contact has tracked the kidnapping location. Do not imply that a random automatic system instantly delivers a complete legal case. Police secure the scene, take custody of the armed gang, and begin investigating the kidnapping and old terrace incident. Rehan is arrested if the story's legal resolution supports it.

Samreen also has to face responsibility for her role in the terrace incident. Her reconciliation with Subhan does not erase the past. Subhan must also confront the consequences of stalking, unlawful surveillance, deception, and intimidation during his ghost phase. Keep the ending emotionally honest.

### Epilogue
Months later, Samreen gives birth to a healthy baby. Subhan holds the child and cries, reflecting on how he once believed his life ended on the terrace. Samreen and Subhan begin a new life, but they do not pretend the past never happened.

The season may end with a quiet, emotionally complete image: Subhan's old college photograph, now beside a family photograph. An optional post-credit mystery can tease Season 2, but only if it does not weaken the emotional closure of Season 1.

---

# 6. NON-NEGOTIABLE CONTINUITY RULES

These are critical. Check them whenever rewriting a scene or generating a storyboard.

1. **Samreen is already kidnapped at the industrial yard.** She does not arrive from home during the fight. She escapes her restraints during the confusion and then enters as Catwoman.
2. **Batman enters before Bane is revealed.** Rehan initially appears to be the gang's boss. His Bane identity and mask are revealed only after Batman has neutralised most of the armed army.
3. **The blackout and heavy boot footsteps are part of Batman's entrance.** Build the sound before showing his face.
4. **Rehan commands an armed army.** The finale is not a private one-on-one fight from the beginning.
5. **Bane is Rehan.** Do not introduce another person as Bane or confuse the identities.
6. **Samreen is Catwoman.** She has independently researched, designed/prepared a suit, trained, and made a conscious decision to protect herself and help Subhan.
7. **Samreen was academically ahead of Subhan.** This must be established during the college scenes and paid off in the Bane fight.
8. **Subhan and Samreen study Chemical Engineering together.** Subhan later becomes a software/technology specialist. Use both backgrounds meaningfully.
9. **Rehan is not formally educated but is highly street-smart and tactical.** His specialists help him build the fictional VENOM system; do not turn him into a university-trained chemist without changing the story with a reason.
10. **Subhan survives the fall.** He is not resurrected. The haunting is technologically staged after he recovers.
11. **The audience must understand the survival clue retrospectively.** No verified body identification is a planted detail.
12. **The ghost phase is a deception.** Each major haunting effect must have a practical fictional mechanism recorded for the reveal.
13. **Subhan reveals his true identity before any consensual physical reunion with Samreen.**
14. **The pregnancy is Subhan's child.** Rehan and Samreen's marriage is established as unconsummated in a sensitive, coherent way.
15. **Rehan's sexuality is not portrayed as the reason he is evil.** His evil actions are coercion, manipulation, criminality, violence, and possessiveness.
16. **Batman is not bulletproof or invincible.** Armed guards create genuine danger.
17. **Bane's strength has a fictional technological/chemical explanation and a weakness.** Never provide a real-world harmful formulation.
18. **Catwoman does not win by magic.** Her skills, equipment, research, and preparation must be foreshadowed.
19. **No character should know information they have not learned.** Maintain a knowledge-state ledger.
20. **The final fight ends with Bane defeated, not casually killed.** Subhan chooses not to become a murderer.

Before approving any episode, run a continuity audit against all 20 rules.

---

# 7. STORY QUALITY AND CREATIVE FREEDOM

Claude is expected to stress-test the story, not simply praise it.

## 7.1 Known weaknesses to repair

Treat these as issues to solve during development:

- Why does Samreen accept Rehan's proposal, and why does she not immediately seek help? Build believable fear, pressure, and consequences.
- Why does Subhan use the same suicide threat tactic? Show his emotional breakdown and make it clearly an irrational mistake, not a romantic ideal.
- Why do Rehan and Samreen believe Subhan is dead without a confirmed body? Establish the fall location, emergency response, identity confusion, and Rehan's manipulation.
- Why does Subhan stay hidden for three years? Give him physical, emotional, and practical reasons, and show how the decision harms him and Samreen.
- How can Subhan stage hauntings in a real house? Maintain a consistent technology plan and access explanation. Do not give him impossible remote control of every object.
- Why does Samreen become attached to the ghost? Make the relationship emotional and specific, with guilt, memories, grief, and recognisable personal details.
- Why does Samreen resume a relationship after Subhan reveals the truth? Give her agency, boundaries, anger, and time to choose.
- How does Rehan learn about their reunion and pregnancy? Seed surveillance and his network earlier.
- Why does Rehan kidnap Samreen instead of simply attacking Subhan? Establish that he wants leverage, control, and a staged confrontation.
- How does Subhan defeat an armed army realistically? Use stealth, cover, distraction, mobility, and tactical sequence rather than implausible invulnerability.
- Why does Rehan not reveal Bane immediately? Give him a deliberate reason to test Batman, preserve surprise, and reveal his strongest asset only after his men are defeated.
- How does Samreen escape while kidnapped? Establish the restraint design, her improvised tool, the distraction, the location of her kit, and her route to the catwalk.
- How did Samreen build a Catwoman suit? Show research, access to resources, training, and a realistic amount of preparation time.
- How can two people defeat Bane? Build the fight around his predictable strength, armour/regulator dependency, Catwoman's research, and Batman's adaptation.
- What are the legal and emotional consequences after the fight? Do not imply that one fight instantly resolves every issue.

## 7.2 Do not “improve” by removing the user's signature moments

Preserve the following signature set pieces unless the user explicitly changes them:
- Terrace blackmail by Rehan.
- Subhan's emotional breakup and later terrace confrontation.
- Subhan's fall and hidden survival.
- Three years later, technological haunting at night.
- Samreen developing an emotional attachment to the apparent ghost.
- The reveal that the ghost is Subhan, alive.
- The pregnancy reveal after Subhan and Samreen knowingly reunite.
- Rehan discovering the truth and kidnapping Samreen.
- Blackout, slow heavy footsteps, and Batman reveal.
- Batman defeating Rehan's armed men one by one.
- Rehan's delayed reveal as Bane, wearing a powerful breathing mask.
- Bane explaining his preparation and VENOM system.
- Batman being nearly defeated.
- Samreen escaping the kidnapping restraints and making a Catwoman entry during the fight.
- Samreen explaining her academic advantage, research, suit, training, and desire to protect Subhan.
- Batman and Catwoman defeating Bane together.
- Subhan choosing not to kill Rehan.

---

# 8. CINEMATIC STORYTELLING RULES

## 8.1 Shot language

Use purposeful film grammar, not random shot lists. Consider:
- Establishing wide shots to orient the viewer.
- Medium two-shots for relationship dynamics.
- Tight close-ups for betrayal, recognition, and emotional pauses.
- Over-the-shoulder shots for tense conversations.
- Insert shots for photographs, messages, hands, masks, devices, and clues.
- Low-angle framing for Bane's physical dominance.
- Controlled silhouette and negative-space compositions for Batman's reveal.
- Tracking shots for movement through the industrial yard.
- Wide master shots before complex choreography so the audience understands where everyone is.
- Reaction shots after major impacts; do not cut only to action.

Use slow motion sparingly. Reserve it for an emotionally or visually significant instant, not every punch or entrance.

## 8.2 Fight choreography

Every fight must have:
1. A clear location map and character positions.
2. A clear objective for each fighter.
3. A power balance that changes during the fight.
4. A reason for each character's movement.
5. Readable cause and effect.
6. Distinct attacks and defensive responses; avoid repeating the same shot.
7. Visible consequences: fatigue, damage, loss of equipment, pain, fear, and recovery.
8. A transition to the next story beat.

No impossible continuity: a character cannot move from the floor to an upper catwalk between adjacent shots without a visible action or time gap. Weapons, masks, capes, gloves, wounds, and props must stay consistent.

## 8.3 Sound design

Sound must help tell the story:
- College: real campus ambience, fans, distant students, laboratory sounds, traffic.
- Terrace: wind, distant traffic, quiet dialogue, sudden fall impact, then a brief sound drop.
- Haunting: low room tone, clock, distant pipe noises, subtle mechanical clicks, familiar song fragments.
- Batman entrance: generator shutdown, electrical hum fading, boots slowly approaching, guards' breath and weapon movement, then low voice and reveal.
- Bane: mechanical breathing, regulator clicks, suit strain, heavy footsteps, bass impact.
- Catwoman: light footfalls, whip movement, fabric movement, controlled breathing.
- Final resolution: reduce the score; let natural ambience and dialogue carry the scene.

Do not use music to explain every emotion. Silence is a tool.

---

# 9. CHARACTER, COSTUME AND LOCATION CONSISTENCY

Create approved visual reference sheets before generating large quantities of clips.

## 9.1 Character reference pack

For each principal character, create and lock:
- Face close-up, neutral expression.
- Front full-body view.
- Three-quarter view.
- Side profile.
- Back view.
- Expression sheet: neutral, happy, worried, angry, crying, determined, exhausted.
- Outfit reference for every major timeline and episode.
- Lighting-neutral portrait to help image/video models preserve identity.

Keep the same actor identity across all ages where relevant. If a younger college version is required, it must read as the same person at a younger age, not a different face.

## 9.2 Costume reference pack

Lock separate designs for:
- Subhan: college outfit, present-day civilian outfit, recovery/hospital outfit, ghost disguise, Batman armour.
- Samreen: college outfit, teacher/home outfit, wedding outfit, kidnapped outfit, Catwoman suit.
- Rehan: casual neighbour outfit, wedding outfit, criminal-boss outfit, Bane armour and mask.

For every locked costume, record material, colour, fit, damage, accessories, and which episode/scene it belongs to. Track costume changes and damage across consecutive shots.

## 9.3 Location reference pack

Create location bibles and reference images for:
- College campus and Chemical Engineering lab.
- College canteen/garden.
- Subhan's home and technology workshop.
- Samreen/Rehan's shared residential property and terrace.
- Bedroom, corridor, living room, bathroom, and exterior gate.
- Hospital emergency ward and corridor.
- Industrial yard exterior, entrance, main hall, upper catwalk, control room, storage area, hostage position, and maintenance alcove.

The industrial yard needs a top-down or simple spatial diagram. Do not change the floor plan between shots.

## 9.4 Identity locks

Assign stable IDs, for example:
- `CHAR_SUBHAN_PRESENT`
- `CHAR_SUBHAN_BATMAN`
- `CHAR_SUBHAN_COLLEGE`
- `CHAR_SAMREEN_PRESENT`
- `CHAR_SAMREEN_CATWOMAN`
- `CHAR_SAMREEN_COLLEGE`
- `CHAR_REHAN_PRESENT`
- `CHAR_REHAN_BANE`

Use the same reference assets and exact identifiers in every prompt and asset manifest. If a generated clip changes face, age, hairstyle, body build, suit, or voice, reject it or mark it as a continuity error; do not quietly accept it.

---

# 10. AI VIDEO AND AUDIO PRODUCTION WORKFLOW

The user intends to use Claude Code, Google Flow, and an already-connected custom MCP that can generate images, create videos from images, and return generated assets for local editing/merging.

**Important:** The actual custom MCP tools, schemas, names, limitations, and available operations must be discovered from the live environment. Never invent tool names or assume an operation exists. Inspect the connected MCP tools and read their descriptions before invoking them.

## 10.1 Production workflow — required order

### Phase A — Project reconnaissance
1. Inspect the repository and current files.
2. Identify the operating system, folder structure, installed runtimes, editing tools, media codecs, and storage.
3. Inspect all registered MCP tools and exact schemas, especially Google Flow image/video generation, asset retrieval, and any editing/export functions.
4. Record what is available, what is unavailable, and any limits such as aspect ratio, duration, model choice, generation credits, or file-size restrictions.
5. Do not start bulk generation yet.

### Phase B — Story development
1. Read this context file completely.
2. Create a story diagnosis: plot logic, character arcs, stakes, pacing, continuity risks, and unresolved questions.
3. Propose the strongest episode structure and runtimes.
4. Rewrite the season synopsis and episode treatments.
5. Write the full screenplay with scene headings, action, dialogue, and emotional beats.
6. Run continuity and dialogue audits.
7. Maintain version history and a changelog.

### Phase C — Pre-production bible
Create:
- Series bible.
- Final Season 1 story bible.
- Character bible.
- Character visual reference prompts.
- Costume bible.
- Voice identity bible.
- Location bible.
- Timeline and knowledge-state ledger.
- Haunting mechanism ledger.
- Prop and gadget continuity ledger.
- Colour and lighting guide.
- Camera and lens language guide.
- Sound design and music cue guide.
- Episode-by-episode production plan.

### Phase D — Storyboard and shot design
For each scene:
1. Identify its story purpose and emotional intention.
2. Break it into shots that are actually needed.
3. Define shot ID, duration, framing, lens feel, camera movement, subject action, performance, environment, lighting, and sound.
4. Define the first and last frame of each clip when continuity matters.
5. Add character reference images and location references.
6. Include a concise negative prompt/avoidance list for common generation errors.
7. Check that adjoining shots can be edited together.

Do not generate one video prompt per paragraph mechanically. A cinematic sequence may need multiple coverage shots, while a quiet moment may need only one or two.

### Phase E — Image generation and approval
1. Generate character, costume, and location reference assets first.
2. Review identity and visual consistency.
3. Lock approved references.
4. Generate keyframes or storyboard frames using the exact approved references.
5. Reject images with inconsistent faces, costumes, body proportions, hands, props, logos, text, or scene geography.
6. Record approved files in the asset manifest.

### Phase F — Video generation through Google Flow
1. Use the connected custom MCP only after inspecting its actual tools and schemas.
2. Generate shots in small batches grouped by scene and continuity requirements.
3. Use reference/ingredient features where available and supported by the current Flow tool.
4. For each generation, save the prompt, model, settings, seed/metadata if available, source references, result path, and review status.
5. Review every clip for character identity, motion, physical continuity, camera behaviour, dialogue/lip-sync, hands, props, background, and unwanted visual artifacts.
6. Regenerate failed clips instead of attempting to hide every failure in editing.
7. Never assume an image-to-video result will preserve exact dialogue or voice. Treat voice recording and final sound sync as separate production tasks unless a stable native workflow is verified.

### Phase G — Audio and dialogue
1. Lock each character's voice identity.
2. Create dialogue tracks scene by scene.
3. Use consistent pronunciation, emotional performance, and room acoustics.
4. Generate or record ambience, Foley, footsteps, impacts, mechanical sounds, and score separately when needed.
5. Sync dialogue to visuals in post-production.
6. Run an audio continuity pass across the episode and the whole season.

### Phase H — Editing and finishing
1. Discover which local editing tools are installed before choosing the pipeline.
2. Prefer a reproducible editing approach (for example, a project file plus scripts/manifests) over manually assembling unnamed clips.
3. Keep source assets untouched; render to a separate output directory.
4. Assemble shots using the approved storyboard and edit decision list.
5. Add dialogue, ambience, Foley, music, titles, subtitles, and end credits.
6. Apply consistent colour grading and sound levels.
7. Export a review render first; inspect the full episode before final export.
8. Validate duration, frame rate, resolution, audio sync, black frames, corrupt frames, clipping, and subtitle readability.
9. Save final renders and project files with versioned names.

### Phase I — Quality control and release package
For every episode, produce:
- Final master video.
- Review copy with version number.
- Dialogue/subtitle file.
- Credits and asset acknowledgements.
- Shot/asset manifest.
- Continuity report.
- Known issues list.
- Thumbnail and poster assets.
- Episode summary and description.

Do not publish, upload, or share externally without the user's explicit instruction.

## 10.2 Google Flow and watermark handling

Use the current Google Flow capabilities available to the user's account and connected MCP. Google Flow's models and controls can vary by plan and region. Its official help currently states that generated Veo, Omni, and Nano Banana outputs include invisible SynthID, and that a visible watermark may be applied depending on account/region/plan settings. In India, Google currently documents automatic visible watermarking for some account tiers. Check the user's actual Flow UI and current settings at production time.

**Do not crop, erase, obscure, or tamper with a provenance watermark.** First check whether Flow offers an official visible-watermark setting or a permitted export option for the user's plan. Keep the invisible provenance watermark intact. If a visible watermark is mandatory, plan the composition with safe framing and use only official controls. Never build the workflow around watermark removal.

## 10.3 AI generation prompt standards

Every image/video prompt should include, as appropriate:
- Character identity IDs and approved visual references.
- Exact age range and appearance from the character bible.
- Costume ID and state (clean, damaged, wet, dusty, torn, etc.).
- Location ID and time of day.
- Camera framing, lens feel, movement, composition, and focus.
- Actor position, action, facial expression, and emotional subtext.
- Lighting, atmosphere, and environmental motion.
- Shot duration and aspect ratio supported by the actual Flow tool.
- Continuity requirements from the previous and next shot.
- Explicit exclusions: no extra characters, no costume changes, no face changes, no unintended text, no malformed hands, no duplicate props, no random weapons, no sudden location changes.

Keep prompts specific and visual. Do not overload one prompt with several unrelated actions, several camera moves, and multiple emotional changes. Split complex action into separate shots.

## 10.4 Asset naming convention

Use consistent names, for example:

`S01E08_SC05_SH012_BATMAN_ENTRANCE_V003.mp4`  
`CHAR_SUBHAN_BATMAN_REF_FRONT_V001.png`  
`LOC_INDUSTRIAL_YARD_MAIN_HALL_REF_V002.png`  
`VOICE_SAMREEN_CATWOMAN_DIALOGUE_S01E08_SC05_V001.wav`

Do not use names such as `final.mp4`, `final2.mp4`, or `new_latest_final.mp4`.

Each asset record should include:
- Asset ID.
- File path.
- Episode/scene/shot association.
- Character and location IDs.
- Prompt/version.
- Model/settings if known.
- Source reference files.
- Generation date.
- Approval state: draft / review / approved / rejected.
- Notes and continuity warnings.

---

# 11. RECOMMENDED PROJECT FOLDER STRUCTURE

Claude should inspect the existing repository first. If it is empty, create a sensible structure such as:

```text
SUBHAN-THE-GHOST-RETURNS/
├── CLAUDE.md
├── README.md
├── docs/
│   ├── PROJECT_CONTEXT.md
│   ├── STORY_BIBLE_SEASON_1.md
│   ├── SEASON_1_SCREENPLAY.md
│   ├── CHARACTER_BIBLE.md
│   ├── VOICE_BIBLE.md
│   ├── COSTUME_BIBLE.md
│   ├── LOCATION_BIBLE.md
│   ├── TIMELINE_AND_CONTINUITY.md
│   ├── HAUNTING_MECHANISM_LEDGER.md
│   ├── PRODUCTION_WORKFLOW.md
│   ├── STORYBOARD_INDEX.md
│   ├── ASSET_MANIFEST.md
│   ├── CHANGELOG.md
│   └── QC_CHECKLIST.md
├── episodes/
│   ├── S01E01/
│   │   ├── screenplay.md
│   │   ├── storyboard.md
│   │   ├── shot-list.csv
│   │   ├── flow-prompts.md
│   │   ├── dialogue.md
│   │   └── qc-report.md
│   └── ...
├── assets/
│   ├── references/
│   │   ├── characters/
│   │   ├── costumes/
│   │   └── locations/
│   ├── images/
│   ├── video/
│   ├── audio/
│   ├── music/
│   ├── foley/
│   └── fonts_and_graphics/
├── production/
│   ├── prompts/
│   ├── manifests/
│   ├── edit_decision_lists/
│   ├── subtitles/
│   └── exports/
├── tools/
│   └── scripts/
└── renders/
    ├── review/
    └── final/
```

Use only folders that are actually useful. Do not create large numbers of empty folders without a reason. Keep generated assets, approved references, temporary files, and final renders separate.

---

# 12. REQUIRED STORYBOARD FORMAT

Each storyboard scene must use a repeatable format:

```markdown
## S01E01_SC01 — [Scene title]

**Story purpose:**  
**Emotional objective:**  
**Location / time:**  
**Characters present:**  
**Continuity state:**  
**Scene duration target:**  

### Action and dialogue
Write natural Hinglish action and dialogue. Include pauses, reactions, silence, and physical business.

### Shot breakdown
| Shot ID | Duration | Framing / camera | Visual action | Performance / emotion | Dialogue / sound | Continuity notes |
|---|---:|---|---|---|---|---|

### Google Flow generation prompts
Write a separate production-ready prompt for each shot that requires generation. Reference locked character/location IDs.

### Audio plan
Dialogue, ambience, Foley, music cue, transitions.

### QC risks
Face consistency, costume, hand anatomy, spatial geography, motion, lip-sync, props, light direction, and edit continuity.
```

A storyboard is not ready for production until scene geography, character state, and the previous/next shot continuity are clear.

---

# 13. INITIAL TASK FOR CLAUDE — WHAT TO DO FIRST

When this file is added to a new Claude Project or the repository, do **not** immediately start generating images or videos.

First complete the following in order:

## Step 1 — Confirm project environment
- Identify whether you are operating in Claude Projects, Claude Code, or both.
- If in Claude Code, inspect the current working directory and repository.
- Discover the user's connected Google Flow custom MCP tools and their exact capabilities.
- Do not assume a tool can crop, upscale, generate, download, or edit unless its schema confirms it.

## Step 2 — Story audit
Read this complete context and produce a frank story audit. Identify:
- Timeline problems.
- Motivation gaps.
- Emotional inconsistencies.
- Plausibility problems.
- Repeated scenes or dialogue.
- Weak episode endings.
- Missing foreshadowing.
- Unrealistic technology or fight mechanics.
- Sensitive story elements that require careful handling.

For each issue, state severity, why it is a problem, and the best repair. Distinguish required continuity repairs from optional creative improvements.

## Step 3 — Improved season architecture
Produce a revised Season 1 structure. Keep the eight-episode plan unless a different count clearly improves pacing. For each episode include:
- Title.
- Logline.
- Main plot movement.
- Subhan's emotional movement.
- Samreen's emotional movement.
- Rehan's antagonist movement.
- Major reveal or suspense beat.
- Ending hook.
- Estimated runtime range.

## Step 4 — Rewrite the complete Season 1 story
Write a complete, coherent story treatment in natural Indian Hinglish (Roman script), with all important scenes and dialogue anchors. Preserve the signature moments listed in Section 7.2. Correct all continuity conflicts.

## Step 5 — Build screenplay and production bible
After the improved treatment is coherent, create the character, visual, costume, voice, location, timeline, haunting-mechanism, and technology bibles. Then write the screenplay and scene-by-scene storyboard.

## Step 6 — Pre-production approval gate
Before large-scale image/video generation, present:
- The revised story structure.
- Character reference descriptions.
- Voice identity cards.
- Costume and location concepts.
- Episode storyboard index.
- Production constraints and estimated asset volume.

Do not make paid or credit-consuming generations in bulk without the user's approval. Small test generations may be proposed, but do not execute a costly batch without permission.

## Step 7 — Production in controlled batches
Only after the story and visual bibles are approved, produce the first scene as a pipeline test. Validate character identity, voice, image-to-video consistency, asset retrieval, local editing, and export. Fix the pipeline before scaling to all episodes.

---

# 14. QUALITY GATES — DO NOT SKIP

A deliverable is only approved when it passes its relevant checks.

## Story gate
- All key story beats retained.
- Cause and effect are clear.
- No unexplained character knowledge.
- Character motivations remain believable.
- Episode hooks emerge naturally.
- Dialogue sounds like natural Indian Hinglish.

## Continuity gate
- Timeline reconciles.
- Age and appearance match the timeline.
- Costume and injury states match adjoining scenes.
- Locations and props remain consistent.
- Technology has a setup, limitation, and payoff.
- The 20 rules in Section 6 are satisfied.

## Visual gate
- Character identity matches approved reference.
- Wardrobe and body proportions remain stable.
- Lighting and environment match the scene.
- No unintended text, logos, extra limbs, duplicate people, or malformed props.
- Camera movement is physically plausible.

## Audio gate
- Voice identity is stable.
- Accent and pronunciation are stable.
- Dialogue is intelligible and correctly timed.
- Room tone and ambience match the location.
- Music does not overpower dialogue.

## Edit gate
- No continuity-breaking jump cuts.
- Action geography is understandable.
- Dialogue sync is correct.
- No unintended black frames, frozen frames, clipping, or corrupted media.
- Export settings are consistent for the episode.

## Release gate
- User has approved the final master.
- Credits and rights checks are complete.
- AI-generated media disclosure and platform requirements are reviewed.
- No third-party watermark has been tampered with.
- No external upload occurs without explicit user instruction.

---

# 15. RIGHTS, REFERENCES AND ORIGINALITY

The current story deliberately uses the names and identities Batman, Bane, and Catwoman as a fan-fiction concept requested by the user. Treat film references as high-level creative inspiration for mood, archetype, staging, and character dynamics. Do not reproduce exact movie footage, frames, dialogue, shot-by-shot sequences, soundtrack, logos, or distinctive copyrighted assets from existing films.

If the user intends a monetised public release or commercial distribution, flag that Batman, Bane, and Catwoman are established third-party characters and that rights/licensing may be required. Offer a legally distinct original-character adaptation while preserving the underlying roles:
- Subhan as a dark, technology-driven vigilante.
- Rehan as a masked tactical powerhouse.
- Samreen as an agile, intelligent masked ally.

Do not silently replace the user's fan-fiction character names during the current Season 1 development. Keep the rights note visible in release planning.

---

# 16. PRODUCTION DOCUMENTATION AND MEMORY

Keep these documents current as the project evolves:

- `CHANGELOG.md`: what changed, why, and which version is authoritative.
- `TIMELINE_AND_CONTINUITY.md`: dates, ages, events, injuries, costumes, relationships, and knowledge states.
- `VOICE_BIBLE.md`: approved voice identities, pronunciation, settings, and audio references.
- `ASSET_MANIFEST.md`: every generated/approved asset and its source.
- `STORYBOARD_INDEX.md`: scene and shot progress across all episodes.
- `QC_CHECKLIST.md`: rejected clips, continuity issues, render checks, and final approvals.
- `PROGRESS.md`: current phase, completed work, next task, blockers, and exact file paths.

At the end of each substantial work session, update `PROGRESS.md` and the relevant bibles. A new Claude session must be able to continue by reading project documentation rather than relying on chat history.

When changing an approved story decision, update all affected documents and explain the downstream continuity impact. Do not leave contradictory versions in different folders.

---

# 17. FINAL CREATIVE STANDARD

The series should feel like a serious Indian cinematic thriller, not a collection of disconnected AI-generated clips.

The audience should:
- Care about Subhan and Samreen before the betrayal.
- Understand how Rehan manipulates Samreen without excusing his actions.
- Feel the devastation of Subhan's fall.
- Be unsettled by the haunting and curious about its mechanism.
- Feel the emotional complexity when Subhan is revealed to be alive.
- Understand why the pregnancy creates danger.
- Anticipate Batman's arrival before seeing him.
- Feel the menace of Rehan's armed army and the Bane reveal.
- Believe Batman is genuinely in danger.
- Be surprised and moved by Catwoman's entry, while recognising the clues that made it possible.
- Feel that Batman and Catwoman win through trust, preparation, intelligence, and teamwork.
- Leave Season 1 with emotional closure and a credible future for the characters.

Always prefer **story logic over spectacle, character emotion over empty dialogue, readable action over random fast cuts, and visual continuity over quantity of generated clips**.

**End of master context.**
