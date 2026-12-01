# dragon-rider/dragon-rider-herald-hall/src/test/java/org/dragonrider/heraldhall

Parent: [../CLAUDE.md](../CLAUDE.md)

JUnit 4 tests of the CLI, in package `org.dragonrider.heraldhall`. No subfolders. Command tests drive `DragonRiderHeraldHallProcessor.evaluate(...)` against the Spring context named `dragonrider-heraldhall-config.xml` (the resource on disk is named `dragon-rider-herald-hall-config.xml`; the mismatch looks like a rename artifact, not verified at runtime).

- `AbstractCommandLineTest` - base class: creates the processor before each test, redirects System.out/err to buffers, offers `assertOutputContains(...)`.
- `TestNotConnected` - not-connected behaviour: banner/prompt, `help`, `?`, `list`, `ls`, invalid command, connect to unknown env, bad/missing credentials (env stays null), valid `connect dev -u admin -p admin`.
- `TestConnected` - after connecting: `conf`, `ls`, `features`, `properties`, audit on/off (asserts `isEnableAudit`), enable/disable feature, enable/disable group, grant/revoke, addToGroup/removeFromGroup and `update`, each with valid and invalid argument cases (mostly exercising paths without many assertions).
- `AnsiTerminalTest` - private-constructor instantiation of `AnsiTerminal` and `OSUtil`, enum code/valueOf checks for ANSI colours, attributes and `OSSupported`, `print` per OS, and a smoke run of `MainHeraldHall.main` in a thread interrupted after 1 s.
- `ParserTest` - parses a sample connect command line with the commons-cli options from `DragonRiderHeraldHallOptions` and prints the result.
