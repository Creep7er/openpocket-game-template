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
assert cartridge["sdk_version"] == "0.5.0"
achievement_ids = {item["id"] for item in cartridge.get("achievements", [])}
assert len(achievement_ids) == len(cartridge.get("achievements", []))
for achievement in cartridge.get("achievements", []):
    assert achievement["type"] in {"event", "counter", "value"}
for cosmetic in cartridge.get("cosmetics", {}).get("provided", []) + cartridge.get("cosmetics", {}).get("rewards", []):
    path = cosmetic.get("definition") or cosmetic.get("asset")
    assert path and ".." not in Path(path).parts and (ROOT / "cartridge" / path).exists()
for script in (ROOT / "cartridge").glob("**/*.gd"):
    text = script.read_text(encoding="utf-8")
    assert not re.search(r"\bInput\.", text), f"direct Input in {script}"
    assert "FileAccess" not in text, f"direct FileAccess in {script}"
assert "PixelFont" in (ROOT / "cartridge/main.gd").read_text(encoding="utf-8")
assert "CartridgeAchievements" in (ROOT / "cartridge/main.gd").read_text(encoding="utf-8")
print("PopugVPocket template validation passed.")
