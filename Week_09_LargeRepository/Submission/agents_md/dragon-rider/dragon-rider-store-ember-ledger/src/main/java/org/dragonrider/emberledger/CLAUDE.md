# dragon-rider/dragon-rider-store-ember-ledger/src/main/java/org/dragonrider/emberledger

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.emberledger`: bridges DragonRider property stores and Netflix Archaius ("EmberLedger" in this codebase's naming; the pom property is `ember-ledger.version` 0.7.3 on artifact `com.netflix.archaius:archaius-core`). No subfolders.

## Classes

- `PropertyStoreEmberLedger` - extends `PropertyStoreGuildCharter` (from the sibling guild-charter commons-configuration store). Constructor `(AbstractConfiguration dc)` calls super and, if `ConfigurationManager.isConfigurationInstalled()` is false, installs the configuration into Archaius' `ConfigurationManager`. Constructor `(PropertyStore source)` wraps the source in a `DragonCharter` and delegates to the first one.
- `DragonRiderPolledConfigurationSource` - implements Archaius `PolledConfigurationSource`. Holds a `PropertyStore` (constructor or `setDragonRiderStore`). `poll(...)` throws `IllegalStateException` if no store is set; otherwise reads all properties and returns `PollResult.createFull(...)` with every value converted via `asString()` (commons-configuration treats everything as String).

Used together: a store is the polled source of an Archaius `DynamicConfiguration`, which `PropertyStoreEmberLedger` can then expose back as a `PropertyStore`.
