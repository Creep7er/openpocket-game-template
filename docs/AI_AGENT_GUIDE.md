# AI Agent Guide

Read `AGENTS.md`. Work only in this repository and use public Pocket APIs. Preserve the package id/resource root relationship, PixelFont, controller navigation, pause/resume, and exit flow. Use scoped CartridgeAchievements and data-only cosmetics. Direct Input, FileAccess, achievement storage, shell internals, cosmetic scripts/shaders, arbitrary roots, undeclared network, mouse-only UI, and unrelated refactors are forbidden. External cartridges are not a secure sandbox.

Prompt:

```text
Read AGENTS.md and docs/AI_AGENT_GUIDE.md.
Create an PopugVPocket cartridge with:
- cartridge type and gameplay concept;
- 3-5 achievements using scoped CartridgeAchievements;
- one bundled data-only cosmetic;
- one optional permanent milestone reward;
- controller-only pixel UI;
- package-scoped storage and CartridgeAudio;
- valid .pctrg and catalog entry draft.
Update manifests, validate, build, compute SHA-256, and report output.
```
