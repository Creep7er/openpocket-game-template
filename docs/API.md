# Pocket API

Experimental 0.5.0 services: PocketInput for controls, PocketStorage for package settings/data, PocketAudio/CartridgeAudio for feedback, PocketTheme for palette, PocketSystem for context, and CartridgeAchievements for scoped progress. Emit `request_system_menu` and `exit_to_library` for lifecycle actions.

Use `CartridgeAchievements.emit_event`, `increment`, or `set_value` with event names declared in `cartridge.json`. The host binds calls to the active cartridge ID. Never write profile achievement or reward files directly.
