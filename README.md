# REDMI GLASS STUDIO

Browser-based watchface concept editor for **Redmi Watch 5 Active**.

## Current MVP

- Drag-and-drop canvas (320 × 385 logical pixels).
- Editable objects: time mockup, seconds mockup, date, text, battery/steps/pulse placeholders, activity ring, shape, glass panel and image.
- Per-object position, dimensions, typography, color, opacity, radius, visibility and glass toggle.
- Layer ordering, duplicate and delete.
- Twelve distinct starting layouts: STALKER, METRO, DOOM, CYBERPUNK, VALHEIM, ROCKET LEAGUE, OVERWATCH, DOTA 2, COUNTER-STRIKE, LIQUID GLASS, MINIMAL and FROST.
- Background image import, project JSON import/export and PNG preview export.
- Responsive layout for desktop and mobile browsers.

## Run

Open `index.html` in a modern browser, or enable GitHub Pages for the repository and use the published site.

## Important compatibility note

This is a **visual editor prototype**, not a watch firmware flasher and not an EasyFace-compatible package exporter. Values such as time, battery, steps and pulse are currently visual placeholders. The PNG export is a preview render and does not reproduce browser glass refraction or every CSS effect.

No firmware is modified. No connection to the watch is required.

## Next engineering stages

1. Validate the exact Redmi Watch 5 Active display profile and supported asset constraints.
2. Build a verified bridge from project objects to EasyFace/Gen2 compiler inputs.
3. Test output in MiWatchEmulator where a compatible device profile exists.
4. Only then assess a safe real-device installation path.
