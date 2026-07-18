# PopugVPocket Game Cartridge Template

Standalone Godot template for humans and AI agents. The sample is **Pocket Dodge** and targets experimental PopugVPocket SDK `0.5.1`, including scoped achievements and data-only cosmetics.

## Preview

Open `project.godot` to run a 400x320 controller-first pixel sample.

## Prerequisites

- Godot 4.7 available as `godot`/`godot4` or under `.tools/godot`.
- Python 3.10+.
- Git.

## Use This Template

Use GitHub's `Use this template` button, or clone the repository. Rename `org.example.pocketdodge` in both manifests, `cartridge/main.gd`, and the unique entry path. Do not change `res://cartridges/<id>/` to an arbitrary root.

## Run And Controls

Open `project.godot` and run. Arrow keys/WASD are D-pad; Z=A, X=B, A=X, S=Y, Enter=MENU, Escape=BACK.

## Validate And Build

```powershell
python tools/validate.py
python tools/build.py
python tools/build.py catalog-entry
```

The `.pctrg` is written to `dist/cartridges/`; the second command writes `dist/catalog-entry.json` and a SHA-256 sidecar. Install it through PopugVPocket's `Install Cartridge` picker with Developer Mode enabled.

## Manifest And Release

Update version, author, description, capabilities, license, `catalog-metadata.json`, and changelog before every release. Tag `v<manifest version>` to run `release-cartridge.yml`; it attaches the `.pctrg`, SHA-256, and catalog entry draft. Submit that draft through a catalog pull request; the workflow never publishes directly to catalog main.

## Creating Your Cartridge Without AI

Start with `cartridge/main.gd`, keep each screen operable with console buttons, save only through `PocketStorage`, and iterate in Godot. Read `docs/API.md` and `docs/BUILDING.md` before adding features.

## Creating With Codex

Use the prompt in `docs/AI_AGENT_GUIDE.md`. Codex must read `AGENTS.md`, stay inside the cartridge root, validate, and build before reporting completion.

## Troubleshooting

- `Godot executable not found`: add Godot to PATH or `.tools/godot`.
- `entry scene root`: update every package id occurrence consistently.
- `direct Input/FileAccess`: use Pocket APIs.
- Installation blocked: enable Developer Mode only for code you trust.

## License

MIT for template code. Replace author metadata for your cartridge and document third-party assets.
