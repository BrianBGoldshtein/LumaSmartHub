# Luma Smart Hub

Luma is a custom, privacy-conscious wall dashboard for a Raspberry Pi 4. It is
designed around a square-ish 4:3 touchscreen and a glanceable, large-type
interface—not a general-purpose desktop. The app combines themed time, weather,
Google Calendar and tasks with optional local voice, phone presence, timers,
sleep-aware display behavior and room automations.

> **Project status: beta — not v1.** The owner approved `main` as the beta
> software-update channel. Each beta is signed offline and published as a
> versioned GitHub Release for the on-device updater; its release headline
> explicitly says **Beta**. The Pi, display, touch, audio, campus network,
> phone and appliance paths still require physical acceptance. A beta release
> does not imply that hardware tests passed or that v1 is ready.

Latest: [Luma 0.4.6 Beta](https://github.com/BrianBGoldshtein/LumaSmartHub/releases/tag/v0.4.6).
Arrive scenes now retain a confirmed departure while the registered phone
completes Bluetooth authorization.
An enrolled remote now works over Tailscale even when the registered iPhone is
away or Bluetooth is turned off. Each user sees their own account. The shared
wall continues following Bluetooth presence and sharing preferences.
Use **Settings → System & updates → Software updates → Check for updates**;
review **0.4.6**, install and keep power connected through the verified reboot.
Confirm the installed version, then refresh the phone remote. Do not reflash its SD card.
Optional **BCM12 inline fan switching** controls only the fan while USB Wi-Fi,
mouse and drives stay powered. The shared wall/primary-phone settings include
wiring guidance, an acknowledgment and a new observed fan-only test. The existing
USB-hub connection remains the default; installing alone claims no GPIO pin.
See [the switch board, cables and wiring guide](SD%20Card/docs/GPIO_FAN_SETUP.md)
and [0.4.0 qualification / Pi Connect update](SD%20Card/docs/V040_WORKING_NOTES.md).
Both modes use 70°C on / 60°C off. GPIO mode continues thermal control in standby;
its low-cost switch defaults off before the service starts and is not a hardware
fail-on thermostat. Physical board/fan acceptance remains necessary.

The remote retains connected primary/secondary names on every authenticated
page, including users without shared calendars. A USB network adapter holds
the hub powered. A fan plugged directly into USB consequently runs continuously
with that adapter; use the optional separate switch for independent control. See the
[room Wi-Fi hardware and setup guide](SD%20Card/docs/ROOM_WIFI_SETUP.md) for
the two-radio design, budget adapter, campus approval and firmware steps.
The fan test can recover a latched fault from the primary remote. USB3 readback
gets a bounded settling delay; persistent faults disarm saved automatic qualification.
For the original whole-hub test, remove USB drives and adapters first. Acknowledge
the five-second test, and confirm only after seeing
the fan physically stop and restart. Automatic cooling stays disabled until then.
70°C on / 60°C off, standby mouse power and the crowded pairing-list fixes remain.
See [current release evidence and Pi Connect procedure](SD%20Card/docs/V040_WORKING_NOTES.md).
The owner's 0.3.9 attempt failed health verification and restored 0.3.8;
0.3.10 fixes a reproduced expensive Bluetooth signal/database path without
weakening the health gate. Its software and signed install/rollback checks
passed; physical Pi installation remains owner acceptance. See
[recovery evidence and Pi Connect procedure](SD%20Card/docs/V0310_WORKING_NOTES.md).
USB power stays on whenever no registered phone has a verified connection,
preserving mouse access in standby without changing the saved cooling preference.
Incoming phone signals bypass retry delays and queued outgoing radio jobs;
optional notification setup no longer delays a verified arrival. Primary
authorization remains required; iOS negotiation cannot be guaranteed instantaneous.
The wall cursor hides after twenty idle seconds, including a native Wayland
refresh to clear Chromium's stale pointer image. The real pointer starts at the
extreme bottom-right boundary; bridge restarts do not re-park an active mouse.
Secondary users do not need notification permission, and Luma never accesses
their phone notifications. Arrivals ring three quick strikes of the existing
bell; ordinary notifications ring once. Automatic cooling retains **70°C on / 60°C
off** while a verified phone is present, without periodic USB discovery cycling.
Use the primary phone's **Keep USB on** control before connecting USB storage or
needing an unpowered mouse while a phone is connected. It retains shared
primary-phone settings and guided setup, including
secondary-user enrollment, optional temperature-controlled USB fan power and
twenty-second idle wall cursor hiding.

**Settings** uses the same categories on the wall and primary iPhone remote.
Find Wi-Fi and the hotspot under **Network & remote**, pairing under **People &
privacy**, and the fan, backups and software updates under **System & updates**.
**Guided setup** remains available from the Settings home. Sensitive changes
require a fresh primary PIN and explicit review. Secondary remotes remain personal-only.
It retains the soft local notification bell and live built-in Pi
CPU temperature in wall Settings and authorized iPhone Hub previews,
cohesive layouts, wall update progress and a
graceful reboot after verified installation. Ordinary phone settings changes
refresh live without rebooting. If still on 0.3.1 or earlier, start this update
from wall Settings; newer releases support phone-started wall progress.
Luma supports **one primary and up to four secondary
users**, each with a named phone, separate Google information and timers.
Guided personal setup, coordinated Bluetooth presence, shared calendar/task
panels and themed arrival/departure announcements follow all three themes.
Primary settings, user administration and updates require the primary PIN;
everyone may set timers.

Each user's optional private **Safari/Home Screen remote** accesses only their
own account through its approved browser key and private Tailscale connection.
After initial enrollment, remote access works while the phone is away from Luma.
The wall continues using Bluetooth presence to select whose information to show.
The primary requires notification permission; from 0.3.7, secondary users need
only their registered live trusted bond and Luma never accesses their phone
notifications. No Mac, native companion app, public port or private offline cache
is needed. A primary-only remote policy is available without removing secondary
wall, Google, Bluetooth or timer features. The update preserves existing primary
settings, Google links, games and working phone bonds. A successful health-checked
upgrade now requests one graceful Pi reboot; it does not replace the OS image.
The already-running 0.3.1 wall gains the global progress monitor only after installing 0.3.2. See the
[multi-user guide](SD%20Card/docs/MULTI_USER_SETUP.md),
[iPhone setup](SD%20Card/docs/IPHONE_REMOTE.md),
[0.3.8 changes and owner checks](SD%20Card/docs/V038_RELEASE_NOTES.md) and
[release qualification evidence](SD%20Card/docs/V038_WORKING_NOTES.md).

## What it does

- Cycles through high-contrast, themed glance screens, with an upcoming agenda
  that can fit a busy schedule. The dashboard supports several coordinated
  visual themes and full-screen ambient scenes/games.
- Reads weather forecasts from Open-Meteo and Google events from the selected
  calendars. A separate Google Calendar can supply all-day tasks; a chosen
  event color marks completion and, with explicit Google edit consent, Luma can
  recolor a task when it is checked off. A user-selected calendar supplies
  timed events titled `Sleep` for night display behavior.
- Offers **Hey Luma** as a local, bounded voice command system. It does not
  need AI tokens or a cloud language model; wake phrase and command audio are
  processed on the Pi. Siri remains on the iPhone; optional Apple Shortcuts
  send approved hub commands to Luma.
- Uses independently authorized phone presence as a privacy gate for each
  person's shared details. When nobody present has configured shared information,
  public standby cycles time, weather and ambient games without showing absent
  users' saved calendars or tasks.
- Keeps settings and integration tokens in local SQLite storage across normal
  restarts. The Settings screen can check the latest stable GitHub Release,
  verify its image-pinned signature and show release notes before install.
  App-only releases use health checks and automatic rollback; they do not
  replace the operating system or database schema. Pi Connect remains the
  recovery route.
- Includes software paths for scenes and the Levoit purifier integration.
  Actual Levoit model/API behavior must be confirmed on hardware before
  promising appliance control.

See [`SD Card/README.md`](SD%20Card/README.md) for the software overview and
[`SD Card/docs/REQUIREMENTS_STATUS.md`](SD%20Card/docs/REQUIREMENTS_STATUS.md)
for implementation boundaries and unverified hardware gates.

## Hardware

The project is designed for this owner-selected set:

- **Raspberry Pi 4 Model B**, USB-C powered. The appliance image targets Pi 4
  ARM64 hardware, not a Pi 5 or a desktop PC.
- **Thinlerain 9.7-inch 2048×1536 4:3 touchscreen monitor**, with its own
  display power. Video needs the correct Pi **micro-HDMI** to monitor
  **mini-HDMI** cable/adapter path; touch uses a separate USB data connection
  from the Pi to the monitor's touch port.
- **Seeed ReSpeaker 2-Mics Pi HAT V1 / WM8960** on the Pi's 40-pin header. The
  image uses the V1 device-tree overlay; the TLV320-based V2 is not compatible
  with that configuration. Fit or remove the HAT only with the Pi powered off.
- **128 GB SanDisk High Endurance microSD** for the operating system and local
  application data. Keep backups separate; no SD card is immune to failure.
- Suitable Pi USB-C supply (the hardware brief specifies at least **5 V / 3.5
  A**), the display's independent power supply, video cable/adapter, and touch
  USB cable. An audio speaker/amp is needed if the selected HDMI/HAT output
  does not feed a suitable speaker. Check total USB/power load before wall
  mounting.
- Optional Levoit internet sharing: a second, Linux-supported USB Wi-Fi
  adapter with AP mode on its own physical radio. The Pi's built-in Wi-Fi
  stays connected to Stanford as the upstream; its one radio cannot safely
  provide this AP at the same time. Adapter compatibility must be verified
  before buying or relying on the feature.
- A ventilated enclosure with Pi clearance for the HAT, cable bends, cooling
  and a secure wall mount is required for permanent installation. It is not
  required for initial bench bring-up.
- Optional quiet **5 V USB fan** with a physical speed switch and a real
  enclosure inlet/exhaust. Automatic cooling requires compatible Pi 4 USB
  power switching and a confirmed physical stop/restart test. All onboard USB
  ports switch together; this is on/off control, not variable voltage or PWM.
  Always-on power remains the default. See the
  [cooling instructions](SD%20Card/docs/V036_RELEASE_NOTES.md).

No extra GPU, cloud-AI subscription, Home Assistant server or second Pi is part
of the current design. Optional later room-device hardware is documented in
[`SD Card/docs/HARDWARE_ADDITIONS.md`](SD%20Card/docs/HARDWARE_ADDITIONS.md);
that document is research/compatibility guidance, not a verified purchase list.

## Getting started

For an owner setting up the appliance:

1. Read the [current status](SD%20Card/CURRENT_STATUS.md) and the
   [focused r13 checks](SD%20Card/docs/R13_TEST_SEQUENCE.md). Do not flash
   until the new candidate's SHA-256 and build manifest are published. The
   source folder by itself is **not** a bootable
   SD image. If the card already contains your Google/Tailscale setup, first
   make and verify a private full-card backup or explicitly accept setting up
   those accounts again; flashing does not migrate saved state.
2. Use Raspberry Pi Imager → **Choose OS → Use Custom** and select the exact
   `.img.xz` provided with the current candidate handoff. Select and verify the intended card
   carefully: writing erases it. Skip Imager's OS customization; Luma has its
   own user and key-only administration setup. See
   [`SD Card/docs/FLASHING.md`](SD%20Card/docs/FLASHING.md).
3. With power off, connect the ReSpeaker HAT, display video, touch USB, audio
   output and power. Boot with a temporary keyboard/monitor if needed while
   the final display cabling is unavailable.
4. Complete Luma's guided setup: choose a theme, connect a permitted network,
   set location/timezone and fallback PIN, then optionally connect Google,
   choose agenda/task/sleep calendars, pair the iPhone, and calibrate Hey Luma.
   Google and device accounts are not baked into the image. On Stanford
   Visitor, the owner accepts the network terms; Stanford eduroam uses the
   owner's SUNet identity. Follow
   [`SD Card/docs/CAMPUS_NETWORK.md`](SD%20Card/docs/CAMPUS_NETWORK.md).
   The current image design includes NetworkManager's Wi-Fi
   supplicant backend and screen-based [Raspberry Pi Connect recovery
   access](SD%20Card/docs/PI_CONNECT.md), which remains off until the owner
   enrolls it. It also includes the optional, PIN-gated `Luma-Devices` hotspot
   for a compatible Levoit: upstream must already work and a separate AP
   adapter must be installed. Stanford's approval and real campus forwarding
   have not been verified. See
   [`SD Card/docs/CAMPUS_NETWORK.md`](SD%20Card/docs/CAMPUS_NETWORK.md).
5. Verify the assembled hardware with synthetic data first, then use the
   acceptance checklist in
   [`SD Card/docs/HARDWARE_VALIDATION.md`](SD%20Card/docs/HARDWARE_VALIDATION.md)
   before adding private accounts or mounting the hub unattended.

Physical qualification is owner-controlled. Do not flash a card or represent
an emulator/checklist result as a real-device test. Detailed first-run
instructions are in [`SD Card/docs/FIRST_BOOT.md`](SD%20Card/docs/FIRST_BOOT.md).

## Development and maintenance

The runtime is a local FastAPI/Python service, React/TypeScript kiosk UI and
SQLite-backed state. Image construction uses the project Linux builder; tests
run on GitHub Actions for the backend (including Linux-only integration tests),
frontend, production UI build and image-manifest tools. Required public assets
are regenerated from checksum-pinned sources in CI. **CI has no updater signing
private key and does not publish a trusted image or update bundle.**

Early [r12](SD%20Card/image/r12-current-916b5d7-20260930/README.md) and r13
commissioning found platform issues in Connect, USB and microphone setup;
their image reports remain historical, not the current software version.
The owner has since confirmed speech and Pi Connect after a full reboot.
The owner's automatic iPhone-return test now works after an explicitly confirmed
fresh Bluetooth pairing; long-term/reboot/range acceptance remains. The 0.2.10
final checks passed 1,533 backend, 170 frontend and 43 image/recovery/packaging
tests, production build and signed app switch/rollback from the 0.2.9 contract.
The published GitHub archive was fetched through the production updater and
signature/checksum-verified as identical to the qualified local bytes.
These are software/package proofs, not actual microphone/radio/thermal results.
See [`SD Card/CURRENT_STATUS.md`](SD%20Card/CURRENT_STATUS.md) for the latest
artifact and owner acceptance state. Historical image qualification flags must
not be upgraded merely because a software suite or emulator passes.

The device checks signed releases targeted to `main`, not raw branch files;
the private signing key stays on the Linux build machine and outside GitHub.
The owner has approved `main` for explicitly labeled beta releases. The
0.3.8 release follows the signed GitHub updater path and preserves existing
settings, accounts, profiles and working phone bonds. Hardware
acceptance and v1 publication remain separate decisions.
In-place update scope, release publishing, verification, rollback and recovery are documented in
[`SD Card/docs/UPDATE_DEPLOYMENT.md`](SD%20Card/docs/UPDATE_DEPLOYMENT.md).
Build-host setup is in
[`SD Card/docs/BUILDING_THE_IMAGE.md`](SD%20Card/docs/BUILDING_THE_IMAGE.md).

Ordinary application changes now use signed in-place updates from GitHub,
preserving settings and Pi Connect enrollment; OS/security or platform
changes may still require an image. Until the owner approves v1 after physical
acceptance, these releases remain beta/commissioning candidates, not production.
