# dragon-rider-store-titan-vault/src/test/java/org/dragonrider/titanvault/test

Parent: [../CLAUDE.md](../CLAUDE.md)

Two integration tests, both `@Ignore`d (they need a running TitanVault/Couchbase-style server at 127.0.0.1 with user `Administrator`). Each extends a shared support class from `dragon-rider-test`, builds a static `TitanVaultConnection` with `addNode`, credentials and a bucket name, clears the store and imports an XML file.

- `RelicVaultTitanVaultTest`: extends `RelicVaultTestSupport`; uses `RelicVaultTitanVault` with feature bucket `dragonriderFeatures`.
- `PropertyStoreTitanVaultTest`: extends `PropertyStoreTestSupport`; uses `PropertyStoreTitanVault` with property bucket `dragonriderProperties`.

No test exists for the event repository (it is only a stub). No subfolders.
