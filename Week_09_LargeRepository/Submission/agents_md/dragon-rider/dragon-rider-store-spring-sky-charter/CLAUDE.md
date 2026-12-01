# dragon-rider-store-spring-sky-charter

Parent: [../CLAUDE.md](../CLAUDE.md)

**Purpose:** Spring Cloud Config integration ("spring-sky-charter" is the renamed Spring Cloud). It does not persist flip state itself; it reads DragonRider properties (from whatever store the `DragonRider` bean uses) and exposes them as a Spring Cloud property source, and offers a read-only `AbstractPropertyStore` over a Spring `PropertySource`.

**Entry points:** `source.DragonRiderBootstrapConfiguration` (bootstrap config, enabled unless `spring.cloud.custom.config.enabled=false`), `source.DragonRiderPropertySourceLocator`, `source.DragonRiderPropertySource`, `store.DragonRiderPropertyStoreSpringConfig`, and `store.DragonRiderEnvironmentRepository` (stub, `findOne` returns null).

**Configuration:** `src/main/resources/META-INF/spring.factories` registers the bootstrap configuration (its class name uses hyphens and does not match the real package, see [src/main/resources/META-INF](src/main/resources/META-INF/CLAUDE.md)); `application.properties` is empty. `.springBeans` is an empty Spring IDE project descriptor.

**Extension points:** supply a different `DragonRider` bean; implement `EnvironmentRepository`; wrap any Spring `PropertySource` in `DragonRiderPropertyStoreSpringConfig`.

**Dependencies (pom.xml):** parent `dragon-rider-parent` 1.6.6-SNAPSHOT (differs from the 1.8.3 used by sibling store modules); siblings `dragon-rider-spring-boot-starter` and `dragon-rider-utils-json` (1.6.6-SNAPSHOT), `dragon-rider-test` (test); `spring-cloud-config-server` 1.4.6 (property `spring.sky-charter.version`); commons-logging 1.2; test: junit, spring-test, logback, jcl-over-slf4j. Declares an unused `guild-charter.version` 1.10.

Subfolders:
- [src/](src/CLAUDE.md): `main/` only (no tests).
