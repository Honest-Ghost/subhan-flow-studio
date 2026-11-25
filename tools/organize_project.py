"""Organise renders/S01E01 and friends. MOVE ONLY (never delete). Every move is logged in docs/TRASH_LOG.md.
Layout after running:
  renders/S01E01/clips/              every clip we keep (flat; name = SHOT_LANG_round_vN.mp4)
  renders/S01E01/FINAL_FOR_REVIEW/   rebuilt later from clips/ in story order
  renders/S01E01/frames_v001|v002|v011/  approved first-frame stills only (rejected ones moved)
  renders/S01E01/checks/             face sheets, face audits, gate sheets
  renders/S01E01/logs/               production logs and audits (markdown/json)
  renders/S01E01/dubbing/            re-voice hand-off bundle
  renders/S01E01/Trash/              everything moved out, by reason
Run once: python -X utf8 tools/organize_project.py
"""
import shutil
from pathlib import Path

R = Path(__file__).resolve().parent.parent
S = R / "renders/S01E01"
T = S / "Trash"
LOG = []


def mv(src, dst, why):
    src, dst = Path(src), Path(dst)
    if not src.exists():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():  # never overwrite
        dst = dst.with_name(dst.stem + "__dup" + dst.suffix)
    shutil.move(str(src), str(dst))
    LOG.append((str(src.relative_to(R)), str(dst.relative_to(R)), why))
    return True


def main():
    C = S / "clips"
    # ---- KEEP: clips into one library ------------------------------------------------
    keep = {
        # no speech / approved earlier
        "clips_v001/1A_v001.mp4": "1A_NOSPEECH_v001.mp4", "clips_v001/1B_v001.mp4": "1B_NOSPEECH_v001.mp4", "clips_v001/1C_v002.mp4": "1C_NOSPEECH_v002.mp4",
        "clips_v001/1F_v001.mp4": "1F_NOSPEECH_v001.mp4", "clips_v001/3B_v001.mp4": "3B_NOSPEECH_v001.mp4", "clips_v001/3F_v001.mp4": "3F_NOSPEECH_v001.mp4",
        "clips_v001/4C_v001.mp4": "4C_NOSPEECH_v001.mp4", "clips_v001/4D_v001.mp4": "4D_NOSPEECH_v001.mp4", "clips_v001/4E_v002.mp4": "4E_NOSPEECH_v002.mp4",
        # first Hindi round (Flow's own Hindi audio, pronunciation re-checked with Whisper-hi on 2026-11-18)
        "clips_v001/1E_v002.mp4": "1E_HI_r1_v002.mp4", "clips_v001/2F_v001.mp4": "2F_HI_r1_v001.mp4", "clips_v001/2G_v001.mp4": "2G_HI_r1_v001.mp4",
        "clips_v001/4B_v001.mp4": "4B_HI_r1_v001.mp4", "clips_v001/5B1_v001.mp4": "5B1_HI_r1_v001.mp4",
        "clips_v001/4F1_v002.mp4": "4F1_HI_r1_v002_FACEDRIFT_alt.mp4", "clips_v001/4F2_v002.mp4": "4F2_HI_r1_v002_FACEDRIFT_alt.mp4", "clips_v001/4G_v002.mp4": "4G_HI_r1_v002_FACEDRIFT_alt.mp4",
        "facetest_v002/2D_v002.mp4": "2D_HI_r1_v002.mp4", "facetest_v002/2E1_v002.mp4": "2E1_HI_r1_v002.mp4", "facetest_v002/2E2_v002.mp4": "2E2_HI_r1_v002_LINE_REPEATS.mp4",
        "facetest_v002/3A1_v002.mp4": "3A1_HI_r1_v002_FACEDRIFT_alt.mp4", "facetest_v002/3A2_v003.mp4": "3A2_HI_r1_v003_FACEDRIFT_alt.mp4",
        # English-speech round (picture kept; speech to be dubbed)
        "clips_en/2D_EN_v001.mp4": "2D_EN_v001.mp4", "clips_en/2F_EN_v001.mp4": "2F_EN_v001.mp4", "clips_en/2G_EN_v001.mp4": "2G_EN_v001_BINDI.mp4",
        "clips_en/4F1_EN_v001.mp4": "4F1_EN_v001.mp4", "clips_en/4G_EN_v001.mp4": "4G_EN_v001.mp4", "clips_en/5B1_EN_v001.mp4": "5B1_EN_v001.mp4",
        "clips_en/5G2_EN_v001.mp4": "5G2_EN_v001.mp4", "clips_en/5I3_EN_v001.mp4": "5I3_EN_v001.mp4", "clips_en/5J2_EN_v001.mp4": "5J2_EN_v001.mp4",
        "clips_en/6D_EN_v001.mp4": "6D_EN_v001.mp4", "clips_en/7C_EN_v001.mp4": "7C_EN_v001.mp4",
        "voice_test_v001/2E1_EN_v001.mp4": "2E1_EN_v001.mp4", "voice_test_v001/2E2_EN_v001.mp4": "2E2_EN_v001.mp4",
        "voice_test_v001/5C3_EN_v001.mp4": "5C3_EN_v001.mp4", "voice_test_v001/5F_EN_v001.mp4": "5F_EN_v001.mp4",
        # new Hindi round (after the reversal)
        "clips_en/3A2_HI_v001.mp4": "3A2_HI_r2_v001.mp4", "clips_en/5C2_HI_proof_v001.mp4": "5C2_HI_r2_v001.mp4", "clips_en/8E_HI_v001.mp4": "8E_HI_r2_v001.mp4",
        "clips_en/8F3_HI_v002.mp4": "8F3_HI_r2_v002.mp4", "clips_en/8H_HI_v002.mp4": "8H_HI_r2_v002.mp4", "clips_en/8K1_HI_v001.mp4": "8K1_HI_r2_v001_OLDERFACE.mp4",
        "clips_en/9A_HI_v001.mp4": "9A_HI_r2_v001.mp4", "clips_en/10D3_HI_v001.mp4": "10D3_HI_r2_v001.mp4", "clips_en/10E_HI_v001.mp4": "10E_HI_r2_v001.mp4",
        "clips_en/11B_HI_v001.mp4": "11B_HI_r2_v001.mp4",
    }
    for src, name in keep.items():
        mv(S / src, C / name, "KEEP: moved into the single clip library clips/")

    # ---- TRASH: rejected / test / duplicate --------------------------------------------
    rej = [("clips_en/5C2_EN_v001_REJECTED.mp4", "rejected_clips", "English 5C2: logo overlay, dissolves, face drift"),
           ("clips_en/3A2_EN_v001_REJECTED.mp4", "rejected_clips", "English 3A2: burned-in caption text"),
           ("clips_en/8H_HI_v001_REJECTED_samreen.mp4", "rejected_clips", "8H first take: Samreen's face not visible"),
           ("clips_en/8F3_HI_v001_FACEDRIFT_fallback.mp4", "rejected_clips", "8F3 first take: Rehan's face drift (v002 is used uncropped)"),
           ("clips_en/2E1_HI_proof_v001.mp4", "test_clips", "Hindi proof, failed (valve heard as wolf)"),
           ("clips_en/5F_HI_proof_v001.mp4", "test_clips", "Hindi proof, failed verification"),
           ("voice_test_v001/2E2_EN_R2V_v001_REJECTED.mp4", "rejected_clips", "reference-mode test: faces drift, wrong words"),
           ("voice_test_v001/2E2_EN_NAMEDVOICE_v001.mp4", "test_clips", "voice-name-in-prompt test"),
           ("clips_v001/1C_v001.mp4", "rejected_clips", "1C first take: rod vanishes"),
           ("clips_v001/1C_v002_FLAGGED.mp4", "rejected_clips", "1C flagged duplicate"),
           ("clips_v001/1D_v003_REJECTED_USER.mp4", "rejected_clips", "1D rejected by the user"),
           ("facetest_v002/3A2_v002_REJECTED.mp4", "rejected_clips", "3A2 earlier rejected take"),
           ("facetest_v002/2E1_LITE_v001.mp4", "test_clips", "early Lite test of 2E1")]
    for src, sub, why in rej:
        mv(S / src, T / sub / Path(src).name, why)
    for f in sorted((S / "facetest_v001").glob("*.mp4")):
        mv(f, T / "test_clips" / ("facetest_v001_" + f.name), "first face test (superseded)")
    for f in sorted((S / "clips_hi").glob("*")):
        mv(f, T / "duplicates" / ("clips_hi_" + f.name), "duplicate copy of a file kept in clips/ (or of a Trash item)")
    for f in sorted(S.glob("clips_*/*_contact.png")) + sorted(S.glob("voice_test_v001/*_contact.png")):
        mv(f, T / "contact_sheets" / f.name, "per-clip contact sheet (review aid; the final review list replaces it)")
    old = S / "FINAL_FOR_REVIEW"
    if old.exists():
        for f in sorted(old.iterdir()):
            mv(f, T / "old_review_export" / f.name, "first FINAL_FOR_REVIEW export (rebuilt in corrected story order)")
    # frames: rejected and hold
    for d in ("frames_v001", "frames_v002", "frames_v003"):
        for f in sorted((S / d).glob("*")):
            if "REJECTED" in f.name or "HOLD" in f.name:
                mv(f, T / "rejected_frames" / f"{d}_{f.name}", "rejected or on-hold first-frame still")
    # leftovers of the emptied source folders
    for d in ("clips_v001", "clips_en", "clips_hi", "voice_test_v001", "facetest_v001", "facetest_v002", "frames_v003"):
        p = S / d
        if p.exists():
            for f in sorted(p.iterdir()):
                if f.is_file():
                    if f.suffix == ".md":
                        mv(f, S / "logs" / f"{d}_{f.name}", "notes from an emptied folder")
                    else:
                        mv(f, T / "old_experiments" / f"{d}_{f.name}", "leftover file of an emptied folder")
            if not any(p.iterdir()):
                p.rmdir()
    # ---- logs, checks, dubbing -----------------------------------------------------
    for f in ["EDIT_NOTES.md", "EP1_AUDIT_V001.md", "FACE_AUDIT_V001.md", "FACE_GATE_V001.md", "POLICY_REWORDS_V001.md", "PRODUCTION_LOG.md", "PRODUCTION_LOG_EN.md", "devanagari_test_5C2_prompt.json"]:
        mv(S / f, S / "logs" / f, "tidy: logs live in logs/")
    for d in ("face_audit", "face_sheets", "frames_gate"):
        mv(S / d, S / "checks" / d, "tidy: checks live in checks/")
    mv(S / "revoice_handoff_v001", S / "dubbing" / "revoice_handoff_v001", "tidy: dubbing material lives in dubbing/")
    # ---- episodes, characters, tools --------------------------------------------------
    E = R / "episodes/S01E01"
    for f in ["FLOW_SHOTLIST_V001.json", "FLOW_SHOTLIST_V001.md", "FLOW_SHOTLIST_V002.json", "FLOW_SHOTLIST_V002.md", "FLOW_SHOTLIST_V003.backup_pre_devanagari.json", "ANIMATE_PLAN_V003.json"]:
        mv(E / f, E / "_archive_old_versions" / f, "old shot list / plan version (superseded by V006)")
    ch = R / "characters"
    for f in sorted((ch / "looks").glob("CAND_*_v2.jpeg")):
        if "SUBHAN_26" in f.name:
            continue
        mv(f, S / "Trash" / "unapproved_look_candidates" / f.name, "second candidate of a look (the approved one is kept)")
    for f in sorted((ch / "looks").glob("CAND_SUBHAN_26_v1.jpeg")):
        mv(f, S / "Trash" / "unapproved_look_candidates" / f.name, "first candidate of SUBHAN_26 (v2 approved)")
    for f in sorted((ch / "looks").glob("GATE_*.png")):
        mv(f, S / "checks" / "look_gate_sheets" / f.name, "face-gate comparison sheet")
    for n in (1, 2, 4):
        for who in ("SUBHAN", "SAMREEN"):
            mv(ch / "college" / f"CHAR_{who}_COLLEGE_REF_V001_{n}.png", S / "Trash" / "unselected_character_options" / f"CHAR_{who}_COLLEGE_REF_V001_{n}.png", "unselected college option (the _PICK file is kept)")
    tl = R / "tools"
    for f in ["add_devanagari_v003.py", "make_animate_prompts_v003.py", "make_frame_batch.py", "make_frame_prompts_v003.py", "make_shotlist_v002.py", "make_shotlist_v003.py", "voice_pitch.py"]:
        mv(tl / f, tl / "_archive_old_scripts" / f, "old script superseded by the V004+ tools")
    mv(tl / "__pycache__", S / "Trash" / "old_experiments" / "tools__pycache__", "python cache")
    # ---- write the log ----------------------------------------------------------------
    rows = ["# TRASH_LOG (moves only, nothing deleted; made 2026-11-18)", "",
            "Everything moved out of the working folders is listed here with the reason, so any file can be put back. `Trash/` is `renders/S01E01/Trash/`. "
            "KEEP rows show where kept clips now live (the single library `renders/S01E01/clips/`).", "",
            "| From | To | Why |", "|---|---|---|"]
    rows += [f"| `{a}` | `{b}` | {w} |" for a, b, w in LOG]
    (R / "docs/TRASH_LOG.md").write_text("\n".join(rows), encoding="utf-8")
    print(len(LOG), "moves logged")


if __name__ == "__main__":
    main()
