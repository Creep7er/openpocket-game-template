#!/usr/bin/env python3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools/popugvpocket_sdk"))
import cartridge_builder

if len(sys.argv) > 1 and sys.argv[1] == "catalog-entry":
    from catalog_entry import main
    raise SystemExit(main())

output = cartridge_builder.build(ROOT / "cartridge", ROOT / "dist/cartridges")
result = cartridge_builder.inspect(output)
print(f"[OK] {result.manifest['id']} {result.manifest['version']}")
print(output)
