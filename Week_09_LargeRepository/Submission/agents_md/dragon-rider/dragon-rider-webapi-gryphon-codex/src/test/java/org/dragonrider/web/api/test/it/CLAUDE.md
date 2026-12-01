# dragon-rider-webapi-gryphon-codex/src/test/java/org/dragonrider/web/api/test/it

Integration tests (`*TestIT`) of the REST resources using Jersey's `JerseyTest` framework. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

## Infrastructure

- `AbstractWebResourceTestIT` - abstract `JerseyTest` base: initialises DRAGONRIDER, sets up the client with custom Jackson serialisation, and offers helpers to get web targets for the DragonRider, RelicVault, Features and Groups resources.
- `SecuredJersey2Application` - test application extending `DragonRiderApiApplicationGryphonCodex`; builds an `ApiConfig` with `ApiConfigBuilder` (authentication and authorization enabled), creates API keys `123` and `456` and users `user` and `admin` with roles.
- `SecuredDRAGONRIDERResourceTestIT` - same base, forces security with an API key and checks the result.

## Tests by resource

- `DRAGONRIDERResource2TestIT` - core `/dragonrider` resource (GET, POST not flipping).
- `FeaturesResource2TestIT` - `/features` read-all.
- `FeatureResource2GetTestIT`, `FeatureResource2PostTestIT` (enable etc.), `FeatureResource2DeleteTestIT` - single feature GET/POST/DELETE incl. not-found cases.
- `FeatureResource2PutCreateTestIT` - PUT creates an absent feature (upsert).
- `FeatureResource2PutUpdateAuth1TestIT` / `...Auth2TestIT` - PUT update adding / removing an authorization (role).
- `FeatureResource2PutUpdateGroup1TestIT` / `...Group2TestIT` - PUT update adding to / changing the group.
- `GroupResourceTestIT`, `GroupsResourceGetTestIT` - group read, not-found, and group listing.
- `RelicVaultResource2TestIT` - the store resource.
