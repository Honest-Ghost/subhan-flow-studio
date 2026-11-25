# EP1 fill queue for account B (V007)

Every spoken line is **Devanagari inside the prompt**; every instruction is English. Roman Hinglish lives only in docs/STORY. First frames are local files in `ACCOUNT_B_PACK/stills/`.
Total if everything is rolled: **80 credits** (Veo 3.1 Lite, 10 each, 8 s). Priority 1 = fixes story jumps; 2 = replaces stills that need a voice or motion; 3 = optional.

| Pri | Shot | Beat | Line (Devanagari) | Still | Credits | Note |
|---|---|---|---|---|---|---|
| 1 | 5A | Noor Gali establishing: two houses, Rehan's cameras, Shera board |  | `stills/5A_F_v103.jpeg` | 10 | upload of the 1.3 MB PNG timed out twice; the JPEG (255 KB) is the same frame, upload it as is |
| 1 | 8A | Samreen's phone lights up at night; she looks at sleeping Ammi and goes (message text added as an edit overlay) |  | `stills/8A_F_v101.jpeg` | 10 | generic 'failed to generate' twice with the original prompt (medicine strips + phone insert), once more with a simplified one |
| 1 | 7E1 | Samreen: 'Waada?' | वादा? | `stills/7E1_F_v103_ROOF.jpeg` | 10 | failed at Flow twice (not charged) |
| 1 | 3D | Merit list: Subhan clutches his chest in mock dismay, Samreen smiles and joins her hands (the board shows the full names Samreen Fatima / Subhan ur Rehman) |  | `stills/3D_F_v104_FIX.jpeg` | 10 | failed twice at Flow (generic, not charged); first frame is the original image with only the surnames corrected on the board |
| 2 | 9C | Ammi with laddoos: 'Rehan came this morning... Beta, Subhan?' | रेहान सुबह आया था। कह रहा था तुमने हाँ कर दी। बेटा... सुभान? | `stills/9C_F_v101.jpeg` | 10 | now a still + push-in, needs Hindi voice |
| 2 | 4A | Rope competition: announcer calls Samreen (empty hall) | अब अगली प्रतियोगी... समरीन फ़ातिमा! | `stills/4A_F_v102_EMPTYHALL.jpeg` | 10 | now a still; the old Flow take was policy-blocked, do not reword, use the empty-hall composition |
| 2 | 10I | The ring in the gravel; he sits alone (very wide, long hold) |  | `stills/10I_F_v101.jpeg` | 10 | never generated; still + push-in used |
| 3 | 8K1 | Samreen, crying, grabs his wrist: 'Okay... yes' (re-roll only if the user rejects the older-looking face) | ठीक है! ठीक है... हाँ। | `stills/8K1_F_v101.jpeg` | 10 | crying close-up reads older than the locked look |

Full prompts: `FLOW_QUEUE_V007_ACCOUNT_B.json` (field `prompt`). Submit with `V006=1 EXTRA="" python tools/submit_v004.py ...` is NOT used for these; use `tools/submit_queue_v007.py` (reads the JSON, passes the prompt verbatim, first_frame from the still).