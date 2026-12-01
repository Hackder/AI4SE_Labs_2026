# dragon-rider-test/src/test/java/org/dragonrider/test/security

Parent: [test/](../CLAUDE.md)

Tests of the support classes `AssertDragonRider` and `DefaultAuthorisationManager` (both in `src/main`, see [main security](../../../../../../main/java/org/dragonrider/test/security/CLAUDE.md)). No subfolders.

- `AssertTest`: JUnit; `@Before` initialises a DragonRider, then 7 tests exercise assertions such as user allowed / not allowed, property exists, feature not flipped, feature without properties.
- `DefaultAuthorisationTest`: 2 tests on `DefaultAuthorisationManager` (`testDefaultSecurityManager`, `testDefaultSecurityManagerBis`).
