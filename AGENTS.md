# AGENTS.md

- Do not modify the OpenPocket runtime.
- Use PocketInput, never direct Input in cartridge code.
- Use package-scoped PocketStorage, never direct FileAccess.
- Preserve the unique cartridge resource root.
- Do not add network access without a declared future capability.
- Use PixelFont and pixel-art UI; no default fonts.
- Every screen must support controller-only navigation; no mouse-only UI.
- Avoid unrelated refactors.
- Run `python tools/validate.py` and `python tools/build.py`.
