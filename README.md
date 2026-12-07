
## v6 additions
- **YouTube keys** (`save.keys`, start with 3): found rarely on the road, shown in HUD / menu / shop / revive screen. Revive screen = WATCH AD, USE 1 KEY (press K), NO THANKS. Keys are the future currency for character purchases and upgrades.
- **Credits** is now a rolling-credits screen (edit the list at the top of drawCredits). No on-screen control hints anywhere.
- **Creator banner**: the first hoarding of every run (distance 110) is always the creator's (photo `game/assets/creator_face.jpg`, edit `CREATOR` + `creatorTex` in game/index.html). Keys now spawn every 1.5-3.5 km.
- **Featured-streamer banners**: a solid hoarding gantry across the street every 640 units (you die if you leap up into it, or run the footpath into its posts), plus rare wall posters and roadside hoardings. The rotation includes a creator banner (ANKIT KHANAL - ankitkhanal7.com.np; edit `CREATOR` in game/index.html). Edit `youtube` and `subscribers` in `characters/<id>/character.json`.
- **Streamer-themed obstacles**: gaming chair, RGB PC, LIVE monitor, gold play-button award (jump); LIVE, SUBSCRIBE, ON AIR, RGB light bar (slide).
- **Scenery**: sun rays, drifting clouds, birds, floating dust, street trees, Newari pagoda temples.
- **Privacy Policy and Terms**: edit `legal/privacy.txt` and `legal/terms.txt`, run `python3 build.py`. They show in-game (menu chips + credits page) and as `privacy.html` / `terms.html`. Template text, not legal advice - have it reviewed.
