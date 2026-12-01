# dragon-rider-store-dragon-hoard/src/test/java/org/dragonrider/dragonhoard/store

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

Test classes intended to run against a `dragonhoard:latest` Docker container (Testcontainers `GenericContainer`, port 5984, user/password `dragonrider`). In the sources read, they are largely stubs:
- `RelicVaultDragonHoardTest`: declares the `@ClassRule` container; `initStore()` returns `null` with the real setup (connection, `RelicVaultDragonHoard`, XML import) commented out.
- `PropertyStoreDragonHoardTest`: class is `@Ignore`d; container and `initPropertyStore()` stub.
- `EventStoreDragonHoardTest`: container plus `initRepository()`; its test methods (hit counts, usage history, audit trail, purge, search...) are all `@Ignore`d.

So effectively nothing runs here today.
