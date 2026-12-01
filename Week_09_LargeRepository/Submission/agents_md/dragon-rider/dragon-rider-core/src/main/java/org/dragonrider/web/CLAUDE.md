# dragon-rider-core/src/main/java/org/dragonrider/web

Package `org.dragonrider.web`: configuration shared by web modules (no servlet code here).

- `ApiConfig` - implements `RuneProvider`; host, port, web context, authentication/authorization flags, users, API keys, permissions, log/documentation flags, version; `createUser`, `createApiKey`.
- `ApiConfigBuilder` - fluent builder (`withAuthentication`, `addApiKey`, `addUser`, `host`, `port`, `webContext`, ...).
- `RuneProvider` (interface) - `getDragonRider()`.
- `DragonRiderWebConstants` - HTTP parameter, operation (`enable`, `check`, `grantrole`, ...) and resource (`features`, `groups`, `cache`, ...) names.

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
