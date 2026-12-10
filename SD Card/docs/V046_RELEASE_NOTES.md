# Luma 0.4.6 Beta

Fixed an Arrive scene being skipped when the registered iPhone was connected to Bluetooth while its notification service was still authorizing. Luma now retains the confirmed departure across that handshake and runs the saved Arrive actions after 30 seconds of authorized presence.

The regression test exercises the actual scene engine and VeSync adapter against a simulated Core 300S. It confirms an Away scene changes speed to 3 and an Arrive scene changes it back to 1 exactly once, after authorization and the arrival debounce.

On the Pi, install through **Settings → System & updates → Software updates** or **Software** in the primary phone remote. To verify with the physical purifier, wait for the Away scene to confirm speed 3, return with the registered phone, and confirm speed 1 after Luma has recognized the phone for 30 seconds.
