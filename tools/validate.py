#!/usr/bin/env python3
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
package = json.loads((ROOT / "cartridge/manifest.json").read_text(encoding="utf-8"))
cartridge = json.loads((ROOT / "cartridge/cartridge.json").read_text(encoding="utf-8"))
assert package["id"] == cartridge["id"]
assert package["version"] == cartridge["version"]
assert package["type"] in {"app", "game"}
assert (ROOT / "cartridge" / package["entry_scene"]).exists()
assert cartridge["entry_scene"].startswith(f"res://cartridges/{package['id']}/")
for script in (ROOT / "cartridge").glob("**/*.gd"):
    text = script.read_text(encoding="utf-8")
    assert not re.search(r"\bInput\.", text), f"direct Input in {script}"
    assert "FileAccess" not in text, f"direct FileAccess in {script}"
assert "PixelFont" in (ROOT / "cartridge/main.gd").read_text(encoding="utf-8")
print("OpenPocket template validation passed.")
