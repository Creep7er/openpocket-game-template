#!/usr/bin/env python3
from pathlib import Path
print("OpenPocket SDK", (Path(__file__).parent / "openpocket_sdk/VERSION").read_text().strip())
print("Setup complete. Open project.godot in Godot 4.7.")
