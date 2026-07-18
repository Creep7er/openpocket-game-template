#!/usr/bin/env python3
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    manifest = json.loads((ROOT / "cartridge/cartridge.json").read_text(encoding="utf-8"))
    metadata = json.loads((ROOT / "catalog-metadata.json").read_text(encoding="utf-8"))
    archives = sorted((ROOT / "dist/cartridges").glob("*.pctrg"), key=lambda path: path.stat().st_mtime)
    if not archives:
        raise SystemExit("Build the cartridge before generating a catalog entry.")
    archive = archives[-1]
    data = archive.read_bytes()
    cosmetics = manifest.get("cosmetics", {})
    provided = cosmetics.get("provided", [])
    store = manifest.get("store", {})
    entry = {
        "schema_version": 2,
        "id": manifest["id"], "name": manifest["name"], "version": manifest["version"],
        "type": manifest["type"], "category": manifest.get("category", "other"),
        "author": manifest.get("author", {}), "description": manifest.get("description", ""),
        "repository": metadata["repository"],
        "featured": bool(store.get("featured", False)), "tags": store.get("tags", []),
        "release": {
            "download_url": f"{metadata['repository']}/releases/download/v{manifest['version']}/{archive.name}",
            "sha256": hashlib.sha256(data).hexdigest(), "size": len(data),
        },
        "icon_url": metadata.get("icon_url", ""), "screenshots": metadata.get("screenshots", []),
        "runtime": manifest.get("runtime", {}), "capabilities": manifest.get("capabilities", []),
        "content": {
            "achievements": len(manifest.get("achievements", [])),
            "themes": sum(1 for item in provided if item.get("type") == "theme"),
            "backgrounds": sum(1 for item in provided if item.get("type") == "background"),
            "unlockable_rewards": len(cosmetics.get("rewards", [])),
        },
        "license": manifest.get("license", ""), "moderation_status": "pending",
    }
    output = ROOT / "dist/catalog-entry.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(entry, indent=2) + "\n", encoding="utf-8")
    (archive.with_suffix(archive.suffix + ".sha256")).write_text(f"{entry['release']['sha256']}  {archive.name}\n", encoding="ascii")
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
