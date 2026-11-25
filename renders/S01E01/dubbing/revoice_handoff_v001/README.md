# Re-voice sample hand-off v001 (for cloud run)
This PC can't run Chatterbox: no torch, no chatterbox, no faster-whisper, and only Python 3.14 is installed. As instructed, nothing heavy was installed.
- `clips/`: approved Veo clips 2E1 (Subhan), 2E2 (Samreen), 1E (Rehan). Copies; the originals are untouched.
- `refs/`: the locked voice references (VOICE_BIBLE §6.4–6.6).
- `windows.json`: Devanagari text, Chatterbox settings and word windows per clip.
- `revoice_ep1.py`: the plan script. Paths are relative to the repo root; adjust them for this folder.
Return the dubbed clips to `renders/S01E01/revoice_sample_v001/`. Keep the Chatterbox (Perth) watermark.
