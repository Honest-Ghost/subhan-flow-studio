# Flow library audit, account B (2026-11-19)

Method: `tools/reconcile_flow.py` lists every video in the Flow B project (`flow_assets`) and compares it with the downloaded files under `C:\Users\Irfan\flow-mcp-out\S01E01_epB_batch*`. Nothing was deleted in Flow; watermarks untouched.

## Result
- 41 videos in the library. 30 are renamed `S01E01_epB_batchNN-scene-NN` and every one of them is downloaded locally (0 missing).
- 11 videos carry Flow's own auto-titles. These are the ones the Studio did NOT collect.

| Flow title | What it is | Downloadable? | Action |
|---|---|---|---|
| Man speaking in dark room | **the new 1E** ("मर्द है तो सामने आ, भोसड़ीके!"), job 08677b39 marked "failed" by the Studio | yes | downloaded, passed, now `clips/1E_HI_r2_v001.mp4` |
| Man nods and speaks | **the new 7E2** ("हाँ, प्रॉमिस... पक्का।"), job d870da99 marked "failed" | yes | downloaded, passed, now `clips/7E2_HI_r4_v001.mp4` |
| Family members laughing together | an extra completed take of the 5C2/5C3 kitchen scene (Daadi, Subhan, Samreen laughing) | yes | downloaded to `clips/_orphans_B/unknown_FAMILY_MEMBERS_LAUGHING_TOGETHER.mp4`; not used (the passed 5C2/5C3 takes are in the sequence). Credit was probably paid. |
| Man speaking on rooftop | a failed 7E2 attempt (earlier take) | no (failed tile) | nothing to download |
| Man and woman talking quietly / Woman and man talking quietly | failed 7E1/7E2-type attempts | no (failed tile) | nothing to download |
| Announcer calling next rope-clim... | the first failed 4A attempt | no (failed tile) | refunded (audio failure) |
| Woman asking man a question / Woman asking man a promise | failed 7E1 attempts | no (failed tile) | refunded |
| Man and woman reading notice | failed 3D attempt | no (failed tile) | refunded |
| Woman prepares to climb rope | failed attempt (4E/4A family) | tile menu did not open | nothing to download |

## Cause
Flow finished the tile after the Studio had already given up on the job (the job was reported "failed ... nothing charged" after Flow's own retry, while Flow's library later showed a finished tile with a Flow-generated title). The Studio only renames and downloads the tile it is still waiting for, so a late or retried success is never collected and never appears in the Studio list. Evidence: the new 1E and 7E2 showed as "failed" in the Studio but existed, complete, in Flow. Credits for those finished tiles were spent (balance 647 to 317 across the day).

## Fix going forward
`tools/reconcile_flow.py` (library vs local files). Run it after every batch; `--download` fetches each auto-titled video one by one into `flow-mcp-out\S01E01_orphan_NN` (failed tiles have no Download item and are skipped). Then review and copy useful ones into `renders/S01E01/clips/` with a log line.

## Credits paid for clips never used
- The extra "Family members laughing together" take (about 10).
- The 9C two-person take with the old line (the Studio refused to cancel it; it was downloaded and later reused only in part as 9C1/9C3 via the single-speaker take) and the 9C5 cough takes (20, both failed review).
- The first 3D take (faces, namaste, bindi) and the first 9C take (wrong speaker): paid, not used.
- All refunded failed tiles ("Audio generation failed ... you will be refunded") were not paid.

## Account A
The Studio on port 8787 is currently attached to the account B project and Chrome (credits shown 317 = B). Account A's Chrome is not running, so A's library cannot be audited without relaunching A's Studio. A has about 18 credits left and every A clip is already in `renders/S01E01/clips/` (the A audit of 2026-11-18, `docs/FLOW_LIBRARY_AUDIT_A.md`, found no orphans).
