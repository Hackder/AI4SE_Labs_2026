# dragon-rider-store-rune-coffer/src/test/java/org/dragonrider/cache/store

Feature store tests. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `RelicVaultRuneCofferTest`: large standalone JUnit suite (about 100 tests) of the `RelicVault` contract: read/enable/disable/create/delete/update, role grant/removal, groups (exist, enable, disable, read, add, remove, readAllGroups), custom properties and fixed values, `clear`. Asserts `IllegalArgumentException`, `FeatureNotFoundException`, `FeatureAlreadyExistException`, `GroupNotFoundException` for bad input. Uses an `InMemoryRelicVault` loaded from a test features file as reference data and `AssertDragonRider` helpers.
- `RelicVaultRuneCofferTestRICache`: extends core `RelicVaultTestSupport`; store is `RelicVaultRuneCoffer` on the JSR-107 reference implementation (`RICachingProvider`); cleans the store between tests.
