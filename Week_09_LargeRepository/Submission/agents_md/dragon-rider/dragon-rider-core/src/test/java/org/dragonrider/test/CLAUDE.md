# src/test/java/org/dragonrider/test/

Package `org.dragonrider.test`: JUnit 4 tests for the `DragonRider` facade and `Feature`, shared base classes, and one sub-package per main package. Fixtures are in [../../../../resources/CLAUDE.md](../../../../resources/CLAUDE.md).

## Classes here
- `AbstractDragonRiderTest` (implements `TestConstantsDragonRider`): base class for tests that need a configured `DragonRider`; used by the strategy and security tests.
- `TestConstantsDragonRider`: interface of shared constants (feature ids, file names).
- `AssertDragonRider`: assertion helper for `DragonRider` state.
- `DefinedPermissionSecurityManager`: test `AbstractAuthorizationManager` with fixed permissions.
- `DragonRiderTest`: the public API: check, enable/disable, create, delete, groups, import/export, not-found errors.
- `DragonRiderInitializationTest`: constructors and XML initialization.
- `DragonRider_autocreate_multithreaded_Test`: autoCreate behaviour under concurrent threads.
- `FeatureTest`: `Feature` bean validation (IllegalArgumentException cases), properties, PropertyNotFound.

## Subfolders
- [audit/](audit/CLAUDE.md): event/audit repositories, workers, proxies.
- [cache/](cache/CLAUDE.md): cache manager and cache proxy (with polling).
- [parser/](parser/CLAUDE.md): XML parsing and import/export.
- [property/](property/CLAUDE.md): typed properties and property stores.
- [security/](security/CLAUDE.md): authorization manager.
- [store/](store/CLAUDE.md): in-memory and JDBC feature stores.
- [strategy/](strategy/CLAUDE.md): toggle strategies (and `el/` expressions).
- [utils/](utils/CLAUDE.md): utilities, JSON marshalling, JDBC test helpers.
- [web/](web/CLAUDE.md): `ApiConfig` tests.

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
