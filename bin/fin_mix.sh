#!/bin/bash
# montage + mix + mux + QC ; usage : fin.sh <jobdir>
set -e; J=$1; cd $J; for i in ${2:-0 1 2 3}; do python3 /root/le-dossier/bin/compose.py timeline.json $i 4 & P="$P $!"; done; for p in $P; do wait $p; done
for i in 0 1 2 3; do echo "file video_muette_$i.mp4"; done > seg.txt; ffmpeg -v error -y -f concat -i seg.txt -c copy video_muette.mp4; python3 /root/le-dossier/bin/mix.py $J
ffmpeg -v error -y -i video_muette.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -movflags +faststart -shortest final_hd.mp4
rm -rf qc; mkdir -p qc; for t in 0 0.5 1 2 3; do ffmpeg -v error -y -ss $t -i final_hd.mp4 -frames:v 1 -vf scale=540:-1 qc/t$t.png; done
ffmpeg -v error -y -i final_hd.mp4 -vf "fps=1,scale=240:-1,tile=11x5" -frames:v 1 qc/planche.jpg
python3 -c "
import json;p=json.load(open('phrases.json'));open('transcript.txt','w').write(' | '.join(f\"{x['t0']} {x['txt']}\" for x in p))"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,channels:format=duration -of compact final_hd.mp4
ffmpeg -i final_hd.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
