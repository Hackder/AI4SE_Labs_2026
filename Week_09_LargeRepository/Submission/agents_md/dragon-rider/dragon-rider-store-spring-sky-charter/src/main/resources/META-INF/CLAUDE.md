# dragon-rider-store-spring-sky-charter/src/main/resources/META-INF

Parent: [../CLAUDE.md](../CLAUDE.md)

Leaf folder with one file:
- `spring.factories`: registers `org.springframework.cloud.bootstrap.BootstrapConfiguration` so Spring Cloud loads the DragonRider bootstrap configuration at startup. Note: the registered class name is written `org.dragon-rider.spring.sky-charter.source.DragonRiderBootstrapConfiguration` (hyphenated), which does not match the actual Java package `org.dragonrider.spring.skycharter.source`; it looks like a rename artifact and probably needs fixing for the auto-registration to resolve.
