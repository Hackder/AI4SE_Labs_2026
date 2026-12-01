# dragon-rider/dragon-rider-store-ember-ledger

Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose
Maven module `org.dragon-rider:dragon-rider-store-ember-ledger` (jar, parent `dragon-rider-parent` 1.8.3). It integrates DragonRider property stores with Netflix Archaius (`com.netflix.archaius:archaius-core`, version property `ember-ledger.version` = 0.7.3).

## Entry points
- `org.dragonrider.emberledger.PropertyStoreEmberLedger` - a `PropertyStore` backed by an Archaius/commons-configuration `AbstractConfiguration`; installs it into Archaius' `ConfigurationManager` if none is installed.
- `org.dragonrider.emberledger.DragonRiderPolledConfigurationSource` - Archaius `PolledConfigurationSource` that polls any DragonRider `PropertyStore`.

## Configuration
No config files in main. `license.licenseResolver` in the pom points at `${project.baseUri}/../src/license`.

## Extension points
Pass any `PropertyStore` (as polled source or as wrapped source) or any commons `AbstractConfiguration`; `PropertyStoreEmberLedger` extends `PropertyStoreGuildCharter`.

## Sibling dependencies (pom)
- compile: `dragon-rider-store-guild-charter` (provides `PropertyStoreGuildCharter`, `DragonCharter`), Spring core and context, archaius-core.
- test: junit, `dragon-rider-test` (`PropertyStoreTestSupport`), jcl-over-slf4j, logback-classic, spring-test.

## Subfolders
- [src/](src/CLAUDE.md) - `main` (2 classes) and `test` (3 tests + fixtures).
