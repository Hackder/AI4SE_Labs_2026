# dragon-rider-strategy-oracle-brew/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Fixtures for the Drools-based strategy tests.

- `dragon-riderOracleBrewSample.drl`: sample Drools rule file. Rule `f1_checkSampleThreshold` (mvel dialect) matches a `DragonRiderOracleBrewRequest` for feature `f1` not yet evaluated, prints some lines, and modifies it to `evaluated = true`, `toggled = true`. Declares a `store` global of type `RelicVault`.
- `dragon-rider-drl.xml`: DragonRider config with feature `f1` using `DragonRiderOracleBrewToggleDoctrine` with param `ruleFiles` pointing at the DRL file.
- `dragon-rider-kbase.xml`: same feature `f1`, but with param `basename` = `dragon-riderOracleBrewStrategy` (the ksession in `kmodule.xml`).

Tests load these by short names (`dragonrider-drl.xml`, `dragonrider-kbase.xml`, `dragonriderOracleBrewSample.drl`, ksession `dragonriderOracleBrewStrategy`), which differ in spelling from the file names here (`dragon-rider-...`); check this if a test cannot find a resource.

Subfolder:
- [META-INF/](META-INF/CLAUDE.md): `kmodule.xml` KIE module definition.
