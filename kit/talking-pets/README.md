# Talking pets kit (Instagram @petstalkback.in, Cantina "Jamaican Pet Trend" campaign)
Cast: Desmond the bulldog (`dog`, deep and grumpy), Miss Paulette the cat (`cat`, sassy), Lil Trevor the hamster (`ham`, tiny, anxious). Their owner is only ever "she".

1. `bash setup.sh` (ends with "setup ready").
2. Rewrite `episode.py`: SLUG, HOOK (2 short lines, second is yellow), LINES, CAPTION. Never repeat a story in `episodes.md`.
   - 10-13 short lines, 26-36 s of speech. Joke in the first 3 seconds, a new joke every line, a twist near the end.
   - Funny, relatable to US pet owners. Light Jamaican speech ("me", "di", "dat"), warm and clever, never mocking Jamaicans.
   - `say` is plain English; the accent is applied by vo.py. `ph` overrides with Kokoro phonemes.
   - `cap` pieces must match the spoken words. CAPITALS (3+ letters) turn a piece yellow.
   - moods: angry, squint, stare, deadpan, night (dark blue shot), silence (music stops before the line). `close=1` punches in.
   - Last lines: `show='sign'`, the dog holds the Cantina board and says to download Cantina; then one closing joke.
3. `python3 vo.py` prints what speech recognition heard: reword lines until the words are understood ("me/we" mix-ups and "me out" for meow are fine).
4. `python3 mk.py still 1 5 9 ...` writes still.jpg; look at it. Then `bash build.sh NAME.mp4` and look at sheet.jpg.

Campaign rules: new video every time, no reposts; sticker visible from the first 5 s to the end (automatic); main character holds the sticker at the end and asks viewers to download Cantina; #madewithcantina in the caption; never show Cantina negatively; good quality. Keep #ad, and at most 5 hashtags.
