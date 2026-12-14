# EasyFace compiler bridge: verified research

Last checked: 2026-12-14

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

## Confirmed Redmi Watch 5 Active project sample

A real public EasyFace sample project was found in the developer's companion repository:

- [DOTs.fprj](https://github.com/m0tral/MiWatchLuaWatchfaces/blob/master/_NonLuaModels/RedmiWatch5_Active/DOTs/DOTs.fprj)
- [Dash project](https://github.com/m0tral/MiWatchLuaWatchfaces/blob/master/_NonLuaModels/RedmiWatch5_Active/Dash/wf_dash.fprj)
- [Sample project assets](https://github.com/m0tral/MiWatchLuaWatchfaces/tree/master/_NonLuaModels/RedmiWatch5_Active/DOTs/images)

The inspected DOTs project is XML with an XML declaration specifying UTF-16 and a root element like `FaceProject DeviceType="3651"`. Its screen declares `Title="DOTS"` and `Bitmap="preview.png"`. The sample contains:

- `Widget Shape="30"` for image elements, with `Bitmap` references;
- `Widget Shape="31"` for indexed image/state widgets, with `Index_Src`, `DefaultIndex` and keyed `BitmapList` entries;
- `Widget Shape="32"` for digit/image-strip widgets, with `Digits`, `Alignment`, `Spacing`, `Blanking`, `Value_Src` and `BitmapList`;
- geometry fields `X`, `Y`, `Width`, `Height`, plus `Alpha` and `Visible_Src`.

This confirms the 320 × 385 logical screen used by our editor and provides a real device identifier and native dynamic-data examples. It does **not** by itself prove every Shape code or data-source ID is valid for every watchface. The sample's digit assets are image strips, not ordinary system fonts. The project references an `images/` directory and a preview image under its output folder.

The companion repository README explicitly places these under **NON LUA** models. Do not confuse these FPRJ examples with the separate LUA/LVGL watchface samples for other Xiaomi devices.

## Data-source identifiers observed in the Active sample

The public `DOTs.fprj` project also exposes these values in actual `Value_Src` attributes. They are **sample-observed identifiers**, not a complete or universally validated API contract:

| Sample widget | Observed source ID |
|---|---:|
| Hour | `811` |
| Minute | `1011` |
| Second | `1811` |
| Day of month | `1812` |
| Month | `1012` |
| Weekday image index | `2012` |
| Steps | `821` |
| Heart rate | `822` |
| Battery | `841` |
| Temperature | `2031` |

The sample demonstrates these IDs in Shape 31/32 widgets. It does not prove that every source is available in every firmware version, that every formatting mode works, or that a given widget's digit strip can be substituted with arbitrary images. The editor now emits experimental native dynamic widgets using these sample-observed IDs. Their exact compatibility with Gen2 Compiler v4.51 and current watch firmware remains unvalidated.

## What is not verified

The public README and sample projects reveal much more of the FPRJ structure, but do **not** define a complete machine-readable project interchange contract for our editor. In particular, we have not verified:

- the full required Gen2 compiler input directory layout and whether all optional folders/files are required;
- required project/configuration filenames and schema;
- image encoding, color depth, transparency and compression requirements;
- exact Redmi Watch 5 Active canvas dimensions and safe-area limits;
- supported font files, glyph coverage and text alignment rules;
- whether sample-observed data-source IDs behave identically across firmware versions and in every Shape 31/32 usage;
- the compiler's output filename/container structure or a reliable install path to the physical watch.

The wiki's [AnimationRU](https://github.com/m0tral/EasyFace/wiki/AnimationRU) and [Animations](https://github.com/m0tral/EasyFace/wiki/Animations) pages describe animation through an ImageList widget named with the convention `anim_[repeat@frame_ms]`. A repeat count of `0` means repeat indefinitely; the second value is frame duration in milliseconds. The pages also describe an `_RGBA` name suffix for transparent assets. Their published compatibility list names Redmi Watch 2/3/4/5, but does not explicitly name Redmi Watch 5 Active. Thus the naming and frame mechanism are documented, while compatibility with Active remains to be tested.

A third-party open-source FPRJ converter (Mi-Create) independently recognizes Shape 31 widgets whose names start with `anim_` as animation elements and reads the repeat count, frame interval and keyed `BitmapList` frames. This is corroborating implementation evidence, not proof that the generated package will compile successfully for Active. See https://github.com/ooflet/Mi-Create/blob/main/src/utils/exporter.py.

The wiki index lists feature manuals, but the index alone is not a binary-format specification. We must inspect the relevant manual pages and preferably a real, known-good Gen2 project before implementing a direct compiler adapter.

## Experimental FPRJ ZIP export with dynamic widgets

The editor emits native Shape 32 digit widgets for:

| Editor object | FPRJ widgets | Value source |
|---|---|---:|
| Digital time | Hour and minute, with rasterized colon | 811 / 1011 |
| Seconds | Two digit widget | 1811 |
| Date | Static weekday label plus dynamic day and month | 1812 / 1012 |
| Battery | Three digit widget | 841 |
| Steps | Five digit widget | 821 |
| Pulse | Three digit widget | 822 |
| ECG color states | Shape 31 indexed image list, thresholds 0 / 100 / 130 | 822 |
| ECG scan highlight | Shape 31 animation image list, 20 transparent frames at 100 ms, infinite repeat | animation widget name `anim_RGBA_0_[0@100]` |

For each digit widget the exporter generates transparent PNG glyph assets for digits 0–9 and references them through `BitmapList`. The background and all non-dynamic objects are flattened into `images/img_0000.png`. The project uses `FaceProject DeviceType="3651"` and the basic Shape 30/32 structure seen in the public Active sample.

**Status: experimental and uncompiled.** Source IDs, Shape 32 attributes, Shape 31 indexed-image behavior and project layout are observed in real Active samples, but this exact generated package has not been opened in EasyFace Gen2 Compiler v4.51 or tested on the physical watch. The ECG color selector uses the observed heart-rate source `822` and indexed-image thresholds at 0, 100 and 130 BPM; it is an informed extension of the sample's Shape 31 threshold pattern, not a verified heart-rate alert implementation. The moving highlight uses the documented EasyFace `anim_` ImageList convention and 20 transparent PNG frames. Animation support on this exact Active build still needs device testing. Font rasterization, widget spacing/alignment, month/day formatting and firmware behavior may need adjustment. Activity rings and arbitrary text remain rasterized. The editor's live browser preview does not guarantee a matching hardware render.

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
| Battery / steps / pulse | Browser preview placeholders; experimental native Shape 32 widgets in FPRJ | Validate live values on device |
| ECG line | Browser animation; experimental Shape 31 color selector and 20-frame ImageList animation in FPRJ | Compile and test animation, alpha and heart-rate thresholds on device |

## Safe next step

Compile the current RE7 FPRJ ZIP in EasyFace Gen2 Compiler v4.51. First verify that the archive opens and that the native time, pulse and date widgets render. Then verify that the indexed ECG image list changes color when the watch heart-rate value crosses the configured thresholds. Finally verify that the 20-frame ImageList animation loops on the physical Redmi Watch 5 Active. If EasyFace rejects the animation, inspect the compiler message and adjust the widget name, `_RGBA` convention, frame keys and image format against a known-good animated Active face. Do not install an uncompiled or rejected package, patch firmware, or bypass signing.
