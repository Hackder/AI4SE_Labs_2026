# dragon-rider-webapi-gryphon-codex/src/main/java/org/dragonrider/web/api/utils

Package `org.dragonrider.web.api.utils`. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `ClientHttpUtils` - static helper (private constructor) for Jersey clients: `buildJerseyClient()` (registers `JacksonJsonProvider` and `DragonRiderJacksonMapper`), `createRequest(webTarget, auth, mediaType)` (adds the Authorization header when non-empty), `invokeGetMethod`, `invokeDeleteMethod`, `invokePostMethod` (empty text entity), `buildAuthorization4ApiKey(apiKey)` (`PARAM_AUTHKEY=<key>`) and `buildAuthorization4UserName(user, password)` (Basic base64). Used by the stores in [../../jersey2/store/](../../jersey2/store/CLAUDE.md).
