# dragon-rider/dragon-rider-herald-hall/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md)

Fixtures on the test classpath (also added as an extra classpath element by the pom's `exec-maven-plugin` configuration so `mvn compile exec:java` finds them). No subfolders.

- `dragon-rider-herald-hall-config.xml` - Spring beans file: map `AUTHORIZED_USERS` (admin/admin, clu/clu), environment bean `dev` (a `DragonRider` built from `dragon-rider-herald-hall-features.xml`, audit enabled) and `int` (a `DragonRider` using an in-memory store `INT.STORE` loaded from the same features file). Each `DragonRider` bean becomes a connectable environment of the CLI. Intended to be loaded by `DragonRiderHeraldHallProcessor`.
- `dragon-rider-herald-hall-features.xml` - DragonRider features definition: features (e.g. `AwesomeFeature`, `first` with USER role and typed custom properties, `second`, `forth` with an expression flip strategy) and groups `GRP0`, `GRP1`. Source of the data the tests act on.
- `main.cmd` - Windows batch launcher: checks `JAVA_HOME` and `DRAGONRIDER_HOME`, builds a classpath from `%DRAGONRIDER_HOME%\lib` jars (rune-ward, core, herald-hall, store-rune-coffer, jansi, ...) and runs `MainHeraldHall`. Not used by the tests.
