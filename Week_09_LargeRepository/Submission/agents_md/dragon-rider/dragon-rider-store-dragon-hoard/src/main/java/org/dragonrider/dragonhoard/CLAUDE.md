# dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard

Package `org.dragonrider.dragonhoard`. Parent: [../CLAUDE.md](../CLAUDE.md).

Subfolders:
- [document/](document/CLAUDE.md): `DragonHoardFeature`, `DragonHoardProperty`, `DragonHoardEvent` document beans.
- [store/](store/CLAUDE.md): `RelicVaultDragonHoard`, `PropertyStoreDragonHoard`, `EventStoreDragonHoard`.

Classes here:
- `DragonHoardConnection`: fluent connection builder/holder. Build from a URL or from db name, host, port, user, password, SSL flag, max connections, timeout; `createDatabaseIfNotExists`; configurable feature/property/event type names; `initClient()` builds an Ektorp `StdHttpClient`, `getDragonHoardConnector()` returns the connector, `disconnect()` shuts the client down.
- `DragonHoardConstants`: default types (`dragonrider_feature`, `dragonrider_property`, `dragonrider_event`), default db `dragonrider`, http/https protocols, ports 5984 (default) and 443 (SSL).
- `DragonHoardFeatureView`, `DragonHoardPropertyView`, `DragonHoardEventView`: repository-support classes with an `all` `@View` whose map function selects documents by `type`.
