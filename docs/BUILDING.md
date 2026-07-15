# Building

Run `python tools/validate.py`, then `python tools/build.py`. The standalone builder calls Godot `--export-pack`, verifies a real PCK header and SHA-256, and writes `dist/cartridges/<id>-<version>.pctrg`.
