"""Build docs/EP1_DUBBING_SCRIPT.md + .json: for every clip that will be dubbed (English-speech clips kept, and fallback lines),
the Hindi line (Roman + Devanagari), the speaker and approved voice, the source clip, and the measured speech window of the
existing speech (librosa voiced span) = the target duration to fit. No voice tool is run here.
Run: python -X utf8 tools/make_dub_list.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import voice_measure as vm  # noqa: E402

R = Path(__file__).resolve().parent.parent
V6 = {x["shot"]: x for x in json.loads((R / "episodes/S01E01/FLOW_SHOTLIST_V006.json").read_text(encoding="utf-8"))}
VOICE = {"Samreen": 'Veena "vinaya" (VOICE_SAMREEN_REF_VEENA_VINAYA_V001.wav)', "Subhan": "option A (VOICE_SUBHAN_REF_USER_V002.wav, exaggeration 0.8, cfg 0.3, seed 11)",
         "Rehan": "approved clone of the user's reference (VOICE_REHAN_REF_USER_V001.wav)", "Ammi": "not approved yet (decide: Veena voice pitched older, or a Flow take)",
         "Commentator": "not approved yet (any neutral male TTS)", "Siddiqui": "not approved yet"}
VT = "renders/S01E01/voice_test_v001/"
CE = "renders/S01E01/clips_en/"
CLIPS = {  # shot: (clip file, how)
    "2D": (CE + "2D_EN_v001.mp4", "KEEP-AND-DUB"), "2E1": (VT + "2E1_EN_v001.mp4", "KEEP-AND-DUB + cutaway"),
    "2E2": (VT + "2E2_EN_v001.mp4", "KEEP-AND-DUB + cutaway"), "2F": (CE + "2F_EN_v001.mp4", "KEEP-AND-DUB + cutaway"),
    "2G": (CE + "2G_EN_v001.mp4", "KEEP-AND-DUB, crop/cover the bindi"), "4F1": (CE + "4F1_EN_v001.mp4", "KEEP-AND-DUB"),
    "4G": (CE + "4G_EN_v001.mp4", "KEEP-AND-DUB"), "5B1": (CE + "5B1_EN_v001.mp4", "KEEP-AND-DUB + cutaway"),
    "5C3": (VT + "5C3_EN_v001.mp4", "KEEP-AND-DUB"), "5F": (VT + "5F_EN_v001.mp4", "KEEP-AND-DUB"), "5G2": (CE + "5G2_EN_v001.mp4", "KEEP-AND-DUB"),
    "5I3": (CE + "5I3_EN_v001.mp4", "KEEP-AND-DUB"), "5J2": (CE + "5J2_EN_v001.mp4", "KEEP-AND-DUB + cutaway"),
    "6D": (CE + "6D_EN_v001.mp4", "KEEP-AND-DUB"), "7C": (CE + "7C_EN_v001.mp4", "KEEP-AND-DUB"),
}
FALLBACK = {  # still + push-in, line laid as audio; target = planned edit seconds
    "1E": "frames_v011/1E_F_v102_EMPTYROOM.jpeg", "4A": "frames_v011/4A_F_v102_EMPTYHALL.jpeg", "8L": "frames_v011/8L_F_v101.jpeg",
    "9C": "frames_v011/9C_F_v101.jpeg", "10G": "frames_v011/10G_F_v101.jpeg",
}


def main():
    rows = []
    for shot, (clip, how) in CLIPS.items():
        v = V6[shot]
        m = vm.measure(str(R / clip))
        rows.append(dict(shot=shot, speaker=v["speaker_v006"], voice=VOICE[v["speaker_v006"]], hinglish=v["dialogue_hinglish"], devanagari=v["dialogue_devanagari"],
                         source=clip, mode=how, speech_from=m.get("speech_from"), speech_to=m.get("speech_to"),
                         target_s=round((m["speech_to"] - m["speech_from"]), 2) if m.get("speech_to") is not None else None,
                         edit_seconds=v["edit_seconds"]))
    for shot, still in FALLBACK.items():
        v = V6[shot]
        rows.append(dict(shot=shot, speaker=v["speaker_v006"], voice=VOICE[v["speaker_v006"]], hinglish=v["dialogue_hinglish"], devanagari=v["dialogue_devanagari"],
                         source="renders/S01E01/" + still, mode="FALLBACK still + push-in, line as audio", speech_from=0.5, speech_to=None, target_s=max(2.0, v["edit_seconds"] - 1.5),
                         edit_seconds=v["edit_seconds"]))
    (R / "docs/EP1_DUBBING_SCRIPT.json").write_text(json.dumps(rows, ensure_ascii=False, indent=1), encoding="utf-8")
    md = ["# Ep1 dubbing script (prepared 2026-11-18; NO voice tool has been run)", "",
          "Dub only after generation finishes and the coordinator confirms. Every dubbed line: Whisper-hi check, loudness match (-16 LUFS dialogue), 50-150 ms crossfades, room tone bed. "
          "Target = measured span of the existing (muted) speech in the clip; fit the dub inside it (speed within about +/-12%).", "",
          "| Shot | Speaker / approved voice | Line (Hinglish) | Line (Devanagari) | Source | Mode | Target |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        t = f"{r['target_s']} s (speech {r['speech_from']}–{r['speech_to']} s)" if r["speech_to"] is not None else f"about {r['target_s']} s"
        md.append(f"| {r['shot']} | {r['speaker']}: {r['voice']} | {r['hinglish']} | {r['devanagari']} | `{r['source']}` | {r['mode']} | {t} |")
    (R / "docs/EP1_DUBBING_SCRIPT.md").write_text("\n".join(md), encoding="utf-8")
    print(len(rows), "rows")


if __name__ == "__main__":
    main()
