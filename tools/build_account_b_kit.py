"""Build account_B_kit/: everything needed to continue Ep1 on another Flow account (copies; nothing is moved or deleted).
Contents: characters (picks, looks, support), the gated stills, the Hindi V006 prompts and the remaining-clip queue, voice spec,
tools, docs, and README steps. Run: python -X utf8 tools/build_account_b_kit.py
"""
import glob
import json
import re
import shutil
from pathlib import Path

R = Path(__file__).resolve().parent.parent
K = R.parent / "ACCOUNT_B_PACK"


def cp(src, dst_rel):
    src = Path(src)
    if src.exists():
        d = K / dst_rel
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, d)
        return True
    return False


def newest_frame(shot):
    c = []
    for f in glob.glob(str(R / "renders/S01E01/frames_v0*" / f"{shot}_F_v*")):
        n = Path(f).name
        if "REJECTED" in n or "HOLD" in n:
            continue
        m = re.search(r"_v(\d+)", n)
        c.append((int(m.group(1)), f))
    if shot in ("2D", "2E1", "2E2"):
        return str(R / f"renders/S01E01/frames_v001/{shot}_F_v001.png")
    return sorted(c)[-1][1] if c else None


def main():
    if K.exists():
        shutil.rmtree(K)
    K.mkdir()
    # characters
    chars = {
        "SUBHAN_COLLEGE": ("characters/college/CHAR_SUBHAN_COLLEGE_REF_V001_PICK.png", "Achird", "SUBHAN Achird EN college", "Indian English" ),
        "SAMREEN_COLLEGE": ("characters/college/CHAR_SAMREEN_COLLEGE_REF_V001_PICK.png", "Despina", "SAMREEN Despina EN college", ""),
        "SUBHAN_26": ("characters/looks/CAND_SUBHAN_26_v2.jpeg", "Achird", "SUBHAN Achird adult", ""),
        "SAMREEN_27": ("characters/looks/CAND_SAMREEN_27_v1.jpeg", "Despina", "SAMREEN Despina adult", ""),
        "SUBHAN_COLLEGE_PLAID": ("characters/looks/CAND_SUBHAN_COLLEGE_PLAID_v1.jpeg", "Achird", "SUBHAN Achird college", ""),
        "SAMREEN_COLLEGE_LOOSE": ("characters/looks/CAND_SAMREEN_COLLEGE_LOOSE_v1.jpeg", "Despina", "SAMREEN Despina college", ""),
        "SAMREEN_COLLEGE_TRACK": ("characters/looks/CAND_SAMREEN_COLLEGE_TRACK_v1.jpeg", "Despina", "SAMREEN Despina college", ""),
        "REHAN": ("characters/rehan/CHAR_REHAN_PRESENT_REF_V001.png", "Algenib", "REHAN Algenib present", ""),
        "REHAN_PAST": ("characters/rehan/CHAR_REHAN_PAST_REF_V001.png", "Algenib", "REHAN Algenib past", ""),
        "AMMI": ("characters/support/CHAR_AMMI_REF_V001.png", "Callirrhoe", "AMMI Callirrhoe", ""),
        "SHERA": ("characters/support/CHAR_SHERA_REF_V001.png", "Alnilam", "SHERA Alnilam", ""),
        "SIDDIQUI": ("characters/support/CHAR_SIDDIQUI_REF_V001.png", "Aoede", "SIDDIQUI Aoede", ""),
    }
    spec = []
    for name, (img, preset, vname, _) in chars.items():
        ok = cp(R / img, "characters/" + Path(img).name)
        spec.append(dict(flow_character=name, image=f"characters/{Path(img).name}", present=ok, voice_preset=preset, saved_voice_name=vname,
                         note="Create from this image (free). Voice: pick preset, add Customise performance text from docs/VOICE_LOCK_V2.md (age part per variant), Save new voice, attach. Info text: speaks natural Delhi Hindi (the Hindi rule replaced the English wording)."))
    (K / "B_CHARACTERS.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf-8")
    # remaining clip queue (V006 Hindi prompts), priority order
    v6 = {x["shot"]: x for x in json.loads((R / "episodes/S01E01/FLOW_SHOTLIST_V006.json").read_text(encoding="utf-8"))}
    tiers = [
        ("TIER 1 (story-critical, no other coverage)", ["7E1", "7E2", "8H", "8K1"]),
        ("TIER 2 (close-up redos in Hindi, replace English clips)", ["2E1", "2E2", "2F", "2G", "5B1", "5J2"]),
        ("TIER 3 (fallback shots that can become real clips)", ["1E", "4A", "8L", "9C", "10G"]),
    ]
    q = []
    for label, shots in tiers:
        for s in shots:
            x = v6[s]
            fr = newest_frame(s)
            if s == "8H":
                fr = str(R / "renders/S01E01/frames_v011/8H_F_v102.jpeg")
            if fr:
                dst = "stills/" + Path(fr).name
                cp(fr, dst)
                fr = dst
            q.append(dict(tier=label, shot=s, line_hinglish=x.get("dialogue_hinglish"), line_devanagari=x.get("dialogue_devanagari"), still=fr,
                          prompt=x.get("prompt_hi"), status_on_A={"7E1": "failed twice at Flow (not charged)", "7E2": "failed (browser closed), not retried", "8H": "first take rejected (Samreen face not visible); new still ready (8H_F_v102): ONE re-roll",
                                                               "8K1": "words ok, Samreen reads older: re-roll or fallback still + dub"}.get(s, "not generated in Hindi yet")))
    (K / "B_QUEUE.json").write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")
    # all gated stills
    for f in glob.glob(str(R / "renders/S01E01/frames_v011/*")):
        cp(f, "stills/" + Path(f).name)
    # finished clips index (paths only; clips stay where they are)
    done = [p.name for p in sorted((R / "renders/S01E01/clips_en").glob("*.mp4"))]
    (K / "FINISHED_CLIPS_INDEX.json").write_text(json.dumps({"folder": "renders/S01E01/clips_en/ and renders/S01E01/clips_v001/ and voice_test_v001/", "clips_en": done}, indent=1), encoding="utf-8")
    # docs, episode files, tools
    for rel in ["episodes/S01E01/screenplay_v5_hindi_short.md", "episodes/S01E01/FLOW_SHOTLIST_V006.json", "episodes/S01E01/FLOW_SHOTLIST_V006.md",
                "docs/bible/VOICE_LOCK_V2.md", "docs/FLOW_ACCOUNT_B_PLAN.md", "docs/EP1_DUBBING_TRIAGE.md", "docs/EP1_DUBBING_SCRIPT.md", "docs/EP1_DUBBING_SCRIPT.json", "docs/EP1_CLIP_MANIFEST.md", "docs/FLOW_ACCOUNT_LEDGER.md",
                "renders/S01E01/PRODUCTION_LOG_EN.md", "CLAUDE.md"]:
        cp(R / rel, "docs_and_episode/" + Path(rel).name)
    cp(Path("C:/Users/Irfan/.flow-mcp/characters.json"), "flow-mcp/characters.json")
    for f in ["submit_v004.py", "submit_frames_v004.py", "animate_prompt_v004.py", "gate_stills.py", "face_score.py", "face_sheet.py", "review_clip.py", "voice_measure.py",
              "start_flow_account_B.cmd", "make_shotlist_v006.py"]:
        cp(R / "tools" / f, "tools/" + f)
    cp(R / "tools/account_b_readme.md", "README_ACCOUNT_B.md")
    print("kit at", K)
    print("queue items:", len(q))


if __name__ == "__main__":
    main()
