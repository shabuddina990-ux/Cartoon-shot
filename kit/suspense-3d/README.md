# 3D suspense Shorts (three.js, English, one voice per character). Both daily slots since 2026-12-31
First episode: "It's Not Dad" (AI copy of Dad's voice at the door, 3 AM). The files here are that episode; the user liked it and wants more like it.

## THE OPENING (most important, rule since 2026-12-31)
The user reads "stayed to watch" about 60% in YouTube Studio and wants at least 70 to 80%. Compared frame by frame, the first five openings failed because: Dad = empty door from far away and no voice for 1 second; Flat Tire = almost black, the man appears after 0.7 s; Hotel = backs of heads for 2 s; Two Drivers and Boss, first version = people standing still with calm faces. So:
- Frame 0: one terrified face close to the camera (eyes and mouth wide, hands up), looking around, and the danger already behind it, moving toward the camera. The picture must work without sound and without text.
- The threat runs, leans or reaches in; the camera pushes in fast and shakes a little. Nobody stands with hanging arms in the first 3 seconds.
- 4 to 5 pictures in the first 2.7 seconds, cut on words: face, threat, close-up of the threat, second close-up, both.
- First word before 0.2 s, a hit in the sound at 0, a short whoosh and thump on every cut (mix.py adds them to a finished sound).
- Hook text at y 290 to 300 (never over eyes), captions never over the mouth.
- Look at stills at 0, 0.15, 0.3, 0.55, 0.8, 1.2, 1.7, 2.2, 2.6. Examples: SH[0] and the next shots in rideshare-two-drivers/story.js and boss-deepfake-call/story.js.
- After the opening: no shot longer than 2.5 seconds without a change of picture, movement in every shot, and cut every line that does not move the story. 25 to 35 seconds in all.

### First result, 2026-12-31 (Two Drivers, on YouTube 21:34 IST)
Studio after 29 minutes and 131 views: 45.8% stayed, 54.2% swiped. A small sample, but no sign that fast cuts alone help. The best video so far, It's Not Dad (2.8K), opens slowly but is understood at once: "IT SOUNDS LIKE DAD. IT'S NOT DAD." "WHICH ONE IS FAKE?" needs the viewer to know first what the two people are. So for the next NEW stories, test clarity first:
- One place everybody knows (own front door, bedroom, phone, car), one person, one threat. No crowd, no second object.
- Hook text says the whole problem in plain words a 10-year-old gets without sound ("MOM IS CALLING. MOM IS HERE."), the first spoken line says the same.
- One strong face or threat held for about 1.5 seconds, then the second picture that contradicts it. At most 3 pictures in the first 3 seconds.
Write in series.md which kind each video is (fast or clear), so that the shares can be compared after 24 hours.

## Make an episode
Work in a copy: `cp -r kit/suspense-3d /tmp/ep && cd /tmp/ep && bash setup.sh <repo>/kit/experiment` (ends with "3d kit ready").
1. vo.py: `RO` = roles (stock voice, speed, pitch), `L` = lines (role, text, pause after). Run it: writes st.npz (a stem per role) and tl.json (line and word times, mouth envelope). "??" lists lines heard differently: reword unless only spelling or numbers differ.
2. s.html: `person({...})` characters (Mia, Mom, Dad; styles mia/mom/dad), `hoodie()` hidden figures, the house inside (z>0, front door at z=0) and outside (z<0). `SH` = the shots [start time, function(t)], tied to the lines with A(i) start and B(i) end. Each shot calls inside() or outside(), poses people (`m:talk(t,'ROLE')` moves the mouth; fear, mad, up, tired, sm; lx/ly eyes; al/ar hand positions), then setC(camera, target, fov), kl(key light), rl(rim light).
   All of SH, the clock texts, the UI flags, the flashes FL, the hook text in over(), `ring`, `spk.visible` and CO (caption names and colours) belong to the old story: change them all.
3. `python3 drv.py still s1.jpg 0.5 3 6 ...` at least one still per shot, look, fix, look again. A new camera is wrong the first time more often than not.
4. aud.py: voices with speaker and phone filters, rain, wind, drones, heartbeat, stings, doorbell. Its indexes A[..]/B[..] and the `out` list belong to the old story: change them all. Voice over rest should stay 15 dB or more.
5. `bash build.sh out.mp4` (about 6 to 10 minutes on 2 cores), then read what chk.py heard and look at a sheet of the finished file.

## What was learned
- fov is multiplied by 1.34 indoors; a close-up needs the camera about 1 m from the face. A face looking at the door or the panel is only visible from beside the door, turn her body toward the camera.
- Light faces from the camera's side; other people in the shot must not stand in the speaker's shadow. Night outside needs strong lights (kl 60 to 170) or nothing shows.
- Figures behind the car: look over the hood or trunk, not through the cabin.
- Bottom 400 px and the lower right edge stay free; captions at y 1440.

## Stories
30 to 40 seconds (since 2026-12-30; the first two were 57 and 64). The strangest picture of the story is in the very first frame, bright and already moving, first word within 0.3 seconds, first cut within 2 seconds, hook text of at most 6 words: about half of the viewers swipe away right there. A new turn every 5 to 7 seconds, a reveal in the middle, a clever and safe way out, a last beat that comes back, and a question to the viewer. Home, phone, neighbour, camera, car park, elevator, camping: a different place and trick each time, so new sets and at least one new character. A real current US worry (scam calls, porch pirates, smart home, strange texts) works best.
Suspense only: no blood, weapons, violence, child in danger, real people or real cases, supernatural copycat of known films. Teach the safe thing (don't open, call 911, ask for a code word). Never copy another channel's story or characters; stock voices only.

## Second set: flat-tire-car/ (copy its files over the ones in your working copy to use it)
Mom and Mia inside a moving car at night: car interior, scrolling road with trees, mkCar(color, suv), a stranger at the window, gas station, dashboard screen, chips with a distance. The world scrolls, our car stays at 0 facing -z. Files in this folder are for other stories too: new place, new trick each time.

## Third set: hotel-tv/ (made 2026-12-30, 38 seconds)
Hotel room 217 (TV wall at z=0, bed at the back, smoke detector, desk phone) and a lobby with a front desk, both in s.html; clerk, Ava, Jay (style 'jay'). `RT`/`spy` draw a second camera's live picture onto the TVs: move `spy` for another angle. `UI.cam` = full-screen view of the hidden camera. `beam(from,to)` = flashlight.
- People at z 2.5 looking at the TV: camera at z 0.4 to 1.0, fov 52 to 62, aim at y 1.2 so the mouth stays above the captions.
- A phone voice with a short "Front desk." was heard wrong; a full sentence ("This is the front desk.") works.
- Download refused with 429 on a shared address: the message says how long to wait.

## Fourth and fifth set (made 2026-12-31): rideshare-two-drivers/ and boss-deepfake-call/
Here s.html is generated: edit story.js (people, set, SH shots, overlay), then `python3 gen.py .` in the working copy (it needs the folders hotel-tv and flat-tire-car beside it). gen.py also fixes the eyelids (no white band above the eyes) and adds person() options: beanie, scarf, muffs, stub.
- rideshare-two-drivers: snowy city street at night, ride(x) = white car with nose to the camera and a snowed-in plate, tablets card(bg, lines), phone close-up PN, diner front behind the person (FC), falling snow, drawBW = figure in the lit back seat window.
- boss-deepfake-call: office with a wall screen and a door, city window behind, laptop with a payment page. The screen shows a "studio" far away (ST positions); tvM uniforms: g = glitch, m = share of the second face, off = black.
- `WD(line, word)` gives the time of a word: cut on words, not on guessed seconds.
- Text on a tablet belongs in its top third, the caption covers the rest.

## Sixth set (made 2026-12-31): elevator-no-button/
Cabin (z 0..2.3, doors at z=0, BW = back wall, SW = side walls), garage P2 (GA) or lobby (LO) behind the doors; doors(0..1), floor display IP, button panel PP with lit states PT, loose hand for button close-ups (press), card CD. gen.py as above.
- The grin: person `man` has p.grin (default on while he is silent), a curved crescent of teeth on the face plus mad .9 and fear .35. This is by far the scariest face so far; without it he only looked sad.
- Shots in the lobby: hide CB (the cabin front throws a shadow on the faces).
- build.sh takes the opening cuts as CUTS=0.62,0.96,... and runs mix.py itself. Rendering took under 4 minutes.

## Seventh set (made 2026-12-31): box-with-eyes/
Street at sunset with houses on both sides (house(x, z, turn, wall color, door color)), porch, lawn, mkBox() = cardboard box with eyes, lid, gloved hands, legs and a wet look (set(t,{open,mad,lx,lid,hands,legs,run,wet})), water(t,on) = sprinklers, police(t) = car with blinking lights, phone PN with screens PS, HB = open box a person stands in.
- `sd` moves the blink: check that nobody blinks in frame 0.
- Phone in front of something: phone at x -0.065, the thing behind it at x 0.6, else one covers the other.

## Eighth set (made 2027-01-01): mirror-smiled/
Log cabin living room with a gold mirror on the wall z=0, car inside (CI, seen from the dashboard), rear-view mirror close-up (CM), cabin and car in the snow (EX). gen.py as above.
- The mirror is a hole in the wall: room() is built twice, the second with scale.z=-1, and a second copy of the person stands at z<0. So the reflection can do what it wants. Reading text in it = plane turned to the camera.
- addGrin(person) gives any character the grin; switch it with p.grin. Glitch lines over the glass: glit(t, strength).
- Faces seen from the mirror: call noW() (hides wall and reflected room) and put the camera at z -0.7, else the heads are cut off.
- The cabin has its own lamp: key light 7 to 9 for close-ups, 13 to 24 for wide shots, more burns the skin white.

## Ninth set (made 2027-01-01): mom-calling/
Kitchen at night (wall with a real window hole at z=0, yard and fence behind it, blind(0..1), stove, table TB with a second phone). gen.py as above.
- phone(t, x, y, z, scale, map, live) = big phone in a hand with a LIVE face on it: a copy of the person stands in a studio at x 50 or 60 (ST, UI.st) and is drawn into the screen; buttons and name are a transparent picture in front (PS). gl_(t, strength) = glitch. No glitch in frame 0, it hides the grin.
- lurk(t, x) = hooded man with round glasses outside the window. Put him at x -0.3, the window bar covers a face at x 0. He is half hidden behind the others from second 4 on.
- Two people side by side need the camera at z 3.2 or more, else the left face is cut off.

## Tenth set (made 2027-01-02): back-seat-caller/
Parking garage (GA, 30 m to the right at GX), guard's booth (BO) with a live monitor, car inside (CI, steering wheel and passenger seat in front), ignition close-up (IG), rear-view mirror (CM), key ring mkKeys(). gen.py as above.
- mcar = red SUV with see-through windows; inD(t) seats a person in it (scale .8, y .05, legs hidden, else the feet show under the car). Cameras that look into it stay below y 1.95, else the roof hides the face.
- The booth monitor is drawn by `spy` from the real garage scene when UI.mon is set (shot code at the end of story.js).
- Scary face close-up: key light from below ([-.15,.75,.85], strength 2.6) and low ambient.
- Keys in a hand: camera at z 2.9 or more, else the red fob is cut off.

## Eleventh set (made 2027-01-02): robot-stranger/
Hall with a red front door (window hole, smart lock LK, hand bolt BT), router WF and plug PG on the wall, the same door seen from the porch (PO at x 50, house number 12). gen.py as above.
- bot(t, {x, z, face, al, ar, hz, lean, col, li}) = home robot with grabber arms. face: 'live' = the man on the porch drawn into the screen, 'cute', 'off', 'e0' to 'e2' = evil with the mouth closed to open. UI.zm=1 brings the man's face closer on the screen: use it when the robot is small in the picture.
- lock(0..1, color), bolt(0..1), wifi(0/1), lurk(t, x) = the man behind the door window.
- On drawn faces, eyebrows must go down toward the nose, the other way looks sad.
