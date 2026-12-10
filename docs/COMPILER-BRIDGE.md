# EasyFace compiler bridge: verified research

Last checked: 2026-12-10

## Confirmed upstream facts

- EasyFace is a Windows watchface editor/compiler project.
- Its README explicitly lists **Redmi Watch 5 Active/Lite** in the devices that use the newer-generation (Gen2) compiler files.
- The documented installation flow is: install the EasyFace MSI, install the Visual C++ 2015 x86 runtime, replace the installed compiler files with the Gen2 release archive, then launch `easyface_en.exe` as administrator.
- EasyFace describes automatic deployment of a compiled watchface to MiWatchEmulator through ADB.
- The EasyFace wiki index documents feature areas including function blocks, image format control, tap actions, configurable widgets, circular/progress gauges, weather, animations, image lists and digital numbers.
- The MiWatchEmulator README and EasyFace README do not establish that a dedicated Redmi Watch 5 Active emulator profile is available. Emulator compatibility must not be assumed.

Sources:
- https://github.com/m0tral/EasyFace
- https://github.com/m0tral/EasyFace/releases/tag/v4.51
- https://github.com/m0tral/EasyFace/wiki/HomeEN
- https://github.com/m0tral/MiWatchEmulator

## What is not verified

The public README and wiki index do **not** define a complete machine-readable project interchange contract for our editor. In particular, we have not verified:

- the exact Gen2 compiler input directory layout;
- required project/configuration filenames and schema;
- image encoding, color depth, transparency and compression requirements;
- exact Redmi Watch 5 Active canvas dimensions and safe-area limits;
- supported font files, glyph coverage and text alignment rules;
- native data-binding identifiers for time, date, battery, steps and heart rate;
- the compiler's output filename/container structure or a reliable install path to the physical watch.

The wiki index lists feature manuals, but the index alone is not a binary-format specification. We must inspect the relevant manual pages and preferably a real, known-good Gen2 project before implementing a direct compiler adapter.

## Current REDMI GLASS STUDIO export

The **Пакет** button exports `redmi-glass-asset-bundle.json`. This is our own intermediate interchange format. It includes:

- target device and current logical canvas dimensions;
- background and editor settings;
- ordered objects and their visual properties;
- embedded image data already present in the project;
- compatibility warnings for browser-only live time, mock sensor values and glass effects.

This file is useful for preserving and transferring a design, and for writing a future converter. It is **not** an EasyFace project, a compiled watchface, or an installable file. The editor deliberately marks EasyFace import as unverified.

## Object mapping status

| REDMI GLASS STUDIO object | Current state | Work needed before device output |
|---|---|---|
| Digital time / seconds / date | Browser preview | Map to native watch data functions and verify formatting |
| Text | Visual object | Verify font, glyph, alignment and layout constraints |
| Image / background | Embedded image data | Verify accepted formats, dimensions and conversion |
| Activity ring / shape | Visual geometry | Map to supported gauge/shape primitives or raster assets |
| Glass panel | Browser visual effect | Replace with supported layers or pre-rendered assets |
| Battery / steps / pulse | Placeholder text | Map to native sensor/data functions; never treat mock values as live |

## Safe next step

Obtain a known-good Redmi Watch 5 Active Gen2 sample project and inspect the actual compiler input files. Then implement a converter that writes only confirmed fields and assets. Validate the output in a compatible emulator if a matching profile exists. Do not patch firmware, bypass signing, or send unverified binaries to the watch.
