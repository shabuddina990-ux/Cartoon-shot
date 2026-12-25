# Animal secrets series

Narrated 2D Shorts, 1080x1920, 30-60 s. An animal does something strange, "you" guess wrong, the real reason is sweet, and a cliffhanger leads to the next part. The files as they are make Part 1, "Penguin and the rock" (40 s).

- `vo.py`: list `L` is (scene number, words, pause after). It writes the voice and `tl.json`, the time of every line and word. `synth()` is the only place that makes speech.
- `mk.py`: drawings. `pg()` draws a penguin (scarf = he, pink earmuffs = `fem`, purple hat = `thief`), `stone()`, `nest()`, `beach()`, `burst()`, `label()` the tilted coloured words, `cap()` the one-word captions. `s0`-`s13` are the scenes and use the line starts `A(n)` and ends `B(n)`.
- `aud.py`: music and sound effects, placed by the line starts `A[n]`.
- `bash build.sh OUT.mp4 preview`, then `python3 still.py s.jpg 1 5 9 ...` to look; `bash build.sh OUT.mp4` for the video.

Look: thin dark outlines, paper texture, slow camera moves, a new picture every 2-3 seconds, one white caption word at y=1330, one tilted coloured label near y=420, a red cross on the wrong guess, short cutaway jokes.
Voice to aim for: lively American narrator, median pitch near 150 Hz with a wide range (about 105-240 Hz), pauses near 0.3 s, music well below the voice. Use a stock voice, never a copy of a real person's.
