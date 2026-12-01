# dragon-rider-test

Parent: [dragon-rider/](../CLAUDE.md)

Purpose: shared test-support library for DragonRider. It ships abstract JUnit suites that any store/cache/audit implementation module can subclass to verify its behaviour, plus assertion helpers and a test authorisation manager.

Main entry points (`src/main/java/org/dragonrider/test`):
- `RelicVaultTestSupport`, `PropertyStoreTestSupport`, `EventRepositoryTestSupport`, `AbstractCacheManagerJUnitTest`: abstract suites; subclasses implement `initStore()`, `initPropertyStore()`, `initRepository()` or `getCacheManager()`.
- `AssertDragonRider`: fluent assertions; `TestsDragonRiderConstants`: shared ids and file name.
- `DefaultAuthorisationManager`: configurable `AuthorizationsManager`.

Configuration: `src/main/resources` holds `test-dragon-rider-features.xml`, `logback.xml`, `logback-test.xml`. `.gitignore` contains `/bin`.

Extension points: subclass the abstract suites for a new backend; the in-memory tests in `src/test` are the working examples.

Dependencies (pom.xml): parent `dragon-rider-parent:1.8.3`; sibling `dragon-rider-core` (`${project.version}`); `jcl-over-slf4j`, `logback-classic`, `junit` (compile scope as declared without a scope element); test scope: `hsqldb`, `mockito-all`, `spring-jdbc`.

Subfolders:
- [src/](src/CLAUDE.md): `main` (the library) and `test` (its self-tests).
