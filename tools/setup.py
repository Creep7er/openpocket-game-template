#!/usr/bin/env python3
from pathlib import Path
print("PopugVPocket SDK", (Path(__file__).parent / "popugvpocket_sdk/VERSION").read_text().strip())
print("Setup complete. Open project.godot in Godot 4.7.")
