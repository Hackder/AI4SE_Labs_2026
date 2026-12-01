# dragon-rider-security-spring

Parent: [dragon-rider/](../CLAUDE.md)

Purpose: Spring Security integration for DragonRider authorisation. It supplies an authorisation manager that derives the current user name and permissions (granted authorities) from Spring Security's `SecurityContextHolder`, so role-protected features can be checked against the logged-in user.

Main entry point: `org.dragonrider.security.SpringSecurityAuthorisationManager` (extends `AbstractAuthorizationManager` from core).

Configuration: none in main. Wire it by setting it on a `DragonRider` instance (`setAuthorizationsManager(...)`) or as the `authorizationsManager` property of a Spring `DragonRider` bean (see test resources).

Extension points: extend `SpringSecurityAuthorisationManager` or `AbstractAuthorizationManager` to change how permissions are derived.

Dependencies (pom.xml): parent `dragon-rider-parent:1.8.3`; sibling module `dragon-rider-core` (`${project.version}`); `spring-context`, `spring-security-core`, `spring-security-web`, `spring-security-config`; test scope: `junit`, `jcl-over-slf4j`, `logback-classic`, `spring-test`.

Subfolders:
- [src/](src/CLAUDE.md): `main` (one class) and `test` (two JUnit classes plus resources).
