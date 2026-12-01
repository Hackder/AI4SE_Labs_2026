# dragon-rider/dragon-rider-store-ember-ledger/src/test/java/org/dragonrider/emberledger

Parent: [../CLAUDE.md](../CLAUDE.md)

JUnit 4 tests for package `org.dragonrider.emberledger`. No subfolders.

- `PropertyStoreAsEmberLedgerInputTest` - installs an Archaius `DynamicConfiguration` polling an `InMemoryPropertyStore("dragonrider-properties.xml")` via `DragonRiderPolledConfigurationSource` (`FixedDelayPollingScheduler`, 100 ms), then reads properties `e` and `c` through `DynamicPropertyFactory` (prints values, no assertions). Also exercises the setter-based initialization.
- `PropertyStoreEmberLedgerCommonsConfTest` - extends `PropertyStoreTestSupport` (from dragon-rider-test); builds `PropertyStoreEmberLedger` over a `DragonCharter` wrapping an in-memory store. Adds checks that `existProperty("a")` is true and that an uninitialized `PropertyStoreGuildCharter` throws `IllegalStateException`. Ignores `updateKOInvalidValue` and `updateOKProperties` (fixed values ignored, everything is String) and overrides `readOKFixed` and `updateOK` with String-based expectations.
- `PropertyStoreEmberLedgerPolledSourceTest` - same shared store test suite, but the store is built from a polled `DynamicConfiguration`; also asserts `poll` on a source without a store throws `IllegalStateException`. Same ignored/overridden cases.

Resources are in [../../../../resources/CLAUDE.md](../../../../resources/CLAUDE.md).
