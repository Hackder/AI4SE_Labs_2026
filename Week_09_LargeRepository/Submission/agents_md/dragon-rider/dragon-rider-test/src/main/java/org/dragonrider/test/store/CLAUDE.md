# dragon-rider-test/src/main/java/org/dragonrider/test/store

Parent: [test/](../CLAUDE.md)

Package for feature-store tests; no subfolders.

- `RelicVaultTestSupport`: abstract JUnit suite for any `RelicVault` implementation. Subclasses implement `initStore()` (and may override `enablePause()`); it holds a reference `InMemoryRelicVault` loaded from `TEST_FEATURES_FILE`, an `AssertDragonRider`, and tests covering init, read/readAll, null/empty argument errors, and more store operations.
- `package-info.java`: package doc ("SuperClasses to test features stores").

Used by e.g. `InMemoryRelicVaultTest` in [src/test store](../../../../../../test/java/org/dragonrider/test/store/CLAUDE.md).
