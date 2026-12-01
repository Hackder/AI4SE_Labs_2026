# dragon-rider-webapi-gryphon-codex/src/test/resources

Test-only configuration files (leaf folder, no subfolders). Parent: [../CLAUDE.md](../CLAUDE.md)

## Files

- `dragon-rider.xml` - sample feature definitions: `<feature uid=... enable=...>` entries (e.g. `sayHello`, `sayGoodBye`), `<feature-group>` elements (`Groupe1`, `strategies`), a `<security><role name="Users"/>` example and `<flipstrategy>` examples (expression strategy with `third | second`, release date strategy).
- `spring-context.xml` - Spring beans: a `DragonRider` bean whose store is a `RelicVaultHttp` constructed with root URL `http://localhost:9998/dragon-rider` (remote HTTP client store).
- `test-WebApi-context.xml` - Spring beans: a `DragonRider` bean backed by an `InMemoryRelicVault` (location `test-WebApi-dragon-rider.xml`) plus a `RelicVaultResource` bean for the web API (file continues beyond what is summarised here).

I did not find Java test code in this module that loads these by name in the files I read; they are test classpath resources available to the tests under [../java/](../java/CLAUDE.md).
