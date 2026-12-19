# Sar Pe Kya?

An original, offline Indian family forehead-guessing party game built with **Kotlin** and **Jetpack Compose** (`minSdk 24` / Android 7.0, `compileSdk 35`, `targetSdk 35`, landscape-locked).

Hold the phone on your forehead facing the family — they act, describe, make animal sounds, or hum the song while you guess!

---

## Highlights

- **Made for toddlers (2–3 yrs), kids & adults**: Every card pairs a large bold picture with a 3-metre-readable **Baloo 2** word and optional clue hint. All 3 toddler decks (*Animal Sounds*, *Do the Action*, *Things I Know*) default to **10 cards · Untimed** and feature **96 unique per-card illustrations**.
- **All 13 Decks (434 built-in cards + custom family cards)**:
  - *Little ones*: Animal Sounds (28), Do the Action (32), Things I Know (36)
  - *Kids*: Cartoons & Heroes (46), School Life (42), Khel Khel Mein (42), Hum the Song (36)
  - *Family*: Yummy Khana (44), Festivals & India (42), Ghar Ghar Ki Kahani (44), Who Am I? (42), **Our Family** (custom on-device CRUD with 6 sticker choices), **Mix Everything** (all decks shuffled)
- **Calibrated Z-axis Tilt Controls** (`TiltDetector.kt`):
  - Low-pass filter (`τ = 120 ms`) with high-G jerk rejection (`|a| - g > 5.5 m/s²`)
  - Default **Medium** preset: **55°** tilt held for **250 ms** (screen to floor = *Correct*, screen to ceiling = *Pass*)
  - Lockout after every card until returned upright (`±22°`) for **300 ms** — one nod never skips two cards
  - Ready-screen auto-start countdown after holding upright for **1 second** (with *"Start now"* fallback)
  - **Settings**: Tilt needed (*Big 65° / Medium 55° / Small 45°*) with a live tilt test bar; Controls (*Tilt / Tap / Both*). Tap buttons sit strictly in the **bottom corners** — never on side grip edges.
- **Original Illustrated Identity & Audio**:
  - Original mascot **Golu** (baby Indian elephant) with 4 poses, app icon, splash emblem, and 13 custom deck covers
  - Deep indigo (`#1B1445`) backdrop with festive marigold (`#FFAE1A`), rani magenta (`#E82E7B`), peacock blue (`#00A7C4`), leaf green (`#24B45E`), and sunset orange (`#F26A1B`) palette
  - Bundled static fonts: **Baloo 2** (`SemiBold`, `Bold`, `ExtraBold`) and **Nunito** (`Medium`, `SemiBold`, `Bold`)
  - Synthesized looping menu & faster play music + 6 SFX (`MediaPlayer` + `SoundPool`) with independent Music, Sound Effects, and Vibration toggles
- **100% Offline & Private**: Zero ads, zero accounts, zero analytics, zero internet permission. Manifest requests **only** `android.permission.VIBRATE` (plus optional accelerometer feature). Automatically pauses round timer, tilt sensor, and music when backgrounded; keeps screen awake during play.

---

## Project Structure

```text
SarPeKya/
├── build.gradle.kts                          # Root Gradle plugins (AGP 8.6.1, Kotlin 2.0.21)
├── settings.gradle.kts                       # Project & Maven repos
├── gradle.properties                         # JVM & AndroidX config
├── gradlew / gradlew.bat / gradle/wrapper/   # Gradle 8.8 wrapper
├── app/
│   ├── build.gradle.kts                      # App module, Compose BOM, DataStore, optional keystore signing
│   ├── proguard-rules.pro                    # Keep rules for kotlinx.serialization
│   └── src/
│       ├── main/
│       │   ├── AndroidManifest.xml           # Only VIBRATE permission, sensorLandscape locked
│       │   ├── java/com/familyfun/sarpekya/
│       │   │   ├── MainActivity.kt           # SplashScreen, immersive fullscreen, keep-screen-on, pause/resume
│       │   │   ├── model/Models.kt           # Domain enums, cards, decks, settings, screen states
│       │   │   ├── data/
│       │   │   │   ├── BuiltInDecks.kt       # All 11 core decks (434 cards), Mix, Our Family, FamilyStickers
│       │   │   │   └── AppPreferencesRepository.kt  # DataStore for settings, best scores, custom cards
│       │   │   ├── sensor/
│       │   │   │   ├── TiltDetector.kt       # Pure-Kotlin low-pass Z-axis tilt engine
│       │   │   │   └── TiltSensorManager.kt  # Lifecycle-aware accelerometer listener
│       │   │   ├── audio/
│       │   │   │   ├── SoundManager.kt       # Looping BGM + SoundPool SFX
│       │   │   │   └── HapticsManager.kt     # API 24–35 vibration wrapper
│       │   │   ├── viewmodel/GameViewModel.kt# Navigation, upright countdown, round loop, CRUD, settings
│       │   │   └── ui/
│       │   │       ├── theme/ (Color.kt, Type.kt, Theme.kt)
│       │   │       ├── components/FestiveComponents.kt  # FestiveButton, SparkleBackground, Confetti, LiveTiltBar
│       │   │       └── screens/
│       │   │           ├── SplashScreen.kt
│       │   │           ├── HomeScreen.kt
│       │   │           ├── DeckDetailScreen.kt
│       │   │           ├── ReadyScreen.kt
│       │   │           ├── PlayScreen.kt
│       │   │           ├── ResultsScreen.kt
│       │   │           ├── OurFamilyEditorScreen.kt
│       │   │           └── SettingsScreen.kt
│       │   └── res/
│       │       ├── drawable-nodpi/           # 169 WebP illustrations (3.54 MB total)
│       │       ├── font/                     # 6 bundled TTF fonts (Baloo 2 & Nunito)
│       │       ├── mipmap-anydpi-v26/        # Adaptive icon XMLs
│       │       ├── mipmap-{mdpi..xxxhdpi}/   # 10 legacy launcher icon PNGs
│       │       ├── raw/                      # 2 looping BGM WAVs + 6 SFX WAVs
│       │       └── values/                   # colors.xml, strings.xml, themes.xml
│       └── test/java/com/familyfun/sarpekya/
│           ├── TiltDetectorTest.kt           # 7 unit tests for filtering, timing, jerk & lockout
│           └── BuiltInDecksTest.kt           # 4 unit tests for exact deck & card counts
└── scripts/
    ├── deck_manifest.json                    # Extracted verbatim from source decks
    ├── generate_built_in_decks.py            # Regenerates BuiltInDecks.kt from manifest
    ├── generate_audio.py                     # Synthesizes all 8 WAV audio files
    ├── process_art.py                        # Crops/resizes/alpha-masks artwork + icons
    ├── render_svgs.py                        # Renders SVGs via Playwright Chromium -> 512x512 WebP
    ├── audit_art.py                          # Verifies all 169 drawables & builds QA contact sheets
    └── svg_art/                              # Shared style system + 74 source picture-book SVGs
        ├── style.py
        ├── batch_animals_actions.py          # 21 SVGs (7 Animal Sounds + 14 Do the Action)
        ├── batch_home.py                     # 25 SVGs (Things I Know)
        ├── batch_themes_stickers.py          # 28 SVGs (School, Songs, Games, Ghar, Jobs, Stickers)
        ├── ai_generated_list.json            # Manifest of the 95 AI-generated drawables
        └── out/                              # 74 generated .svg source files
```

---

## Artwork Provenance (169 / 169 Assets)

All 169 drawables under `app/src/main/res/drawable-nodpi/` share the approved Indian children's picture-book flat-vector palette and thick `#1E183E` outlines (strictly text-free):

- **95 assets** generated with AI image generation (all 13/13 deck covers, all 4/4 Golu mascot poses, `ic_launcher_foreground_art` + 10 mipmap PNGs, `splash_emblem` derived cleanly from Golu reference, *Animal Sounds* `01`–`21`, *Do the Action* `01`–`18`, *Things I Know* `01`–`11`, *Cartoons & Heroes* 6/6, *School Life* 5/6, *Yummy Khana* 6/6, *Festivals & India* 6/6, *Ghar Ghar Ki Kahani* 3/6).
  - Note: *ic_launcher_foreground_art* and *splash_emblem* were built cleanly from the approved Golu mascot reference (`mascot_ready`) because the image generator hit a ~4h40m quota limit after 95 images.
- **74 assets** hand-crafted as cohesive picture-book flat-vector SVGs (in `scripts/svg_art/`) and rendered cleanly via Playwright Chromium at `512×512` WebP (*Animal Sounds* `22`–`28`, *Do the Action* `19`–`32`, *Things I Know* `12`–`36`, *School* `art`, *Songs* 6/6, *Games* 6/6, *Ghar* `family`/`drama`/`outing`, *Jobs* 6/6, and *Our Family* 6/6 stickers). You can customize or swap any SVG in `scripts/svg_art/` and re-run `python3 scripts/render_svgs.py <name>`.

---

## Building a Signed Release APK

### Option 1: Android Studio (GUI)
1. Open Android Studio → **Open** → select `/home/antigravity/SarPeKya`.
2. Wait for Gradle sync to finish (JDK 17 or 21, Android SDK 35).
3. Go to **Build → Generate Signed Bundle / APK...** → select **APK** → **Next**.
4. Click **Create new...** to create a release keystore (`.jks`), save it safely outside the repo, and fill in alias + passwords.
5. Select **release** build variant → **Create**.
6. Your signed APK is written to `app/release/app-release.apk`.

### Option 2: Command Line (Gradle)
1. Create a release keystore (do this **once** and back it up safely — never commit it):
   ```bash
   keytool -genkeypair -v \
     -keystore ~/sarpekya-release.jks \
     -alias sarpekya \
     -keyalg RSA -keysize 2048 -validity 10000
   ```
2. Create `keystore.properties` in the project root (already listed in `.gitignore`):
   ```properties
   storeFile=/absolute/path/to/sarpekya-release.jks
   storePassword=YOUR_STORE_PASSWORD
   keyAlias=sarpekya
   keyPassword=YOUR_KEY_PASSWORD
   ```
3. Build the signed release APK (R8 minification & resource shrinking enabled):
   ```bash
   ./gradlew assembleRelease
   ```
4. Verify the signature:
   ```bash
   $ANDROID_HOME/build-tools/35.0.0/apksigner verify --verbose \
     app/build/outputs/apk/release/app-release.apk
   ```
5. Install on a connected phone over USB (with USB debugging enabled):
   ```bash
   adb install -r app/build/outputs/apk/release/app-release.apk
   ```

---

## Running Tests & Debug Build

```bash
./gradlew testDebugUnitTest   # Runs TiltDetectorTest (7) & BuiltInDecksTest (4)
./gradlew assembleDebug       # Outputs app/build/outputs/apk/debug/app-debug.apk
```
