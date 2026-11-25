#!/bin/bash
cd "/d/Subhan The Ghost Returns/SUBHAN_CLAUDE_CODE_STARTER"
L=renders/S01E01/EP1_CUT
python -X utf8 tools/build_ep1_sequence.py > $L/_v5b_seq.log 2>&1 && python -X utf8 tools/analyze_clips.py > $L/_v5b_an.log 2>&1 || { echo seqfail > $L/_v5b_aud.log; exit 1; }
export EPVER=v5b
python -X utf8 tools/build_ep1_v2_picture.py > $L/_v5b_pic.log 2>&1 && python -X utf8 tools/overlay_names.py >> $L/_v5b_pic.log 2>&1 && python -X utf8 tools/build_ep1_v2_audio.py > $L/_v5b_aud.log 2>&1
echo finished >> $L/_v5b_aud.log
