# dragon-rider-core/src/main/java/org/dragonrider/core

Package `org.dragonrider.core`: core domain model and store SPI.

## Classes

- `Feature` - serializable toggle: uid, enable flag, description, group, permissions (roles), optional `ToggleDoctrine`, custom properties; `toJson`/`fromJson`, `enable/disable/toggle`.
- `RelicVault` (interface) - feature store SPI: CRUD, enable/disable, group and role operations, `clear`, `importFeatures`, `createSchema`. Implemented in [store](../store/CLAUDE.md).
- `ToggleDoctrine` (interface, Serializable) - strategy: `init(featureName, params)`, `getInitParams()`, `evaluate(featureName, store, ToggleContext)`. Implemented in [strategy](../strategy/CLAUDE.md).
- `ToggleContext` - typed key/value bag (string, boolean, int, double, date) passed to `check`; getters accept a `required` flag.

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
