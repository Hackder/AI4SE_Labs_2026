# dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test/embedded

Tests running against an embedded Grizzly HTTP server. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `AbstractEmbeddedGrizzlyIntegrationTest` - base class. `@BeforeClass` builds a Grizzly `WebappContext` with a Jersey `ServletContainer` servlet whose `javax.ws.rs.Application` is `SampleDragonRiderJersey2Application`, listening on localhost:3388, plus a Jersey `Client` with Jackson provider and `DragonRiderJacksonMapper`. `@Before` starts the server, `@After` calls `shutdownNow()`. `target()` returns a `WebTarget` for the server root.
- `DRAGONRIDERIntegrationTest` - extends the base; one `@Test` (`testDragonRider`) calling the running API.
