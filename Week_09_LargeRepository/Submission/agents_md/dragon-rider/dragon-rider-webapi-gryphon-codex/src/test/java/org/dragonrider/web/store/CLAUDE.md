# dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/store

Tests for the HTTP-backed store `RelicVaultHttp`. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `RelicVaultHttpTest` - extends `RelicVaultTestSupport` (from the `dragon-rider-test` dependency); in a `@BeforeClass` it creates and starts a `RelicVaultHttpTestIT` (a `JerseyTest` on Grizzly) and runs the shared store test suite against the remote `RelicVaultHttp`. Adds its own `@Test`s such as `testGrantRoleToFeatureRoleDoesNotExist`.
- `RelicVaultHttpTestIT` - extends `AbstractWebResourceTestIT` (see [../api/test/it/](../api/test/it/CLAUDE.md)); it is the server-side Jersey test fixture that `RelicVaultHttpTest` boots.
