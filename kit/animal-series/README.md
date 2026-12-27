# Animal secrets series

Narrated 2D Shorts, 1080x1920, 30-60 s. An animal does something strange, "you" guess wrong, the real reason is sweet, and a cliffhanger leads to the next part. The files as they are make Part 1, "Penguin and the rock" (40 s).

## Voice (tested and working since 2026-12-25: Kokoro, stock voice `am_fenrir`, speed 1.12)
Run `bash setup_voice.sh` once per session: it installs the engine and downloads the model to `~/tts`. `vo.py` already uses it, so nothing has to be put in by hand. Keep `am_fenrir` as the narrator of the series. `vo.py` prints what speech recognition heard and how many words it understood: reword a line that is misheard. If the download is refused, the voice is not ready.

- `vo.py`: list `L` is (scene number, words, pause after). It writes the voice and `tl.json`, the time of every line and word. Lines without a full stop at the end are spoken together with the next line.
- `mk.py`: drawings. `pg()` draws a penguin (scarf = he, pink earmuffs = `fem`, purple hat = `thief`), `stone()`, `nest()`, `beach()`, `burst()`, `label()` the tilted coloured words, `cap()` the one-word captions. `s0`-`s13` are the scenes and use the line starts `A(n)` and ends `B(n)`.
- `aud.py`: music and sound effects, placed by the line starts `A[n]`.
- `bash build.sh OUT.mp4 preview`, then `python3 still.py s.jpg 1 5 9 ...` to look; `bash build.sh OUT.mp4` for the video.

Look: thin dark outlines, paper texture, slow camera moves, a new picture every 2-3 seconds, one white caption word at y=1330, one tilted coloured label near y=420, a red cross on the wrong guess, short cutaway jokes.
Voice to aim for: lively American narrator, median pitch near 150 Hz with a wide range (about 105-240 Hz), pauses near 0.3 s, music well below the voice. Use a stock voice, never a copy of a real person's.

## Cat drawings: `cat-box/`
`vo.py`, `mk.py` and `aud.py` for "Cat and the box" (40 s). Copy this whole folder to a work folder, then copy the three files over the originals. New drawings: `cat()` sitting cat, `hd()` cat head (glasses, towel, happy, lid), `boxcat()`/`boxB()`/`boxF()` cat in a box, `castle()`, `sofa()`, `man()` a person (standing or sitting), `vac()` sneaky vacuum, `rm(offset, night)` living room with a Christmas tree.

## Dog drawings: `dog-sock/`
`vo.py`, `mk.py` and `aud.py` for "Dog and the sock" (39 s). Use like `cat-box/`. Drawings: `dog()` sitting golden retriever, `trot()` walking, `lie()` lying, `dh()` dog head (sock, happy, tongue, phones, ear, lid, sad), `sock()` with colors, `stink()`, `door()`, `bed()`, `toy()`, `basket()`, `man()`/`face()` with `long:1` for a woman with long hair, `rm(offset, night)` living room without a Christmas tree.

## Squirrel drawings: `squirrel-nut/`
`vo.py`, `mk.py` and `aud.py` for "Squirrel and the fake nut" (36 s). Use like `cat-box/`. Drawings: `sq()` sitting squirrel (arms hold, pat, down, up, think, hide; `f:-1` puts the tail on the left), `sh()` squirrel head (nut, puff, mask, grin, happy, sad, lid; colors `GR`, `RD`), `acorn()` (face, ghost), `jay()` blue jay, `feather()`, `hole()`, `dirt()`, `trunk()`, `snow()`, `cutg()` ground cut open, `yd(offset, night)` snowy back yard with a fence and an oak.

## Fox drawings: `fox-snow/`
`vo.py`, `mk.py` and `aud.py` for "Fox and the snow dive" (36 s). Use like `cat-box/`. Drawings: `fx()` sitting fox (arms down, up, think; `sc` scarf color; `f:-1` tail on the left), `fh()` fox head (ear, snowy, bag, happy, sad, lid, big), `leap()` jumping fox from the side, `stuck()` head down in the snow, `mouse()`, `comp()` compass, `bag()` lunch bag, `mound()` moving snow with eyes, `cuts()` snow cut open, `puffs()`, `arcs()` sound waves, `fld(kind, offset)` open field (0 snowy day, 1 snowy night, 2 spring).

## Sea otter drawings: `otter-kelp/`
`vo.py`, `mk.py` and `aud.py` for "Otter and the seaweed" (36 s). Use like `cat-box/`. Drawings: `fl()` otter floating on its back (`pup:1` fluffy baby, `wrap` 0-1 seaweed, arms chest, up, hug), `bu()` otter standing in the water (arms down, up, reach, face), `sw()` swimming from the side, `oh()` otter head (happy, sad, sleep, shades, tear, open), `kelp()`, `leaf()`, `crab()`, `clam()`, `palm()`, `sign()`, `sea(kind, offset)` (0 day, 1 night, 2 warm beach), `wat()` front water, `under()` under water.
