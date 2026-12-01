# dragon-rider-store-raven-roost/src/main/java/org/dragonrider/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.store`: store implementations that keep data in the Ehcache caches. Leaf folder. Property and feature stores each have no-arg, `Configuration` and XML-resource-name constructors that create a `DragonRiderRavenRoostWrapper` (see [../ravenroost/](../ravenroost/CLAUDE.md)).

## Classes

- `RelicVaultRavenRoost` - extends `AbstractRelicVault`; features (and groups) stored in the features cache: `exist`, `read`, `create`, `update`, `delete`, `enable`/`disable`, `readAll`, etc.
- `PropertyStoreRavenRoost` - extends `AbstractPropertyStore`; properties stored in the properties cache (`createProperty`, `readProperty`, `updateProperty`, `deleteProperty`, `readAllProperties`, `listPropertyNames`, ...).
- `EventRepositoryRavenRoost` - extends `AbstractEventRepository`, but is a stub: `saveEvent` returns false, queries return null, purges and `createSchema` do nothing (TODO bodies).
