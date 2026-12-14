# REDMI GLASS STUDIO

Browser-based visual watchface editor concept for **Redmi Watch 5 Active**.

## Editor features

- 320 × 385 logical canvas with drag positioning and pointer-based resizing.
- Precise X/Y, width/height, font size/weight, color, opacity and corner-radius controls.
- Live local system time, seconds and date objects. These are browser preview values, not yet device-bound watch data.
- Text, battery/steps/heart-rate mockups, ECG line, activity ring, shape, glass panel and image objects.
- Layer ordering, duplicate, delete, visibility and keyboard nudging (arrow keys; Shift + arrows moves 10 px).
- Thirteen starter compositions, including a Resident Evil 7-inspired biological monitor layout.
- Background image import and per-object image import.
- Project JSON import/export and 2× PNG preview export, including imported background/object images.
- Intermediate asset-bundle JSON export with device metadata, ordered objects, embedded image data and explicit compatibility warnings.
- Experimental FPRJ ZIP export with native Shape 32 digit widgets for time, seconds, day/month, battery, steps and heart rate, plus Shape 31 heart-rate-indexed ECG color states and a 20-frame animated scan highlight. The rest of the design is rasterized into PNG assets. It is not yet compiler-validated.
- Glass opacity and blur controls.

## Run

Open `index.html` in a modern browser, or enable GitHub Pages in the repository settings and select the `main` branch / root folder.

## Device compatibility and limitations

This repository contains a visual editor and an experimental FPRJ writer. The generated RE7 FPRJ has been compiled successfully by the EasyFace Gen2 compiler into a v1 watchface binary for DeviceType 3651. The binary has not yet been physically tested on a Redmi Watch 5 Active.

- Time/date/seconds render from the browser's local clock in the editor preview. The experimental FPRJ writer emits native hour/minute, seconds and day/month widgets; the weekday label is rasterized at export time. These native widgets still need compiler and device validation.
- Battery, steps and pulse in the browser preview are visual placeholders. The experimental FPRJ writer emits native data widgets for these values, but they still require compiler validation.
- The yellow/red thresholds are visual alert bands, not medical limits or a health diagnostic. They will need testing against actual watch data.
- The RE7-inspired ECG line animates in the browser preview. Experimental FPRJ export now writes a 20-frame `ImageList` sweep animation (`anim_[0@100]_RGBA`) plus three indexed ECG color images driven by the observed heart-rate source `822` at thresholds 0 / 100 / 130 BPM. This follows the EasyFace ImageList animation convention and the Active sample's Shape 31 indexed-image pattern, but has **not yet been compiled or tested on the watch**.
- PNG export is a visual preview. It approximates glass with translucent fills and outlines; it cannot reproduce browser backdrop blur/refraction exactly.
- The 320 × 385 canvas is the current editor design canvas. Exact device asset dimensions, format restrictions, fonts and compiler output still need validation against the actual Redmi Watch 5 Active profile.
- No firmware is modified and no connection to the watch is required.

## Upstream compiler and emulator references

- [EasyFace](https://github.com/m0tral/EasyFace) explicitly lists **Redmi Watch 5 Active/Lite** as supported by its newer-generation workflow. Its README says the Gen2 compiler files from the release archive must replace the base editor files.
- [EasyFace Gen2 Compiler v4.51](https://github.com/m0tral/EasyFace/releases/tag/v4.51) is the current release reference checked for this project.
- [MiWatchEmulator](https://github.com/m0tral/MiWatchEmulator) documents Windows 10/11 support, but its listed ready-made profiles are Redmi Watch 4, Redmi Watch 5 and Xiaomi Watch S3. It does **not** list Redmi Watch 5 Active as a ready-made profile, so emulator compatibility for Active is not assumed.
- The EasyFace developer's [MiWatchLuaWatchfaces repository](https://github.com/m0tral/MiWatchLuaWatchfaces) contains actual non-LUA `.fprj` sample projects for Redmi Watch 5 Active, including `DOTs.fprj` and `wf_dash.fprj`. Their XML structure confirms device type `3651` and a 320 × 385 screen. See [Compiler bridge research](docs/COMPILER-BRIDGE.md).

### Android installation

The current release publishes `RE7.bin`, a compiled v1 watchface. For Redmi Watch 5 Active, use the community-documented **Notify for Xiaomi** route, not the Mi Fitness mod's "Local watchfaces uploader". That uploader expects a full MWZ v2 package exported by a compatible editor; simply wrapping a v1 binary in a ZIP does not create that package.

See [Android installation instructions](watchface/INSTALL-ANDROID.md).

## Next engineering stages

1. Install the compiled RE7.bin on the watch through Notify for Xiaomi.
2. Verify whether the animated ECG and heart-rate color states work on-device.
3. Adjust frame timing, source IDs, thresholds and layout based on the watch result.

See [Compiler bridge research](docs/COMPILER-BRIDGE.md) for verified facts and current blockers.

The compiler build is verified; real-device rendering, live pulse behavior and animation timing are not yet verified.
