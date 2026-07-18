# AGENTS.md

- Do not modify the PopugVPocket runtime.
- Use PocketInput, never direct Input in cartridge code.
- Use package-scoped PocketStorage, never direct FileAccess.
- Emit scoped progress through CartridgeAchievements; never write profile achievement files.
- Cosmetics are data-only JSON/images under the cartridge root; do not ship cosmetic scripts or shaders.
- Preserve the unique cartridge resource root.
- Do not add network access without a declared future capability.
- Use PixelFont and pixel-art UI; no default fonts.
- Every screen must support controller-only navigation; no mouse-only UI.
- Avoid unrelated refactors.
- Run `python tools/validate.py` and `python tools/build.py`.
- Prepare a catalog entry draft and SHA-256 for the GitHub Release asset.
