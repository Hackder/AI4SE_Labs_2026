# dragon-rider-core/src/main/java/org/dragonrider

Root package `org.dragonrider`; holds the main entry class.

- `DragonRider` - façade of the library. `check(featureId[, ToggleContext])` evaluates enabled flag, then authorization (if an `AuthorizationsManager` is set), then the feature's `ToggleDoctrine`, and publishes an audit event. Also feature/property CRUD, groups, import/export, `autoCreate`, `audit()`, `cache(...)`, `createSchema`, `stop`. Defaults to `InMemoryRelicVault`, `InMemoryPropertyStore`, `InMemoryEventRepository`. Initialization is `synchronized`; current context is kept in a `ThreadLocal`.
- `package-info.java` - package docs.

## Subfolders

- [audit/](audit/CLAUDE.md) - events, publisher, repositories, charts.
- [cache/](cache/CLAUDE.md) - cache proxy and polling.
- [conf/](conf/CLAUDE.md) - XML parsing/export.
- [core/](core/CLAUDE.md) - Feature, RelicVault, ToggleDoctrine, ToggleContext.
- [exception/](exception/CLAUDE.md) - runtime exceptions.
- [mapper/](mapper/CLAUDE.md) - store object mapper interfaces.
- [property/](property/CLAUDE.md) - typed properties and property stores.
- [security/](security/CLAUDE.md) - authorization manager contract.
- [store/](store/CLAUDE.md) - feature stores (memory, JDBC, key-value).
- [strategy/](strategy/CLAUDE.md) - toggle strategies.
- [utils/](utils/CLAUDE.md) - static helpers.
- [web/](web/CLAUDE.md) - web API config and constants.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
