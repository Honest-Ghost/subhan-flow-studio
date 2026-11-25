"""Build S01E01 FLOW_SHOTLIST_V005 (short cut, ~5-6 min) from V004 + screenplay_v4_short.md.
Reuses every finished/approved clip; new clips use V004 prompts with merged lines where noted; the rest are fallback stills
with a slow push-in and the line laid as audio (FLAGGED for the user). V004 is untouched.
Run: python -I tools/make_shotlist_v005.py
"""
import json
from pathlib import Path

EP = Path(__file__).resolve().parent.parent / "episodes" / "S01E01"
V4 = {x["shot"]: x for x in json.loads((EP / "FLOW_SHOTLIST_V004.json").read_text(encoding="utf-8"))}
CL = "renders/S01E01/clips_en/"
VT = "renders/S01E01/voice_test_v001/"
OLD = "renders/S01E01/clips_v001/"

# (shot, kind, edit_seconds, scene label, data)
#  kind: done (path), redo (done clip with a flaw, one re-roll), new (generate), fallback (still + push-in + line audio)
PLAN = [
 ("1A", "done", 6, "SC01 Cold open", OLD + "1A_v001.mp4"),
 ("1B", "done", 5, "SC01 Cold open", OLD + "1B_v001.mp4"),
 ("1C", "done", 5, "SC01 Cold open", OLD + "1C_v002.mp4"),
 ("1E", "fallback", 5, "SC01 Cold open", {"still": "renders/S01E01/frames_v002/1E_F_v004.png", "line": "Come out and face me.", "who": "Rehan", "why": "Flow policy block twice"}),
 ("1F", "done", 5, "SC01 Cold open", OLD + "1F_v001.mp4"),
 ("2D", "done", 7, "SC02 Lab", CL + "2D_EN_v001.mp4"),
 ("2E1", "done", 5, "SC02 Lab", VT + "2E1_EN_v001.mp4"),
 ("2E2", "done", 5, "SC02 Lab", VT + "2E2_EN_v001.mp4"),
 ("2F", "done", 8, "SC02 Lab", CL + "2F_EN_v001.mp4"),
 ("2G", "redo", 6, "SC02 Lab", CL + "2G_EN_v001.mp4"),
 ("3A2", "new", 6, "SC03 Canteen", {"line": None}),
 ("3B", "done", 5, "SC03 Canteen", OLD + "3B_v001.mp4"),
 ("3D", "fallback", 4, "SC03 Canteen", {"still": "renders/S01E01/frames_v002/3D_F_v002.png", "line": None, "who": None, "why": "merit-list insert (no speech)"}),
 ("3F", "done", 4, "SC03 Canteen", OLD + "3F_v001.mp4"),
 ("4A", "fallback", 4, "SC04 Rassi", {"still": "renders/S01E01/frames_v002/4A_F_v001.png", "line": "Next participant... from Chemical Engineering... Samreen Fatima!", "who": "Commentator", "why": "announcer line audio needed"}),
 ("4C", "done", 6, "SC04 Rassi", OLD + "4C_v001.mp4"),
 ("4D", "done", 6, "SC04 Rassi", OLD + "4D_v001.mp4"),
 ("4E", "done", 5, "SC04 Rassi", OLD + "4E_v002.mp4"),
 ("4F1", "fallback", 4, "SC04 Rassi", {"still": "renders/S01E01/frames_v002/4F1_F_v001.png", "line": "Aren't you scared up there?", "who": "Subhan", "why": "Subhan's question as audio over the steps still"}),
 ("4G", "new", 7, "SC04 Rassi", {"line": "Not of the rope. ... Of people on the ground.", "acting": "a tired honest half-smile, eyes on her bandage, quiet; then a soft truth, eyes drifting away, and she leans her head on his shoulder"}),
 ("5B1", "new", 6, "SC05 Padosi", {"line": None}),
 ("5C2", "new", 5, "SC05 Padosi", {"line": None}),
 ("5C3", "done", 5, "SC05 Padosi", VT + "5C3_EN_v001.mp4"),
 ("5F", "done", 7, "SC05 Padosi", VT + "5F_EN_v001.mp4"),
 ("5G2", "new", 6, "SC05 Padosi", {"line": None}),
 ("5I3", "fallback", 5, "SC05 Padosi", {"still": None, "line": "I live right here. Always have.", "who": "Rehan", "why": "handshake still (from 5I3 frame) + line audio"}),
 ("5J2", "new", 5, "SC05 Padosi", {"line": None}),
 ("6D", "fallback", 6, "SC06 Monitor", {"still": None, "line": "Make it six. They're paying.", "who": "Rehan", "why": "CCTV wall push-in; Rehan's line over it (also sets up the Okhla guards)"}),
 ("7C", "new", 7, "SC07 Ring", {"line": "Two years. Then I'll talk to Ammi. Properly. For now... this.", "acting": "hopeful and shy, a boyish grin, unwrapping the ring from tissue with slightly shaky hands, eyes on her"}),
 ("7E1", "fallback", 4, "SC07 Ring", {"still": None, "line": "Waada?", "who": "Samreen", "why": "ring close-up still; line audio"}),
 ("7E2", "new", 5, "SC07 Ring", {"line": None}),
 ("8E", "new", 6, "SC08 Parapet", {"line": None}),
 ("8F3", "new", 7, "SC08 Parapet", {"line": "Rehan bhai... I love Subhan. We're getting married. Don't say this again.", "acting": "stunned, a small step back, then steady and clear, eyes locked on his, voice quiet but unshakeable"}),
 ("8H", "new", 8, "SC08 Parapet", {"line": "You never had to ask. Because I was there. Say yes... or look down.", "acting": "standing on the parapet, calm, almost gentle, back to the drop, a half-smile, leaning out slightly on the last words"}),
 ("8K1", "new", 6, "SC08 Parapet", {"line": None}),
 ("8L", "fallback", 5, "SC08 Parapet", {"still": None, "line": "We'll tell Aunty tomorrow. Together.", "who": "Rehan", "why": "calm smoothing the envelope; she stays at the parapet"}),
 ("9A", "new", 6, "SC09 Rishta", {"line": None}),
 ("9C", "fallback", 5, "SC09 Rishta", {"still": None, "line": "Rehan came this morning. He said you agreed. Beta... Subhan?", "who": "Ammi", "why": "Ammi's question; Samreen opens her mouth, Ammi coughs"}),
 ("10D3", "new", 7, "SC10 Breakup", {"line": "I can't marry you. ... I don't love you, Subhan.", "acting": "eyes down then on the tomb, voice flat and tight, hands clasped, a swallowed breath before the last line"}),
 ("10E", "new", 7, "SC10 Breakup", {"line": None}),
 ("10G", "fallback", 6, "SC10 Breakup", {"still": None, "line": "There is no \"we.\" ... Don't look for me.", "who": "Samreen", "why": "ring set between the teas, she walks away; then the ring in the gravel (10I frame)"}),
 ("11B", "new", 8, "SC11 Hook", {"line": None}),
]
CARDS = 30  # title, two time cards, end card (credits not counted)


def main():
    out, tot, cnt = [], 0, {"done": 0, "redo": 0, "new": 0, "fallback": 0}
    for shot, kind, secs, scene, data in PLAN:
        secs = min(8, secs + 1) if kind != 'fallback' else min(7, secs + 2)  # let shots breathe (Veo renders 8 s anyway)
        x = dict(V4[shot])
        x.update(kind=kind, edit_seconds=secs, scene_v005=scene, from_v004=shot)
        if kind in ("done", "redo"):
            x["clip"] = data
            if kind == "redo":
                x["note"] = "red bindi/tilak on Subhan's forehead in the clip: ONE re-roll with 'no bindi, no tilak, no mark on the forehead'"
        elif kind == "new":
            if data.get("line"):
                x["dialogue_english"] = data["line"]
                x["acting"] = data["acting"]
                # rewrite the line and acting in the prompt (merged lines)
                p = x["prompt"]
                old = V4[shot]["dialogue_english"]
                x["prompt"] = p.replace(f'"{old}"', f'"{data["line"]}"').replace(V4[shot]["acting"], data["acting"])
            x["status"] = "to make (Lite, 10 credits)"
        else:
            x.update(fallback=data, status="FALLBACK: gated still + slow push-in + line audio (flag for user)")
        out.append(x)
        tot += secs
        cnt[kind] += 1
    (EP / "FLOW_SHOTLIST_V005.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    runtime = tot + CARDS
    gen = cnt["done"] + cnt["redo"] + cnt["new"]
    md = ["# S01E01 — Flow/Veo shot list V005 (SHORT CUT, ~5-6 min)", "",
          f"**{len(out)} shots: {cnt['done']} finished clips reused, {cnt['redo']} finished clip with ONE re-roll, {cnt['new']} new clips to generate, {cnt['fallback']} fallback shots (gated still + push-in + line audio).** "
          f"Generated clips in the cut: {gen}. Estimated runtime {runtime // 60}:{runtime % 60:02d} (shots {tot}s + {CARDS}s cards).",
          f"Credits: {cnt['new']} new × 10 = {cnt['new'] * 10}; +{cnt['redo']} re-roll × 10; allow ~20% re-rolls = about {round(cnt['new'] * 12 + 10)}. Built by `tools/make_shotlist_v005.py`. Rules: first frames only from gated stills; one speaker per clip; no rewording past a policy block.", ""]
    scene = None
    for x in out:
        if x["scene_v005"] != scene:
            scene = x["scene_v005"]
            md += [f"## {scene}", ""]
        k = x["kind"]
        head = f"### {x['shot']} · {x['edit_seconds']}s · {k.upper()}"
        if k in ("done", "redo"):
            md += [head, f"Clip: `{x['clip']}`" + (f" — {x['note']}" if k == "redo" else ""), ""]
        elif k == "new":
            md += [head, f"Line: \"{x.get('dialogue_english', '')}\" · speaker: {x['speaker']} · Flow look: {', '.join(x['flow_characters'])}", "```", x["prompt"], "```", ""]
        else:
            f = x["fallback"]
            md += [head, f"FALLBACK ({f['why']}). Still: `{f.get('still') or 'gated still of ' + x['shot']}`. Line audio: " + (f"{f['who']}: \"{f['line']}\"" if f['line'] else "none"), ""]
    (EP / "FLOW_SHOTLIST_V005.md").write_text("\n".join(md), encoding="utf-8")
    print(cnt, "generated clips in cut:", gen, "runtime", f"{runtime // 60}:{runtime % 60:02d}")


if __name__ == "__main__":
    main()
