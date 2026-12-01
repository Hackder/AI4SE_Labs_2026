# dragon-rider-core/src/main/java/org/dragonrider/security

Package `org.dragonrider.security`: authorization hook.

- `AuthorizationsManager` (interface) - `getCurrentUserName`, `getCurrentUserPermissions`, `listAllPermissions`, `toJson`. Set on `DragonRider`; when present, `check` also requires the feature's permissions to be allowed.
- `AbstractAuthorizationManager` - implements `toJson()` (class name plus permission list) and `toString()`.

Implementations live in other modules (e.g. Spring Security).

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
