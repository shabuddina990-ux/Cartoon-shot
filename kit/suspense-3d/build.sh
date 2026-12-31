#!/bin/bash
# Usage: bash build.sh out.mp4   (after vo.py and after the stills look right)
set -e
n=$(python3 -c "import json;print(int(json.load(open('tl.json'))['D']*30))"); h=$((n/2)); rm -f p1.mp4 p2.mp4
python3 drv.py render 0 $h p1.mp4 & a=$!; python3 drv.py render $h $n p2.mp4 & b=$!
python3 aud.py; python3 mix.py a.wav ${CUTS} am.wav; ffmpeg -v error -y -i am.wav -af loudnorm=I=-14:TP=-1.2:LRA=9 -ar 44100 a2.wav; wait $a; wait $b
printf "file p1.mp4\nfile p2.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -i a2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$1"
python3 chk.py
