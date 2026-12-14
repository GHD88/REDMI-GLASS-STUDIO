# Install RE7 on Redmi Watch 5 Active (Android)

The EasyFace compiler produces a v1 watchface binary: `RE7.bin`.
Do **not** select this file in Mi Fitness mod's "Local watchfaces uploader".
That uploader expects a full MWZ v2 archive exported by a compatible editor.

## Supported community installation route

A Redmi Watch 5 Active-specific guide documents installing custom `.bin` faces with **Notify for Xiaomi**:

1. Keep the watch paired to Mi Fitness. Do not unpair or factory-reset it.
2. In Mi Fitness, open Profile → About this app, tap the app logo ten times and confirm log export. The ZIP is saved under Download/wearablelog.
3. Install Notify for Xiaomi from Google Play.
4. In Notify, import from the official app and select the wearablelog folder. Follow its pairing/import flow.
5. Let Notify connect to the watch. Only one app can hold the watch connection; follow Notify's prompts to disable Mi Fitness permissions while Notify is connected. Do not uninstall Mi Fitness.
6. In Notify, open Device → Watch faces → side menu → Custom watch face (.bin).
7. Select `RE7.bin`, accept the compatibility warning, and start installation.
8. When transfer completes, select the new face on the watch.

The first setup is more involved than a simple file upload. After Notify is configured, installing a BIN is steps 6–8.

## Important

- The compiler accepts the FPRJ and generates a v1 binary for DeviceType 3651.
- The binary has not yet been physically tested on this watch.
- If the watch reboots when selecting the face, it should return to its previous face; remove the problematic custom face.
- Keep the stock firmware unchanged. This process does not flash firmware.
