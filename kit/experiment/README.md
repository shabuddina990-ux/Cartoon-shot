# Experiment series: "Can we turn this into a machine?"

Narrated 2D Shorts, 1080x1920, 35-55 s. Ruby the inventor and her dog turn an everyday thing into a machine, step by step, and every step teaches one true idea. The files as they are make Part 1, "Couch into a hovercraft" (39 s).

How a story is built: show the finished crazy machine moving in the first 2 seconds, then go back to the start. Try the simple way, it fails, name the reason in plain words (friction, leaks), fix it with one household thing, show the inside cut open, it works, a big moment, the real machine that works the same way, then one funny problem that leads to the next part. The science must be true. Nothing a child could copy and get hurt by: no fire, no mains wiring, no chemicals, no heights, no weapons.

- Voice: `bash setup_voice.sh`, narrator `am_fenrir`, speed 1.06, with the clearer sound chain in `vo.py`. It prints what speech recognition heard: reword until all words are understood, above all the first line.
- `vo.py` list `L`: (scene, words, pause after). `mk.py`: scenes `s0`-`s13` use line starts `A(n)` and ends `B(n)`. `aud.py`: music and effects, `motor()` is an engine or fan sound.
- Drawings: `ruby()` inventor (stand, a1/a2 hand targets, third value 1 = pointing finger, open, happy, sad), `dog()`, `couch()` (board, skirt, h lift, fan, on), `ride()` all together, `fan()`, `blower()`, `street(offset)`, `garage()`, `arrow()`, `puffs()`, `wind()`, `cross()`, `label()`, `burst()`. Captions show up to three words, the spoken one in yellow, at y=1420.
- `bash build.sh OUT.mp4 preview`, `python3 still.py s.jpg 1 5 9 ...`, then `bash build.sh OUT.mp4`.

Ideas not used yet: shopping cart into an elevator (counterweight), bathtub into a submarine (ballast), trash can into a steam-free water rocket model, bicycle into a washing machine (gears), umbrella into a wind turbine, bed into a boat (buoyancy), skateboard into a sail car.

Finished episodes keep their three scripts in a folder of their own; copy them over `vo.py`, `mk.py`, `aud.py` to rebuild.
- `bathtub-snow-tank/` (42 s). New drawings in its `mk.py`: `tub()` (base feet, wheels, tread; tilt, on = riders), `tread()` rug loop with rollers and spoons (n = how many), `rug()`, `spoon()`, `duck()`, `crew()`, `field(offset)` snowy dusk, `nightB` ski slope, `hill()`, `pine()`, `drift()`, `flakes()`, `spray()`, `bubbles()`, `snowman()`, `wheel()`, a snowcat in `s11`. In `aud.py`: `clack()` spoons, `crunch()` snow. Ground scrolls at roll * scale, so the tread does not slide.
- "called pressure" was heard as "cold", "boot" as "boat": use "we call that", "foot".
- `bunk-bed-claw-machine/` (42 s). New drawings in its `mk.py`: `room()` playroom at night, `lights()` fairy lights, `plush()` toys (kind 0 bear, 1 bunny, 2 cat, 3 frog, 4 unicorn), `bed()`, `machine()` bed with bar, skate and claw, `grab()` one full grab, `claw()` (op 1 open to 0 closed, ring), `hook()`, `skate()`, `tape()`, `above()` view from the top, port with `box()` in `s11`. In `aud.py`: `click()` winch, `boing()`, `squeak()`, `roll()`.
