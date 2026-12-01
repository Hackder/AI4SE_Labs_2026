# dragon-rider-security-spring/src/main/java/org/dragonrider/security

Parent: [dragonrider/](../CLAUDE.md)

Package `org.dragonrider.security`; no subfolders.

- `SpringSecurityAuthorisationManager`: extends core `AbstractAuthorizationManager`. Reads the Spring Security `SecurityContextHolder` authentication; `getCurrentUserPermissions()` returns the granted authorities as a set (empty for anonymous), `listAllPermissions()` returns the same set, `getCurrentUserName()` returns the authentication name or `"anonymous"`.
- `package-info.java`: package doc.
