# dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard/store

Store implementations. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

All take a `DragonHoardConnection` plus the matching view, have a no-arg constructor, `createSchema()` and connection/view getters and setters.
- `RelicVaultDragonHoard` (extends `AbstractRelicVault`): feature store. Full vault API (enable/disable, create/read/update/delete, roles, groups, `readAll`, `clear`), plus document-level helpers `getFeatures()`, `getFeatures(group)`, `getFeature(uid)`, `createFeature`, `updateFeature`, `removeFeature`. Validates null/empty ids and group names.
- `PropertyStoreDragonHoard` (extends `AbstractPropertyStore`): property store; properties are deserialised from the JSON string in `DragonHoardProperty`; helpers `getProperties`, `getProperty`, `createProperty(DragonHoardProperty)`, `updateProperty`, `removeProperty`.
- `EventStoreDragonHoard` (extends `AbstractEventRepository`): event repository with `saveEvent`, `getEventByUUID`, audit trail / usage search and purge methods, document helpers (`getEvents`, `getEvent`, `createEvent`, `updateEvent`, `removeEvent`); the host/user/source/feature hit-count methods return empty maps.
