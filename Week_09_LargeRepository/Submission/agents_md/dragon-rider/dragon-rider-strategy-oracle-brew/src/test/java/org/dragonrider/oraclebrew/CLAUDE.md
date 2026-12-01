# dragon-rider-strategy-oracle-brew/src/test/java/org/dragonrider/oraclebrew

Parent: [../CLAUDE.md](../CLAUDE.md)

Four JUnit 4 tests, each with one test method that creates/loads feature `f1` using `DragonRiderOracleBrewToggleDoctrine` and asserts `exist("f1")` and `check("f1")` are true. They cover the 2x2 of rule source (KIE base name vs DRL files) and configuration style (programmatic vs XML):

- `DragonRiderOracleBrewKBaseProgrammatic`: doctrine built with ksession name `dragonriderOracleBrewStrategy`.
- `DragonRiderOracleBrewKBaseXml`: `new DragonRider("dragonrider-kbase.xml")`.
- `DragonRiderOracleBrewDRLFilesProgrammatic`: doctrine built with a set holding the sample DRL file name.
- `DragonRiderOracleBrewDRLFilesXml`: `new DragonRider("dragonrider-drl.xml")`.

Resources used are described in [../../../../resources/CLAUDE.md](../../../../resources/CLAUDE.md). No subfolders.
