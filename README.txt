NEPALI STREAMER RUNS - website project
======================================
index.html   = the finished game (ONE self-contained file). Double-click to play, or upload to any host (Vercel, Netlify...).

HOW THE GAME WORKS NOW
 * Crash rule: scraping the SIDE of a bus/train is the only survivable crash - Rawat dai comes closer; a 2nd crash while he is
   close = caught. Hitting a bus head-on, a barrier or a sign = caught immediately.
 * When caught you can WATCH AN AD to revive ONCE per run (a 5-second demo ad is built in; a real ad network can be connected later
   by defining window.showRewardedAd(callback) - callback(true) when the ad finished).
 * Coins from runs are banked and spent in the STREAMER SHOP. Every streamer has his own voice pack. Rawat dai never changes.

EACH STREAMER HAS HIS OWN FOLDER  (characters/<id>/)
   characters/mystreamer/
       character.json    {"name":"MY STREAMER","price":500,"accent":"#ff8a1f","order":5}
       images/           face.jpg (badge photo), head.png (glued on the 3D head), front.png (home-screen cut-out)  - all optional
       model/look.json   the 3D body: colours (skin, hair, top, pants, shoe), hairStyle: bun|short|long|cap (+capColor),
                         outfit: jacket|tee, scale 0.9-1.1.   See model/README.txt in any character folder.
       voice/            reply clips, 1-2 s after the ghost speaks (random)
       power/            shouts when he grabs a power-up (random)
   To add a streamer: copy one of the folders (e.g. streamer2), rename it, edit the files, put the photos and sounds in, run the build.
   Streamers without voice clips fall back to CR7 HORAA's voice pack until you add their own.
   (A fully custom rigged 3D model, such as a .glb with run/jump/slide animations, is not built in yet.)

OTHER SOUNDS (global)
   sounds/ghost/    ghost lines when he gets close      sounds/fun/    fun songs (1-2 per match)      sounds/caught/  game-over clips

AFTER ANY CHANGE: Windows double-click build.bat   |   Mac/Linux: python3 build.py     (needs Python 3)
   -> rebuilds index.html. Copying files alone does nothing - you MUST run the build.

ANDROID APK: the android/ folder (separate zip) is kept in sync by build.py. Raise versionCode in android/app/build.gradle for updates.
Credits: CR7 HORAA - concept | RAWAT Pharmacy - ghost | ANKIT KHANAL - developer | ankitkhanal7.com.np


--- v3 NOTES ---
* Fun-segment songs are PER STREAMER now: characters/<id>/fun/*.mp3 (no fallback; empty folder = no fun segment for that streamer).
* character.json flags:  "comingSoon": true  (greyed card, cannot be bought)   "starter": true  (owned from the first launch)
* CR7 HORAA is the starter ONLY FOR TESTING. When you finish testing: open characters/cr7/character.json, delete  "starter": true  and rebuild.
  Then the first playable streamer you un-flag as coming soon (e.g. Jhapalish) becomes the free starter automatically if his price is 0 - or set "starter": true on whoever you want.
* To release 2B Gamer / 4K Gaming Nepal: remove "comingSoon": true from their character.json and add their voice/ and fun/ clips.
* Prices (coins): Jhapalish 20,000 | 2B Gamer 45,000 | 4K Gaming Nepal 80,000 | CR7 HORAA 150,000 (most expensive).
* Players who have saved progress keep it; to test the fresh start, clear the browser's site data.

--- ANIMATIONS (v4) ---
* Fun songs and power voices belong to each streamer: characters/<id>/fun and characters/<id>/power (currently only CR7 has fun songs; his power folder is empty).
* Jump: 4 random animations (turn round mid-air to show the face, front flip, 360 spin, star jump). Dodge/roll: 4 random (forward roll, slide, duck, dive). Lane changes lean the body. Landing squashes.
* Caught: bus/truck = flung into the air, tumbles to the screen and sticks to it; barrier = face-plant; low sign = knocked flat on his back; ghost grab (second hit) = Rawat dai lifts you off the ground.

--- ENVIRONMENT (v5) ---
The road is a chain of zones (about 250-550 m each), picked at random every run, with a random SUNRISE or SUNSET sky each run:
  STREET    3 lanes, shops, wires and flags
  FOOTPATH  3 lanes + a raised footpath on the right: JUMP and swipe right to climb up (coins and benches up there; swipe left to step off)
  BRIDGE    3 lanes over water, cable pylons, lamps
  TUNNEL    3 lanes, dark, ceiling lights, a portal cut into the mountain
  MOUNTAIN ROAD  terraced hills on the left, guard rail and valley on the right
  2-LANE ROAD    one lane closed with red-white barriers
  1-LANE ROAD    no buses or trucks, only barriers to jump and beams to slide under
Normal jump = low hop. The JUMP BOOTS power-up gives a high jump that lands you ON TOP of a bus or truck: you run along the roof (coins up there) and drop to the road at the end.

* The fun segment now starts at a random SCORE (usually 500-2000, sometimes 2000-5000, rarely up to 10,000), not after a fixed time. Edit funScore() in game/index.html to change the ranges.
