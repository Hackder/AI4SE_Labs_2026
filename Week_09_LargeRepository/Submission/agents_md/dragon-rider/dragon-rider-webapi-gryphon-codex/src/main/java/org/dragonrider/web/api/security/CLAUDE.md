# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api/security

Package `org.dragonrider.web.api.security`: authentication and authorization for the API. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `DragonRiderAuthenticationFilter` - `ContainerRequestFilter`. Static `ApiConfig` (set via `setApiConfig`). Lets GET of the WADL through; otherwise requires an Authorization header, accepting either an API key (`PARAM_AUTHKEY=...`, checked against `apiConfig.getApiKeys()`) or HTTP Basic (user/password from `apiConfig.getUsers()`). On success it sets a `DragonRiderSecurityContext` carrying the permissions from `apiConfig.getPermissions()`; failures throw 401 with an HTML body.
- `DragonRiderAuthorizationFilter` - `ContainerRequestFilter` using `ResourceInfo`. `@DenyAll` on the method gives 403, `@PermitAll` passes, `@RolesAllowed` (class plus method roles) is compared to the roles of the `DragonRiderSecurityContext`, else 403.
- `DRAGONRIDERSecurityContextAuthenticationManager` - extends `AbstractAuthorizationManager`; resolves current user name and permissions from the `DragonRiderSecurityContext` of the current `ContainerRequest`, and `listAllPermissions()` from the authentication filter's `ApiConfig`.

Enabled by `DragonRiderApiApplicationGryphonCodex` in [../](../CLAUDE.md) depending on `ApiConfig`.
