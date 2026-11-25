# VOICE BIBLE — SUBHAN: THE GHOST RETURNS (Season 1)

> **2026-11-18 SUPERSEDED IN PART (user decision):** dialogue is now English (with a few Hindi words) and the voices are **Flow/Veo's own preset voices**. §6 (Kokoro, Veena, OpenVoice, Chatterbox cloning, the locked clone references in §6.4–6.6) is **ARCHIVED, superseded, not deleted**; those files stay in `assets/voice_tests/` for reference and are not used. The active spec is `docs/bible/VOICE_LOCK_V2.md`. The pronunciation guide (§3) still applies to names (Samreen, Subhan, Rehan) and Hindi words.

**Version:** v0.1 · **Date:** 2026-11-17
**Language rule:** natural Delhi Hinglish, Roman script in scripts; spoken as an urban North Indian would speak it, never as "Hindi read by an English voice". English words are said the Indian way (*"process control"*, *"fail-safe"*, *"override"*).
**Audio locks:** one voice per character for the whole season. Age variants (college, present) use the **same voice**, with delivery changes only.

---

## 0. Status and constraints (verified 2026-11-17)
| Item | Fact | Source |
|---|---|---|
| ElevenLabs plan | Free tier, **9,983 of 10,000 characters used**, resets **16 Dec 2026** | `account_get_usage` read earlier today |
| Season dialogue volume | ~20,000 characters of spoken dialogue across 8 episodes (my parser's count, probably an undercount by 10–20%) | Script parse, this bible |
| With retakes (×3 typical) | ~60,000+ characters | Estimate |
| Runway speech | Gated on the free plan | `whoami` earlier |

**Conclusion:** the free ElevenLabs tier can't voice the season. It covers voice *design and tests* only (≈10k characters a month). Full dialogue needs either a paid plan (pricing not checked; check before deciding) or human voice actors. **Recommendation: human voices for Subhan, Samreen and Rehan** (they carry ~75% of the lines and the emotional weight), AI voices for the minor cast and temp tracks. That decision is the user's when we reach the audio phase; nothing is spent until then.

---

## 1. Leads

### SUBHAN — `VOICE_SUBHAN`
- **Profile:** male, late 20s–30, baritone-light, warm, slightly husky; Delhi urban Muslim household (soft *"ji"*, the occasional Urdu word that comes naturally, no forced *tehzeeb*).
- **College (Ep1):** quicker, higher energy, laughing through lines, teasing lilt.
- **Present (Ep3+):** slower, lower, clipped; long pauses; never shouts. In the suit, a near-whisper with no voice changer (the dark does the work).
- **Hurt (Ep7–8):** breath between words, the voice catches on the left-arm moves.
- **Design prompt (for ElevenLabs voice design / casting call):** "Young Indian man, 30, from Delhi, warm husky baritone, speaks Hinglish naturally, calm and restrained, intimate close-mic delivery, faint tiredness, no theatrical projection."
- **Test lines:** "Main tumhare jaisa nahi banunga. Isiliye zinda ho." · "Tum toh machine ki doctor ho." · "Samreen? Tum..."

### SAMREEN — `VOICE_SAMREEN`
- **Profile:** female, late 20s–31, clear mid-range alto, precise diction, Delhi Muslim household. Gets *quieter* and more exact when afraid, not shrill.
- **College:** dry, deadpan, quick; laughs short.
- **Present, Ep3–5:** muted, held back, flat with suppressed grief.
- **Ep6–8:** firm, decisive; in action, short commands and breath.
- **Design prompt:** "Indian woman, 30, Delhi, clear warm alto, precise and intelligent delivery, natural Hinglish, controlled emotion, close-mic, no breathy or sing-song quality."
- **Test lines:** "Usse chhod do, Rehan." · "Override se fail-safe band ho gaya. Ab feed line daba do, system khud lock karega. Process control, Subhan. Yaad hai?" · "Rassi pe darr nahi lagta."

### REHAN — `VOICE_REHAN`
- **Profile:** male, 30–34, heavy bass-baritone, unhurried, friendly on the surface, transactional ("maine bhara"). Old-Delhi-business cadence; drops into rougher street Hindi only when he loses control.
- **Unmasked:** reasonable, almost soft. Never shouts in Ep1–Ep6.
- **Masked (`VOICE_REHAN_MASKED`):** the same performance, processed in post: low-mid boost, slight chest resonance, a short metallic reflection, and the **regulator click on every exhale** (sound-design lock). Never pitch-shifted into a monster.
- **Design prompt:** "Indian man, 34, Delhi businessman, deep heavy bass-baritone, slow confident delivery, polite surface with menace underneath, natural Hinglish."
- **Test lines:** "Tumhe laga main anpadh hoon... toh bewakoof bhi hoon?" · "Teen saal tumne mujhe daraya. Ek mahina maine tumhe padha." · "Dus minute kaafi hain."

---

## 2. Supporting cast
| Voice ID | Profile | Design prompt (short) | Test line (from the scripts) |
|---|---|---|---|
| `VOICE_JUHI` | Female 32–35, Malayali-Delhi, brisk, kind, dry humour; light South Indian lilt on English words | "Indian nurse, 35, Malayali living in Delhi, brisk warm mezzo, dry humour, Hinglish with a light Malayali lilt" | "Koi baat nahi. Main hoon na, Mr. Unknown." |
| `VOICE_SHERA` | Male ~43, Garhwali ex-army, clipped, respectful ("bhai"), steady | "Indian ex-army man, 43, Uttarakhand accent, clipped steady baritone, few words" | "Bhoot nahi hai, bhai. Aadmi hai." |
| `VOICE_BUNTY` | Male 26, Delhi Punjabi street-tech, fast, nasal, cocky | "Young Delhi guy, 26, fast cocky Punjabi-Hinglish, slightly nasal" | "Default password pe chal raha hai. Koi bhi ghus sakta hai, bachcha bhi." |
| `VOICE_DAADI` | Female about 70, frail, warm, Urdu-tinged Delhi | "Elderly Indian Muslim grandmother, about 70, soft frail warm voice, Delhi Urdu-Hindi" | "Andar aa, beta. Chai pee ke jaana." |
| `VOICE_DOC` | Male ~50, Goan, smooth, amused, English-heavy Hinglish | "Goan Indian doctor, 50, smooth amused baritone, English-heavy Hinglish" | (Ep5 SC08 / Ep8 SC14 lines) |
| `VOICE_ACP` | Female ~45, calm authority, crisp | "Indian police officer, 45, calm crisp authoritative alto, Hinglish" | "Ye 'D' kaun hai? Isko banaya kisne? Pata karo." |
| `VOICE_GILL` | Male ~40, Punjabi, short | "Punjabi police inspector, 40, gruff short" | (one line) |
| Minor cast | Ramesh, Dr. Bedi, Ms. Kapoor, Mrs. Siddiqui, Yadav, Prof. Malhotra, Maulvi Sahab, Mrs. Gupta, Manager, guards, kids | AI or library voices, chosen per line. Lock a voice for the two who recur: **Mrs. Siddiqui** (Ep1, Ep4) and **Dr. Bedi** (Ep2, Ep3) | — |

---

## 3. Pronunciation and delivery guide
| Write | Say | Note |
|---|---|---|
| Samreen | *sum-REEN* | Not "Sam-reen" with an English "a". |
| Subhan | *sub-HAAN* | Stress on the second syllable; soft "h". |
| Rehan | *ray-HAAN* | |
| Kaalkoot | *KAAL-koot* | Long first "a". |
| Mallakhamb | *mul-la-KHUMB* | |
| khula | *KHU-la* | Islamic divorce initiated by the wife; never "khoola". |
| nikah | *ni-KAAH* | |
| "2:17" | "do satrah" (Hindi) in dialogue, "two seventeen" never | Motif number, always Hindi. |
| English technical words | Indian English | "process control", "fail-safe", "feed line", "override", "jammer" stay English. |

**Delivery rules:** no American intonation on Hinglish lines; no over-enunciated "news-reader" Hindi; no artificial "filmi" melodrama except Rehan's masked roar in Ep8 SC06.

---

## 4. Songs and non-dialogue voice
- **"Phiki Chai"** (original song): heard in Ep1 SC01 and SC03, used as the haunting song (Ep3–4) and hummed in Ep8 SC13. Needs: one short sung version (~30 s, two voices) + an instrumental music-box version for the hauntings. Original composition; no existing melody.
- **Breath and effort tracks** for the fights (Subhan, Samreen, Rehan masked) recorded separately from dialogue.
- **Mohalla walla** (background chatter): Delhi Hindi/Urdu, never English.

---

## 5. Pipeline (when we reach audio)
1. Lock voices: design or cast each lead; record the three test lines; user approves.
2. Dialogue: record per scene, file names `S01E0X_SCnn_<CHAR>_take<N>.wav`.
3. Lip-sync: only for shots where the mouth is visible and the generator didn't produce matching speech; tool choice decided after the pipeline test (cost unverified).
4. Masked Rehan processing chain saved as a preset and applied identically every time.

---

## 6. Free voice route (adopted 2026-11-17, pending the pipeline test)
**Problem:** Flow (Veo) speaks the dialogue in the clip with lip-sync, but has no voice-ID lock; the same description gives a slightly different voice each generation.
**Route:**
1. **Flow generates the dialogue in-clip** (performance + lip-sync). Every prompt with speech ends with the character's fixed voice line (§6.1). This narrows drift; it does not lock the voice.
2. **One locked reference voice per character** made with a free, commercially usable TTS: **Kokoro-82M** (Apache 2.0, ungated, 2 female + 2 male Hindi voices; used for the V001 tests) or **Indic Parler-TTS** (Apache 2.0, more named Hindi speakers, but gated: needs a free Hugging Face account and token). Or a consenting human recording. Saved as `assets/voice/VOICE_<CHAR>_REF_V001.wav` (~10 min of speech for training).
3. **Voice conversion pass** with **OpenVoice v2** (MIT code and weights; zero-shot, no training), run on CPU in the cloud session: the dialogue stem from every Flow clip is converted toward the character's reference voice, keeping Flow's timing and lip-sync. *(RVC dropped 2026-11-17: it needs an NVIDIA GPU to train; the user's laptop has integrated graphics.)*
4. Mix in the editor; the original Flow audio is kept only for ambience/SFX where it's clean.
**Avoid for this series (non-commercial licences):** Coqui XTTS-v2 (Coqui Public Model License), Meta MMS-TTS (CC BY-NC 4.0).
**Note:** Chatterbox Multilingual (MIT, Hindi) also works but watermarks every output and is reported as no longer maintained.
**Licence check before release:** re-read each model card (the above came partly from vendor blogs) and file copies in `production/rights/`.

### 6.1 Fixed voice lines for Flow prompts (append verbatim)
| Character | Voice line |
|---|---|
| Subhan | "He speaks Hinglish in a warm, slightly husky young male baritone, calm and quiet, Delhi accent." |
| Samreen | "She speaks Hinglish in a clear warm alto, precise and controlled, Delhi accent." |
| Rehan | "He speaks Hinglish in a deep heavy bass-baritone, slow and polite with menace underneath, Delhi accent." |
| Rehan masked | Same line + "voice muffled by a respirator, mechanical breathing between phrases." |
| Juhi | "She speaks Hinglish in a brisk warm mezzo with a light Malayali lilt." |
| Shera | "He speaks Hinglish in a clipped, steady ex-army baritone with a pahadi accent." |

### 6.2 Test results (2026-11-17, cloud CPU: 4 cores, no GPU)
| Step | Tool | Result |
|---|---|---|
| Reference voices | Kokoro-82M, voices `hf_alpha` (Samreen), `hm_omega` (Subhan), `hm_psi` (Rehan); Devanagari input | ~3.3x faster than real time on CPU. Whisper transcribes the output almost word for word, so Hindi pronunciation is good. Roman-script Hinglish input also runs (pronunciation not yet scored). |
| Conversion | OpenVoice v2 tone-colour converter, strength (tau) 0.1 / 0.3 / 0.6 | 1–2 s per line on CPU after a one-time ~13 s warm-up. **Words survive conversion** (Whisper transcripts unchanged). Voice similarity to the target (OpenVoice's own speaker embedding, cosine): Subhan 0.81 → 0.85, Rehan 0.75 → 0.79, Samreen 0.87 → 0.77 (worse; the source and target were already two similar female voices). Best strength: 0.3. |
| Watermark | OpenVoice adds an inaudible "@MyShell" audio watermark by default | Left on. |

**Verdict:** free and runs without a GPU, but the timbre shift is **modest**. It narrows the voice drift between Flow clips rather than making the voices identical. Ears decide: listening files are in `assets/voice_tests/` (each plays reference → source line → converted line).
**Limits found:** Kokoro has only 2 male Hindi voices, so Subhan and Rehan use both and Juhi/Shera/others have no Kokoro voice. Indic Parler-TTS (gated) would fix that.
**Next test:** convert a real Flow clip's dialogue once the first Flow test shot exists. That's the real use case and the only meaningful judge of this route.

### 6.3 Round 2: natural voices (2026-11-17, after the user rejected the Kokoro samples as robotic)
| Model | Licence (model card) | Gated | CPU speed (4 cores) | Notes |
|---|---|---|---|---|
| **Veena** (Maya Research, 3B) | Apache 2.0 | No | ~20x slower than real time (~75 s per 3–4 s line) | 4 voices: kavya, maitri, vinaya, agastya. No emotion tags yet (card lists them as future work). Pitch analysis puts all four above 190 Hz, so it may have no clearly male voice; ears to confirm. |
| **Chatterbox Multilingual** (Resemble AI) | MIT | No | ~4–5x slower than real time | Hindi; emotion "exaggeration" control; clones a voice from a reference clip. Watermarks output (Perth). One take hallucinated extra words at the end (trim/regenerate). |
| Kokoro-82M | Apache 2.0 | No | 3x faster than real time | Rejected by the user: robotic. |
| F5-Hindi (IIT Madras) | CC-BY-4.0 (attribution) | No | Not tested | Clones voice + delivery style from a reference clip; needs a fork of F5-TTS. Next candidate if Chatterbox isn't good enough. |
| Indic Parler-TTS / IndicF5 | Apache 2.0 / MIT | Yes (free HF account + token) | Not tested | |
Samples: `assets/voice_tests/v002/` (01–04 Veena voices, 05–06 Chatterbox default voice calm/angry, 07–09 Chatterbox cloning a Veena voice with emotion).

**Where real feeling comes from (key finding):** voice conversion (RVC/OpenVoice) keeps the *performance* of the source and changes only the timbre. So emotion has to come from the source: (a) a human acting the line (best), (b) Veo's in-clip dialogue in Flow, (c) an emotional TTS take. RVC then makes every source sound like the same character. RVC needs ~10 min of the target voice and CPU training time (untested here; the user's laptop has no GPU, so training runs in the cloud session).

### 6.4 Round 3: voices locked from user material (2026-11-17)
| Character | Reference | Source |
|---|---|---|
| Samreen | `VOICE_SAMREEN_REF_VEENA_VINAYA_V001.wav` | Veena speaker "vinaya" (Apache 2.0); user's only acceptable pick from round 2 |
| Subhan | `VOICE_SUBHAN_REF_USER_V001.wav` (13.3 s cut from "Subhan sample 2") | User-supplied recordings, 38 s total |
| Rehan | `VOICE_REHAN_REF_USER_V001.wav` (13.5 s cut from "sample voice for rehan 4") | User-supplied recordings, 55 s total |
- Clone engine: Chatterbox Multilingual (MIT), zero-shot, `language_id='hi'`, Devanagari input; script `tools/voice/clone_test_v003.py`. CPU speed ~4–6x slower than real time.
- Results in `assets/voice_tests/v003/`. Two takes ran on past the line (model hallucinated extra words) and were trimmed; always check each take with Whisper before use.
- RVC: not enough material yet (needs ~10 min per voice). Zero-shot cloning is the working route until more recordings exist.
- Best quality route stays: the same people who recorded the references perform the real dialogue; cloning/TTS only fills gaps.

### 6.5 Round 4: Samreen + Rehan approved; Subhan re-cut (2026-11-18)
- **Approved by user:** Samreen (Veena vinaya ref) and Rehan (`VOICE_REHAN_REF_USER_V001.wav`). Locked.
- **Subhan** asked to be more natural and energetic. New reference `VOICE_SUBHAN_REF_USER_V002.wav` (15.9 s) joins the two liveliest parts of "Subhan sample 2" (1.0–8.4 s and 14.5–23 s, chosen by pitch range and loudness; the low, flat 9–12 s stretch is excluded). Exclamation punctuation in the text, cfg 0.25–0.3.
- Options in `assets/voice_tests/v004/`: A = exaggeration 0.8, B = exaggeration 1.15 (faster, punchier). Takes trimmed at the last correct word (the model adds stray words at the end).

### 6.6 Subhan locked (2026-11-18)
User chose **option A**: reference `VOICE_SUBHAN_REF_USER_V002.wav`, Chatterbox exaggeration 0.8, cfg 0.3, seed 11. All three lead voices are now approved: Samreen (Veena vinaya), Rehan (`VOICE_REHAN_REF_USER_V001.wav`), Subhan (V002, option A).
