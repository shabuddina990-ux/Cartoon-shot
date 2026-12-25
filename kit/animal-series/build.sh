#!/bin/bash
# bash build.sh OUT.mp4 [preview]
set -e
python3 vo.py; python3 mk.py; python3 aud.py; [ "$2" = "preview" ] && exit 0
N=$(python3 -c "import json;print(int(json.load(open('tl.json'))['D']*30))"); H=$((N/2))
python3 ren.py 0 $H p1.mp4 & A=$!; python3 ren.py $H $N p2.mp4 & B=$!; wait $A; wait $B
printf "file p1.mp4\nfile p2.mp4\n" > l
ffmpeg -v error -y -f concat -i l -i a.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-16:TP=-1.5 -ar 44100 -c:a aac -b:a 256k -shortest -movflags +faststart "$1"
ffprobe -v error -show_entries stream=width,height,nb_frames,duration -of csv "$1"
