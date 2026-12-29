# 3D suspense Short (three.js, English, several voices)
First video: "It's Not Dad" (AI voice at the door, 3 AM). Shown to the user on 2026-12-30, NOT approved or scheduled yet: do not post or use in the daily run until series.md says so.
1. `npm i three@0.170` here, voices as in kit/experiment/setup_voice.sh, then `python3 vo.py` (st.npz, tl.json)
2. `python3 drv.py still s.jpg 1 5 9` to look, then `drv.py render 0 960 p1.mp4` and `render 960 1921 p2.mp4` in parallel (about 10 min)
3. `python3 aud.py`, loudnorm to a2.wav, `chk.py` for intelligibility, concat and mux
