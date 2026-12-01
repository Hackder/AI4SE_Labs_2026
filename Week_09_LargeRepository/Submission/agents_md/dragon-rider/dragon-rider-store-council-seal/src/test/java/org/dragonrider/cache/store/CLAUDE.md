# dragon-rider-store-council-seal/src/test/java/org/dragonrider/cache/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Embedded-Consul tests for the council-seal stores.

Subfolders:
- [it/](it/CLAUDE.md): integration tests against an external Consul (both `@Ignore`d).

Classes here:
- `PropertyStoreCouncilSealEmbeddedTest` and `RelicVaultCouncilSealEmbeddedTest` extend the shared `PropertyStoreTestSupport` / `RelicVaultTestSupport` suites. `@BeforeClass` starts an embedded Consul process (`CouncilSealStarterBuilder`, datacenter `test-dc`, node `dragonrider-embedded`, HTTP port 8800) and `@AfterClass` closes it. `initPropertyStore()` / `initStore()` connect via `Consul.builder().withUrl("http://localhost:8800")` and import `dragonrider.xml`.
- Both classes are annotated `@Ignore`.
