# Install RE7 on Redmi Watch 5 Active (Android)

The intended install file is `RE7.mwz`.

1. Download `RE7.mwz` from the latest GitHub Release.
2. Open the modified Mi Fitness app.
3. Open Local watchfaces uploader.
4. Leave Verify signature disabled.
5. For this minimal package, turn **Verify capability set OFF** because no device capability manifest is bundled.
6. Tap Select the mwz/zip file and choose `RE7.mwz`.
7. If the archive is accepted, follow the uploader's prompts to install it.

The archive is a minimal MWZ v2 ZIP containing:
- `description.xml`
- `resource.bin` (compiled EasyFace watchface, DeviceType 3651)
- `preview/preview.png`

The build pipeline checks the ZIP directory, CRC, full decompression and exact resource.bin contents before publishing.

Important: successful archive validation does not guarantee that the watch will render every element correctly. Animation and live heart-rate color switching still need physical-watch testing. If the uploader again reports decompression failure, send a screenshot of the selected filename and the full log; do not try the old RE7.bin in this uploader.
