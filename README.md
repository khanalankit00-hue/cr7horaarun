# v28 — Chests open after the run

- A road chest is only *collected* in the run ("CHEST COLLECTED!"). It is opened after the run ends, after the ad/revive offer (also after "No thanks").
- Opening screen: tap the chest 4 times (knock sounds, shaking, crack), it bursts open with an opening sound, then a reward sound (jackpot sound for 1000+ coins or 6+ keys). Several chests open one after another.

# v27 — Road chests, chests menu "coming soon", name stays English

- Game name "NEPALI STREAMER RUNS" is never translated.
- Menu CHESTS button now says SOON (tap = "Chests · Coming soon").
- **Road chests**: a rare golden chest appears on the road (max 4 per run, each spawn is a 40% chance, so many runs have none). Run into it to open it.
- Contents: coins or keys only. Coins: 10-500 most common, 501-1000 less, 1001-3000 very rare. Keys: 1-10, 1 most common, 10 extremely rare. No pity timer, no pattern.

# v26 — Chests, stickers and Nepali / English

- **Language switcher**: EN / ने pill on the menu (right side). Every on-screen text, button, banner and the share card switches; saved per device.
- **Chests**: new CHESTS button on the menu (red badge = keys). 1 key opens a chest: coins, a sticker emote, or a streamer outfit. Buy a key for 300 coins. A rare (epic+) drop is guaranteed every 5 chests.
- **Stickers**: 8 emotes; tap one on the chest screen to equip. It shows on the game-over screen and on the share card.
- Privacy / Terms pages stay English.

## v25 - Back to the original runner look
The runner and Rawat dai use the original model again (the box-style body with the streamer's face and jersey print), as in the version before the 3D experiments.
The Blender / three.js experiment is kept for later in `model3d/` and `game/assets/three-min.js`, `body-data.js`, `jacket_front.png` (not loaded by the game now).

## v24 - Real-lighting 3D engine for the runner (three.js)
The runner and Rawat dai are now drawn with WebGL (three.js, bundled as game/assets/three-min.js) using the same camera as the street:
physically based materials (leather jacket with grain + clearcoat, cloth, skin with soft sheen, glossy shoes), sky/street reflections, key + fill lights,
the streamer's face photo wrapped on the sculpted head, jersey prints and jacket details as decals. The old canvas renderer stays as a fallback:
it takes over if WebGL is missing or the phone is too slow (the game remembers that in save.gl / save.lod).
Body size on screen: BODY_SC in game/index.html (1.3).

## v23 - Real 3D model built in Blender (body only)
The runner is no longer made of boxes. `model3d/build_body.py` is a Blender (bpy) script that builds a realistic male body as separate parts:
skin (head, neck, hands), tee, leather jacket, cargo pants, sneakers, hair (bun / short / long) and a cap. It also adds a 15-bone skeleton with skin weights
and exports everything to `game/assets/body-data.js` (two detail levels: hi + lo; the game drops to lo by itself on slow phones).
The game bends the mesh with the same run / jump / roll / slide / dive animations as before.
To change the model: `pip install bpy numpy pillow`, edit model3d/build_body.py, run `python3 model3d/export_to_game.py`, then `python3 build.py`.
Outfits later only need to change the `tee` / `jacket` part (colour, print image or a new mesh) - the body underneath stays the same.
The leather jacket details (lapels, zip, pockets) are a picture on the jacket front: `game/assets/jacket_front.png`.
The Rawat dai ghost uses the same body in a white coat.

## v22 - Smooth realistic runner body
The blocky box body is replaced by smooth organic shapes: rounded chest and back, shaped shoulders, muscled arms and legs with elbow/knee joints, an egg-shaped head with jaw, proper hands and tapered shoes. All outfits, jerseys and poses still work. Code: `mLoft()` and the `MS.*` body kit in game/index.html. (Old box version saved as /tmp backup only; ask if you want it back.)

## v21 - Share-score card
After every run there is now a green SHARE SCORE button. One tap builds a 1080x1350 picture (streamer in the outfit they wore, big score, best/distance/coins, "Rawat dai caught me - can you beat me?" and your link) and opens the phone's share sheet. On a computer it downloads the PNG instead.
Your link is the `GAME_URL` constant near the top of `makeShareCard` in `game/index.html` (default https://cr7horaarun.vercel.app). Change it there if your address differs.

## v20 change
- **WATCH AD now shows your website**: the ad screen displays a screenshot of ankitkhanal7.com.np (`game/assets/ad_site.jpg`), your name and a VISIT WEBSITE button (the screenshot opens the site too). The 5 s countdown and revive work as before. Replace `ad_site.jpg` to change the ad.

## v19 change
- HORAA ESPORTS menu photo re-cut so both arms are included (the previous cut-out had lost them). The hands are still tucked in the pockets, as in the reference photo.

## v18 change
- HORAA ESPORTS is back on the realistic photo cut-out in the menu (the 3D body looked off). The `"menu":"3d"` option still exists if you ever want it. The in-game runner still wears the printed jersey.

## v17 change
- **Outfits show their real design in the game**: an outfit folder can now hold `torso_front.png` and `torso_back.png` (printed on the 3D runner's body, e.g. the jersey logos and the CR7Horaa name on the back) next to `look.json`.
- **Visible hands on the menu**: `"menu": "3d"` in `outfit.json` draws the streamer's 3D body in the menu instead of the photo cut-out (use it when the photo hides the hands). HORAA ESPORTS uses it because its reference photo has the hands in the pockets. Remove the flag to go back to the photo.

## v16 change
- **Outfits**: every streamer folder now has `characters/<id>/outfits/<outfit-id>/` (see `_put_outfits_here.txt`): `outfit.json` (name, price), `front.png` (menu cut-out), `look.json` (3D colours). First one: `characters/cr7/outfits/horaa-esports` (2,000 coins).
  - Shop has two tabs, STREAMERS and OUTFITS. The OUTFITS tab lists only outfits of unlocked streamers.
  - New OUTFITS screen on the menu (left side, under RANKS) to wear what you own. An outfit can only be worn by its own streamer, otherwise the game says "Can be used only by <name>". Each streamer remembers the outfit he wears (`save.wear`), bought outfits are in `save.outfits`.

## v15 change
- **Personal leaderboard** (trophy button on the menu, top right): per streamer, HIGHEST SCORE or MOST COINS (best in one run + total), for TODAY / THIS WEEK / ALL TIME. Saved on the player's device only (`save.lb` all-time stats, `save.runs` last 400 runs). Streamers marked "coming soon" are not listed.

## v14 change
- **Jhapalish is locked again, price 10,000 coins** (`characters/jhapalish/character.json`). The temporary `unlocked` flag still works for any streamer if you want it again.

## v13 change
- **Jhapalish is unlocked for everyone (temporary)**: `"unlocked": true` in `characters/jhapalish/character.json`. It is not saved to the player's data, so to lock him again delete that line (price is 1000) and run `python3 build.py`.

## v12 change
- **Jhapalish full-body**: `characters/jhapalish/images/front.png` (cut out from your reference sheet) is his main-menu figure, and `model/look.json` now matches the outfit (dark cap, black overshirt, black jeans, white sneakers) for the in-game 3D runner.

## v11 change
- **Menu shows every streamer head to foot**: a streamer with `images/front.png` (full-body cut-out, like CR7) shows that photo; any other streamer is drawn as his own 3D body (outfit from `model/look.json`, face photo on the head) standing full-length. Add `characters/<id>/images/front.png` (transparent PNG, about 185x520) to get the photo look.

## v10 change
- **Jhapalish now has his own sounds**: 5 voice replies (`characters/jhapalish/voice`: allahu, bhukka, lyang, marnai, veten) and 3 fun songs (`characters/jhapalish/fun`: vachindamma, sadey-3, veten-song). Fun songs play only when you run as him; the rest of the streamers are unchanged.

## v9 change
- **Side touches never end the run**: scraping the side of a bus/train, or of any streamer obstacle (gaming gear, LIVE, subscribe, like, award signs) by changing lane into it, always bumps you back, brings Rawat dai closer and plays a voice line, however many times it happens. Head-on crashes still end the run.

## v8 additions
- **Daily login streak**: opening the game on a new day shows the DAILY REWARD panel (also reachable from the DAILY GIFT / STREAK chip on the menu). Rewards grow over 7 days (`DAILY`: 50, 75, 100, 150, 200, 300 coins, then 500 coins + 1 YouTube key) and the cycle repeats. Missing a day resets it to day 1. Stored in `save.streak` and `save.dLast` (device-local date).

## v7 additions
- **Text-free first-run onboarding**: until `save.tut` is set, the opening 300 m is scripted (`TUT_STEPS`): a train in your lane (swipe), a wall of low barriers (jump), a wall of overhead signs (roll). Time slows as each approaches, an animated finger shows the gesture, and crashes are forgiven. After the third is cleared the lesson is never shown again.
- **Haptics**: `buzz(pattern)` uses `navigator.vibrate` (Android/Chrome; ignored on iOS). Coins, jump, roll, lane change, shield hit, stumble, game over, power-ups, keys, combo bonus and tier-ups each have a pattern. It follows the sound switch (muted = no vibration).
- **Sound**: effects are now layered tones + filtered noise (coin pitch rises with the combo). New procedural background music (`musicTick`): pad + bass, then hats, kick + arp, snare, and finally a lead, one layer per difficulty tier, with a rising tempo and a riser on each tier-up. It ducks under voice clips and goes silent during the fun-song.


## v6 additions
- **YouTube keys** (`save.keys`, start with 3): found rarely on the road, shown in HUD / menu / shop / revive screen. Revive screen = WATCH AD, USE 1 KEY (press K), NO THANKS. Keys are the future currency for character purchases and upgrades.
- **Credits** is now a rolling-credits screen (edit the list at the top of drawCredits). No on-screen control hints anywhere, and no engine credit.
- **Creator banner**: the first hoarding of every run (distance 110) is always the creator's (photo `game/assets/creator_face.jpg`, edit `CREATOR` + `creatorTex` in game/index.html). Keys now spawn every 1.5-3.5 km.
- **Featured-streamer banners**: a solid hoarding gantry across the street every 640 units (you die if you leap up into it, or run the footpath into its posts), plus rare wall posters and roadside hoardings. The rotation includes a creator banner (ANKIT KHANAL - ankitkhanal7.com.np; edit `CREATOR` in game/index.html). Edit `youtube` and `subscribers` in `characters/<id>/character.json`.
- **Streamer-themed obstacles**: gaming chair, RGB PC, LIVE monitor, gold play-button award (jump); LIVE, SUBSCRIBE, ON AIR, RGB light bar (slide).
- **Scenery**: sun rays, drifting clouds, birds, floating dust, street trees, Newari pagoda temples.
- **Privacy Policy and Terms**: edit `legal/privacy.txt` and `legal/terms.txt`, run `python3 build.py`. They show in-game (menu chips + credits page) and as `privacy.html` / `terms.html`. Template text, not legal advice - have it reviewed.
