#!/bin/bash
cd "/d/Subhan The Ghost Returns/SUBHAN_CLAUDE_CODE_STARTER"
L=renders/S01E01/EP1_CUT
cd renders/S01E01/clips
for n in 9 10; do
  ffmpeg -loglevel error -y -i SAD${n}_NOSPEECH_r1_v001.mp4 -an -vf "setpts=2.0*PTS,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,format=yuv420p" -c:v libx264 -crf 14 -preset medium -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 tw$n.mp4 && ffmpeg -loglevel error -y -i tw$n.mp4 -f lavfi -i anullsrc=r=48000:cl=stereo -c:v copy -c:a aac -shortest SAD${n}_SLOW2x.mp4 && rm -f tw$n.mp4
done
cd ../../..
python -X utf8 tools/build_ep1_sequence.py > $L/_v6_seq.log 2>&1 && python -X utf8 tools/analyze_clips.py > $L/_v6_an.log 2>&1 || { echo seqfail > $L/_v6_aud.log; echo finished >> $L/_v6_aud.log; exit 1; }
export EPVER=v6
python -X utf8 tools/build_ep1_v2_picture.py > $L/_v6_pic.log 2>&1 && python -X utf8 tools/overlay_names.py >> $L/_v6_pic.log 2>&1 && python -X utf8 tools/build_ep1_v2_audio.py > $L/_v6_aud.log 2>&1
echo finished >> $L/_v6_aud.log
