# Fitness Mobile for Android

<p align="center"><img src="docs/screenshots/fitness-icon.png" alt="Fitness app logo" width="144"></p>

**Your training, health data and connected fitness equipment in one standalone, offline-first Android app.**

[Install Fitness for Android](#get-started) · [Release history](https://github.com/Chreece/Fitness-Releases/releases) · [Report an issue](https://github.com/Chreece/Fitness-Releases/issues)

## What is Fitness?

Fitness is designed for people who want to understand their progress, plan sustainable training and use their existing sports devices without being tied to a single manufacturer's ecosystem. Whether you run, cycle indoors or outdoors, train for strength, or practise flexibility, the goal is to bring your workout planning, live sessions, health measurements and recovery together on your phone.

The Android app is standalone. A Fitness server, Home Assistant installation, cloud account or companion watch is not required for its core training features. The aim is to expand local interoperability and bring as much of the broader Fitness feature set as possible to Android, while keeping optional online services separate.

Fitness is actively developed and welcomes real-world testing. Device support is continually expanding.

## App screenshots

Actual Android app screens captured on a fresh emulator installation, without personal workout or health data.

<table>
  <tr>
    <td align="center"><img src="docs/screenshots/fitness-overview.png" alt="Fitness Overview with Today, Week and Summary navigation, recovery guide, start workout, and calendar" width="230"><br><b>Overview</b></td>
    <td align="center"><img src="docs/screenshots/fitness-live-workout-setup.png" alt="Fitness live workout launch screen with running selected, workout type and start controls" width="230"><br><b>Live workout setup</b></td>
    <td align="center"><img src="docs/screenshots/fitness-calendar.png" alt="Fitness workout calendar with month, week and agenda views, workout locations and scheduling" width="230"><br><b>Workout calendar</b></td>
  </tr>
</table>

<table>
  <tr>
    <td align="center"><img src="docs/screenshots/fitness-recovery.png" alt="Fitness recovery guide with daily fatigue, soreness and perceived recovery check-in, sleep target and history" width="230"><br><b>Recovery check-in</b></td>
    <td align="center"><img src="docs/screenshots/fitness-settings.png" alt="Fitness settings with searchable categories for personal details, training, connections and app settings" width="230"><br><b>Settings and setup</b></td>
  </tr>
</table>

## What you can do

| Area | Capabilities |
| --- | --- |
| **Plan your training** | Adaptive seven-day planning, longer-term training programs, running and cycling goals, strength and mobility sessions, custom workouts, favourites and an editable calendar. Plans take your preferences, available equipment, training locations, recent completed workouts and available recovery information into account. |
| **Train live** | Guided exercise demonstrations, step timers, warm-ups, rests and cool-downs; structured and free workouts; sport-relevant live metrics from compatible sensors; fullscreen workout guidance. |
| **Understand your progress** | Workout history, routes and maps where recorded, training trends, heart-rate and power zones, personal performance, activity, sleep, health and recovery summaries. Import available measurements from compatible devices, Health Connect and supported files/providers, with duplicate handling. |
| **Build consistent habits** | Weekly points based on adherence to your personal targets, partial credit for progress, badges and optional reminders. The aim is consistency, not accumulating points by exercising more than planned. |
| **Connect your equipment** | Bluetooth Low Energy (BLE), supported USB ANT+ adapters, compatible watches, heart-rate sensors, cycling sensors, indoor training equipment and other supported health devices such as scales. |
| **Make training fit your home** | Optional Home Assistant connectivity using its REST API, workout status and controls, supported smart lighting for real-time visual feedback, music and TV presentation through compatible receivers. |
| **Train together** | Optional Fitness Circle social features, sharing and challenges. Internet access is needed for hosted social features; personal training does not depend on them. |

Training and recovery guidance is intended to be evidence-informed and personalised, not medical advice. Missing or uncertain measurements should not be treated as verified data.

## Exercise demonstrations

The built-in Fitness trainer provides visual guidance alongside the workout steps. Below are examples of the actual offline illustration assets included in the Android app.

<table>
  <tr>
    <td align="center"><img src="docs/screenshots/lateral-step-squat.webp" alt="Fitness trainer demonstrates the standing and squat phases of a lateral step squat" width="360"><br><b>Lateral step squat</b></td>
    <td align="center"><img src="docs/screenshots/cat-cow.webp" alt="Fitness trainer demonstrates the two poses of cat-cow mobility" width="360"><br><b>Cat-cow mobility</b></td>
  </tr>
</table>

## Device interoperability

Fitness aims to communicate directly with devices wherever their protocols permit it, instead of requiring a manufacturer's cloud for every operation.

- **BLE and ANT+:** connect compatible heart-rate, speed/cadence and power sensors and indoor trainers for supported live readings. USB ANT+ requires a compatible Android device, adapter and connection (for example USB OTG).
- **Garmin:** compatible devices have direct sync workflows for supported workout and health files, device information, selected settings and workout transfers. Supported watches can receive opt-in phone notifications through a continuous connection.
- **Polar:** supported watches and sensors can provide live heart rate; compatible models have direct synchronization and phased workout/Favourite transfer workflows.
- **Wear OS:** an optional companion can receive planned workouts, record independently on the watch, connect to compatible Bluetooth workout sensors (including heart-rate straps, foot pods and power meters), and sync saved sessions back to the phone. Nearby transfer is supported; optional internet sync uses the Wear OS Data Layer when both devices are reachable.
- **Other sources:** supported Bluetooth health devices, Health Connect and file/provider imports supplement direct device data. Metrics and available history vary by source.

**Compatibility is model-, firmware- and transport-dependent.** Not every device exposes every measurement, supports writing workouts/settings, or permits two simultaneous connections. Some integrations are experimental and still need hardware confirmation. In particular, advanced trainer control, watch-calendar changes and write operations should only be used where supported and verified. Do not rely on an experimental write for an important existing workout or schedule. Fitness is independent of the manufacturers named above.

## Get started

1. Open the [latest release](https://github.com/Chreece/Fitness-Releases/releases/latest) and download the full phone APK named `Fitness-Mobile-<version>.apk` from Assets.
2. Open the APK on your Android device and approve the installation. Android may ask you to allow installation from the app that opened the APK; only allow this for a download you trust from this repository.
3. Open Fitness and follow the onboarding guide. Set up your profile, training preferences and equipment, then connect any devices or optional services that you want to use.
4. You can start planning and recording workouts without pairing a watch or linking an online service.

**Updating from an older build** If the old updater cannot read the certificate, keep Fitness installed and open the official phone APK. Continue only when Android offers to update the existing app. If Android reports a signing conflict or Play Protect blocks the install, stop and keep protection enabled. Report the phone model, Android version and exact warning. The app uses optional notification access for forwarding selected phone alerts to wearables.

Full APK releases provide first-install packages and may be older than the current in-app version. After installing, use **App updates** on your phone to check the Stable channel for the current signed update. Existing users should also use the **in-app updater** for subsequent signed updates and release notes. The updater supports incremental downloads; installation requires your approval. No GitHub token is required for public updates. Keep your existing installation when updating, rather than uninstalling and losing local app data.

### Optional Wear OS companion

- For the first watch installation, or if your watch does not yet have an in-app updater, download the signed `Fitness-Wear-<version>.apk` from the [latest release](https://github.com/Chreece/Fitness-Releases/releases/latest). Install it **on your watch** using [Wear OS wireless debugging](https://developer.android.com/training/wearables/get-started/debug-wifi), not on your phone. The phone and watch have separate APKs; updating the phone does not automatically replace the watch app.
- Open **Settings → App updates** on the watch to select Stable or Beta and check for updates. Enable update notifications if you want alerts. Alternatively, open **App updates → Update watch** on a nearby paired phone to request a check on the watch's selected channel.
- On supported watch builds, **Update watch** on Android starts the download, verification and installation on a nearby watch. Allow Fitness notifications and installation access on the watch first. If Wear OS asks for confirmation, tap the watch notification and approve. Finish any workout before updating. An older watch may still need **Download and install** on the watch for this first upgrade.
- The phone shows Wear OS options for connected watches and watches linked in Fitness. If you have just connected a watch, reopen Fitness and the update menu. Apple Watch, Garmin and Polar controls remain separate.

**First installation using only an Android phone:** a third-party sideloading tool such as Wear Installer 2 is an alternative to computer-based ADB. Follow the [developer's setup guide](https://freepoc.org/wear-installer-2-help-page/) on a trusted local Wi-Fi network. On Wear OS 4 or later, enable ADB and wireless debugging on the watch. Enter the watch's IP in Wear Installer 2 and confirm with **Done**. In the phone app, select **Pair with watch → Enable**, then initiate pairing from the watch and enter its temporary pairing code and port in Wear Installer 2. Wait until pairing succeeds. Next, use the separate connection port shown on the watch's main wireless debugging screen and select the downloaded watch APK via **Custom APK**. If the watch has no ADB-paired device yet, resolve the pairing step before attempting APK installation. Disable both debugging settings when finished.

For independent workouts, assign your compatible sensors under **Settings → Workout sensors** on the watch. You can set a sport-specific connection wait before recording starts. Pair the phone and watch inside Fitness to send workouts and import saved sessions. Optional internet workout sync must be enabled on both devices; nearby approval is still required. Sensor and transfer behaviour depends on the hardware and firmware, and real-device feedback is welcome.

#### Direct watch health and sleep

Keep both phone and watch up to date. On the watch, select your approved phone in **Sync with phone**, then open **Health** and enable sync. Grant the relevant activity and sensor permissions.

Supported health measurements, such as steps, distance and heart rate, and available sleep intervals collected after opt-in can sync to your approved nearby phone without Fitbit or Health Connect. This is separate from optional internet sync for saved workouts. Collection uses system-managed passive sensor batches and defers background transfer during workouts or low battery. Previous nights are not backfilled.

Sleep duration and available measurements depend on device capabilities and permissions. Optional sleep phases are experimental estimates, not clinically validated or verified for every watch; missing data is not invented.

The watch's seven-day plan comes from the approved nearby phone, with the most recently synchronized plan available offline. The watch also has a Health dashboard and optional **Fitness Health** Tile. On Pixel Watch, open the Tile picker by holding an existing Tile, tap the add control, and choose Fitness Health ([Google's guide](https://support.google.com/googlepixelwatch/answer/12662644)). Displayed measurements depend on device capabilities and permissions.


Compatible watch faces also offer individual Fitness health complications. Edit a supported text complication slot and look for the **Fitness · Steps**, **Fitness · Heart rate** and other Fitness entries. These are separate from the Fitness Health Tile, and available readings are based on cached watch measurements.

## Privacy and optional connectivity

Personal workout history and settings are kept locally for standalone use. Optional integrations such as Health Connect, Home Assistant, online providers, Fitness Circle, updates and network-based media can require their own permissions or an internet/local-network connection. Enable only the integrations you want; granting access to one service does not automatically enable another. Features such as phone-notification forwarding are optional.

This repository distributes signed Android packages and update metadata. The Fitness application source and signing keys remain private.

The phone package is `org.chreece.fitness.app`. Its signing certificate SHA-256 is `0d7cc520c3cb20b1adb7212ccddf9c9d9f2c9397314c89c3027f50fd56d116d3`.

## Feedback and testing

Feedback from different Android devices, sports watches, sensors and indoor trainers is particularly welcome. If you encounter a problem or have a feature suggestion, please open an [issue in this repository](https://github.com/Chreece/Fitness-Releases/issues).

When reporting a device issue, include the Fitness version, Android version, device model and firmware (if known), connection method (BLE, ANT+ or USB), what you tried, and what happened. Please remove personal health data, credentials, device identifiers, notification contents and unrelated logs from any public report.

Thank you for helping improve Fitness and its device compatibility!
