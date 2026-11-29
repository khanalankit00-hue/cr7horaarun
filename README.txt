CR7 HORAA RUNS - project
========================
sounds/ghost/      what the ghost (Rawat dai) says when he gets close         (random)
sounds/character/  hero's replies 1-2 s after the ghost has spoken            (random)
sounds/fun/        fun-segment songs, played 1-2 times per match              (random)
sounds/caught/     game-over clips after you get caught                       (random)
sounds/power/      hero's shout when he grabs a power-up                      (random)

HOW TO ADD SOUNDS
 1. Copy your mp3 / wav / ogg / m4a files into the right folder above (as many as you like, any file names).
 2. IMPORTANT - you must rebuild or the new sounds will NOT play:
       Windows: double-click  build.bat      (needs Python 3 installed: python.org, tick 'Add to PATH')
       Mac/Linux: python3 build.py
 3. Double-click  CR7_Horaa_RUNS.html  to play and test.

TO MAKE / UPDATE THE ANDROID APK
 1. Open android/app/build.gradle and raise  versionCode  by 1 (keep the same cr7horaa.keystore!).
 2. Upload the contents of the android/ folder to your private GitHub repo (keep .github).
 3. Wait for Actions > Build APK, download app-debug.apk, install it over the old app.

Files:  game/ = the game source (index.html + images + audio-data.js)   android/ = the APK project
Credits: CR7 HORAA - concept | RAWAT Pharmacy - ghost | ANKIT KHANAL - developer | ankitkhanal7.com.np
