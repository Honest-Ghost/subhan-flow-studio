#!/bin/bash
cd "/d/Subhan The Ghost Returns/SUBHAN_CLAUDE_CODE_STARTER"
L=renders/S01E01/EP1_CUT
python -X utf8 tools/build_ep1_sequence.py > $L/_v14_seq.log 2>&1 && python -X utf8 tools/analyze_clips.py > $L/_v14_an.log 2>&1 || { echo seqfail > $L/_v14_aud.log; echo finished >> $L/_v14_aud.log; exit 1; }
export EPVER=v14
python -X utf8 tools/build_ep1_v2_picture.py > $L/_v14_pic.log 2>&1 && python -X utf8 tools/overlay_names.py >> $L/_v14_pic.log 2>&1 && SONG_GAP="-4.9" SLAP="10SA2:4.3" BEEP="10U3Z:3.04-3.69" python -X utf8 tools/build_ep1_v2_audio.py > $L/_v14_aud.log 2>&1
echo finished >> $L/_v14_aud.log
