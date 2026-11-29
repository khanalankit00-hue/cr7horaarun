CR7 Horaa RUNS - Android app (WebView wrapper around the game)

BUILD THE APK (no Android Studio needed):
 1. Create a new GitHub repository and upload everything in this folder (keep the .github folder).
 2. Open the repo > Actions tab > "Build APK" runs automatically (or press "Run workflow").
 3. When it turns green, open the run and download the artifact "CR7-Horaa-RUNS-apk" (zip) -> inside is app-debug.apk.
 4. Copy app-debug.apk to your phone, tap it, and allow "Install unknown apps" for your file manager/browser.

OR with Android Studio: File > Open this folder > Build > Build APK(s).

To change the game later: replace app/src/main/assets/index.html (and assets/) and build again.


UPDATING THE APP LATER
 - Change the game files in app/src/main/assets/ (index.html, assets/).
 - In app/build.gradle raise versionCode by 1 (and versionName if you like).
 - Commit/upload to GitHub, download the new app-debug.apk, and just install it over the old one.
   Your best score and coins are kept, because the app is always signed with the same key (app/cr7horaa.keystore).
 - Keep the GitHub repo PRIVATE and never delete cr7horaa.keystore - losing it means you must uninstall before updating.
