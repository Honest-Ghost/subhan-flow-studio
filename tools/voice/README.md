# Voice tools (tested 2026-11-17, cloud CPU)
Setup (Python 3.11): `pip install torch torchaudio kokoro misaki faster-whisper librosa pydub wavmark pypinyin cn2an jieba langid`; `apt-get install espeak-ng`; `git clone https://github.com/myshell-ai/OpenVoice ov && pip install --no-deps -e ov`; converter weights: `huggingface_hub.snapshot_download('myshell-ai/OpenVoiceV2', allow_patterns=['converter/*'], local_dir='ckpt')`.
- `kok.py <tsv>`: Kokoro TTS. TSV columns: name, voice, speed, text (Devanagari). Writes `out/<name>.wav`.
- `conv.py`: OpenVoice v2 conversion of source lines to reference voices (watermark on).
- `eval.py`: similarity at tau 0.1/0.3/0.6 + Whisper transcription.
Licences: Kokoro-82M Apache 2.0; OpenVoice code + V2 weights MIT; faster-whisper MIT. Re-check model cards before release.
