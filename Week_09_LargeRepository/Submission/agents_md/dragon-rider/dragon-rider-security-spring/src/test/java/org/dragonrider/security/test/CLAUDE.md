# dragon-rider-security-spring/src/test/java/org/dragonrider/security/test

Parent: [security/](../CLAUDE.md)

Tests for `SpringSecurityAuthorisationManager`. No subfolders.

- `FlipSecurityTests`: plain JUnit. `setUp` installs a Spring Security `SecurityContext` with user `user1` holding `ROLE_USER`, builds `new DragonRider("test-dragonrider-security-spring.xml")` and sets a `SpringSecurityAuthorisationManager`; the test asserts `getCurrentUserName()` is `user1`, `check("first")` is true and `check("third")` is false (roles X/Y required). `tearDown` restores the original context.
- `FlipSecurityTests2`: same scenario, run with `SpringJUnit4ClassRunner` and `@ContextConfiguration(locations = "classpath:*applicationContext-dragonrider-security.xml")`; it asserts `check("first")` true and `check("third")` false.

Resources used: see [test resources](../../../../../resources/CLAUDE.md).
