"""PLAN ONLY (not yet run). Re-voice every Ep1 dialogue line with the locked voices, time-fitted to the Veo take.

Pipeline per speaking shot (FLOW_SHOTLIST_V003.json, fields speaker + dialogue_devanagari):
 1. Word window: whisper (flow_transcribe or faster-whisper, language='hi') on the approved Veo clip
    -> first-word start / last-word end = the lip-sync window. Veo audio is a TIMING GUIDE only.
 2. TTS: Chatterbox Multilingual, language_id='hi', Devanagari text, locked reference per character:
      Samreen -> assets/voice_tests/v003/refs/VOICE_SAMREEN_REF_VEENA_VINAYA_V001.wav  (ex 0.6, cfg 0.4)
      Rehan   -> assets/voice_tests/v003/refs/VOICE_REHAN_REF_USER_V001.wav            (ex 0.5, cfg 0.5; menace lines 0.6/0.45)
      Subhan  -> assets/voice_tests/v004/refs/VOICE_SUBHAN_REF_USER_V002.wav           (ex 0.8, cfg 0.3, seed 11 = option A)
      Ammi / Siddiqui / Shera / Commentator -> one fixed library/clone voice each (to lock in VOICE_BIBLE)
    3 seeds per line; whisper each take; keep the take whose transcript matches the Devanagari (stray tail words trimmed).
 3. Time-fit: ratio = take_len / window_len. 0.85-1.15 -> ffmpeg atempo; outside that range -> regenerate with
    a pacing hint (commas / '...') rather than stretch. Align take onset to the first-word start (+-40 ms).
 4. Mix: duck the Veo dialogue band under the new line (keep Veo room tone/foley), add room reverb matched to the set
    (small room / hall / outdoor), loudness -16 LUFS dialogue. Output renders/S01E01/revoice_v001/<shot>.wav + <shot>_mix.mp4.
 5. Review: listen + whisper check + lip-sync spot check; log verdicts in renders/S01E01/PRODUCTION_LOG.md.
Watermarks: Chatterbox adds its Perth audio watermark; leave it in (never strip).
Run (later, after approval): python -I tools/voice/revoice_ep1.py 2F 2G ...   (CPU ~4-6x real time per line)
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SHOTS = {x["shot"]: x for x in json.loads((ROOT / "episodes/S01E01/FLOW_SHOTLIST_V003.json").read_text(encoding="utf-8"))}
CLIPS = [ROOT / "renders/S01E01/clips_v001", ROOT / "renders/S01E01/facetest_v002"]
OUT = ROOT / "renders/S01E01/revoice_v001"
VOICE = {
    "Samreen": ("assets/voice_tests/v003/refs/VOICE_SAMREEN_REF_VEENA_VINAYA_V001.wav", 0.6, 0.4, 7),
    "Rehan": ("assets/voice_tests/v003/refs/VOICE_REHAN_REF_USER_V001.wav", 0.5, 0.5, 7),
    "Subhan": ("assets/voice_tests/v004/refs/VOICE_SUBHAN_REF_USER_V002.wav", 0.8, 0.3, 11),
}


def latest_clip(shot):
    for d in CLIPS:
        c = sorted(p for p in d.glob(f"{shot}_v*.mp4") if "REJECT" not in p.name)
        if c:
            return c[-1]
    return None


def word_window(clip):
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(str(clip), language="hi", word_timestamps=True)
    words = [w for s in segs for w in (s.words or [])]
    return (words[0].start, words[-1].end) if words else None


def tts(text, ref, ex, cfg, seed, out):
    import torch
    import torchaudio as ta
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    m = ChatterboxMultilingualTTS.from_pretrained(device=torch.device("cpu"))
    torch.manual_seed(seed)
    w = m.generate(text, language_id="hi", audio_prompt_path=str(ROOT / ref), exaggeration=ex, cfg_weight=cfg)
    ta.save(str(out), w, m.sr)


def fit(src, dst, ratio):
    subprocess.run(["ffmpeg", "-y", "-i", str(src), "-filter:a", f"atempo={ratio:.3f}", str(dst)], check=True)


def main(shots):
    OUT.mkdir(parents=True, exist_ok=True)
    for s in shots:
        x = SHOTS[s]
        clip = latest_clip(s)
        if not clip or x["speaker"] not in VOICE:
            print("skip", s)
            continue
        win = word_window(clip)
        ref, ex, cfg, seed = VOICE[x["speaker"]]
        raw = OUT / f"{s}_raw.wav"
        tts(x["dialogue_devanagari"], ref, ex, cfg, seed, raw)
        print(s, clip.name, "window", win, "->", raw.name, "(fit + mix step to be finalised after the first review)")


if __name__ == "__main__":
    main(sys.argv[1:])
