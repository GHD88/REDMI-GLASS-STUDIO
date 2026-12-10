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

The sample demonstrates these IDs in Shape 31/32 widgets. It does not prove that every source is available in every firmware version, that every formatting mode works, or that a given widget's digit strip can be substituted with arbitrary images. The editor must not emit native dynamic widgets until digit-strip geometry, image constraints, and compiler acceptance are validated.

## What is not verified

The public README and sample projects reveal much more of the FPRJ structure, but do **not** define a complete machine-readable project interchange contract for our editor. In particular, we have not verified:

- the full required Gen2 compiler input directory layout and whether all optional folders/files are required;
- required project/configuration filenames and schema;
- image encoding, color depth, transparency and compression requirements;
- exact Redmi Watch 5 Active canvas dimensions and safe-area limits;
- supported font files, glyph coverage and text alignment rules;
- native data-binding identifiers for time, date, battery, steps and heart rate;
- the compiler's output filename/container structure or a reliable install path to the physical watch.

The wiki index lists feature manuals, but the index alone is not a binary-format specification. We must inspect the relevant manual pages and preferably a real, known-good Gen2 project before implementing a direct compiler adapter.

## Experimental FPRJ ZIP export with dynamic widgets

The editor now emits native Shape 32 widgets for the following object types, using source IDs observed in the public Redmi Watch 5 Active DOTs sample:

| Editor object | FPRJ widgets | Value source |
|---|---|---:|
| Digital time | Hour and minute, with a rasterized colon | 811 / 1011 |
| Seconds | Two digit widget | 1811 |
| Date | Static weekday label plus dynamic day and month | 1812 / 1012 |
| Battery | Three digit widget | 841 |
| Steps | Five digit widget | 821 |
| Pulse | Three digit widget | 822 |

For each digit widget the exporter generates transparent PNG glyph assets for digits 0–9 and references them through `BitmapList`. The background and all non-dynamic objects are flattened into `images/img_0000.png`. The generated project uses `FaceProject DeviceType=\"3651\"` and the same basic Shape 30/32 structure seen in the public Active sample.

The exporter is still **experimental and uncompiled**. The source IDs, Shape 32 attributes and project layout are sample-observed, but this exact generated package has not been opened in EasyFace Gen2 Compiler v4.51 or tested on the physical watch. Font rasterization, widget spacing/alignment, month/day formatting and firmware behavior may need adjustment. Activity rings and arbitrary text remain rasterized. The editor's live browser preview does not guarantee a matching hardware render.

## Previous static FPRJ ZIP notes\n\nThe editor now has an **FPRJ ZIP** action. It creates a ZIP containing:\n\n- `redmi-glass.fprj` with `FaceProject DeviceType=\"3651\"`, a 320 × 385 screen and one full-screen `Widget Shape=\"30\"` image layer;\n- `images/img_0000.png`, a flattened render of the current editor design;\n- `output/preview.png`, the project preview image.\n\nThis structure is modeled on the public `DOTs.fprj` example and its accompanying directory layout. It deliberately flattens all editor objects into one bitmap. This means the resulting project has no native time, seconds, battery, steps, pulse, tap actions, or editable watch widgets. Browser preview values are frozen into the image at export time. Glass is rasterized as a simple translucent approximation.\n\n**Status: experimental and uncompiled.** The XML structure and file paths are grounded in a real Redmi Watch 5 Active sample, but the generated ZIP has not yet been opened in EasyFace Gen2 Compiler v4.51. The exact import expectations, compiler validation and output are not confirmed. Treat this as a test project for desktop validation, not a watch-installable file.\n\n## Current REDMI GLASS STUDIO export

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

Build a first FPRJ writer against the confirmed Redmi Watch 5 Active sample, beginning with a conservative static-image project. Then add native digit widgets only after generating and validating the required digit image strips and mapping their data-source IDs. Keep unsupported arbitrary text, blur and shapes out of the native project until their behavior is verified.

Obtain a known-good Redmi Watch 5 Active Gen2 sample project and inspect the actual compiler input files. Then implement a converter that writes only confirmed fields and assets. Validate the output in a compatible emulator if a matching profile exists. Do not patch firmware, bypass signing, or send unverified binaries to the watch.
