# dragon-rider-webapi/src/main/java/org/dragonrider/web/api/security

Parent: [api/](../CLAUDE.md)

Package `org.dragonrider.web.api.security`; no subfolders.

- `DragonRiderSecurityContext`: serializable JAX-RS `SecurityContext` holding userName, roles set and auth scheme (constants `AUTH_SCHEME_BASIC`, `AUTH_SCHEME_APIKEY`); `isUserInRole` checks the role set, `isSecure` always returns true; logs at info level.
- `DRAGONRIDERSecurityContextHolder`: final utility with a static `ThreadLocal<SecurityContext>`; `save(...)` and `getSecurityContext()`.
- `package-info.java`: package doc.
