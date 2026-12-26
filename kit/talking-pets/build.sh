#!/bin/bash
# bash build.sh OUT.mp4   (after vo.py); makes music, renders, joins, writes sheet.jpg
set -e; cd "$(dirname "$0")"; python3 aud.py
N=$(python3 -c "import sys;sys.argv=['x','n'];import mk;print(mk.NF)"); H=$((N/2))
python3 mk.py r 0 $H a.mp4 >/dev/null & P=$!; python3 mk.py r $H 99999 b.mp4 >/dev/null; wait $P
printf "file a.mp4\nfile b.mp4\n" > v/l.txt; cp a.mp4 b.mp4 v/
(cd v && ffmpeg -y -loglevel error -f concat -i l.txt -i ../mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000 -c:a aac -b:a 192k -shortest -movflags +faststart ../out.mp4)
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 out.mp4)
ffmpeg -y -loglevel error -i out.mp4 -vf "fps=20/$D,scale=270:-1,tile=10x2" -frames:v 1 sheet.jpg
mv out.mp4 "$1"; echo "done $1 $D s"
