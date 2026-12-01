# dragon-rider-strategy-oracle-brew

Parent: [../CLAUDE.md](../CLAUDE.md)

**Purpose:** extra toggle (flipping) strategy for DragonRider that decides whether a feature is on by running Drools rules. Jar module with parent `dragon-rider-parent` 1.8.3.

**Entry points:** `DragonRiderOracleBrewToggleDoctrine` (the strategy, configured with a KIE session name via param `basename` or DRL files via param `ruleFiles`), backed by the singleton `DragonRiderOracleBrewService`. Rules receive a `DragonRiderOracleBrewRequest` fact and a `store` global and must set `evaluated` and `toggled`.

**Configuration:** either a `kmodule.xml` on the classpath naming a ksession, or a set of DRL files; both can be given in DragonRider XML as `<flipstrategy>` params (see test resources). The Drools version is the pom property `oracle-brew.version` (6.3.0.Final).

**Extension points:** write your own DRL rules; subclassing `RevolvingDoctrine` is the strategy extension mechanism used here.

**Dependencies (pom.xml):** sibling `dragon-rider-core` (`${project.version}`), `drools-core` and `drools-compiler`; junit in test scope.

Subfolder:
- [src/](src/CLAUDE.md): main code and tests.
