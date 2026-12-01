# dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test/filter

Unit tests (Mockito-based, no server) for the request filters. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `ApiKeyValidatorFilterTest` - checks `ApiKeyValidatorFilter`: a valid key passes; missing header, unknown key (and other cases) expect `WebApplicationException`.
- `SecurityAuthenticationFilterTest` - checks `DragonRiderAuthenticationFilter`: GET of the WADL is allowed; missing authorization header and invalid values expect `WebApplicationException`.
- `SecurityAuthorizationFilterTest` - checks `DragonRiderAuthorizationFilter` for `@DenyAll` (exception), `@PermitAll` and `@RolesAllowed` handling.
- `MockResourceClass` - helper resource with methods `denyAll`, `permitAll`, `user` and `nothing`, annotated with JSR-250 annotations, used by the authorization test.
