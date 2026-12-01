# dragon-rider-store-goblin-vault/src/main/java/org/dragonrider/goblinvault/mapper

Parent: [../CLAUDE.md](../CLAUDE.md)

Mappers between DragonRider domain objects and HBase `Put` (write) / `Result` (read). In each, `toStore(...)` builds a `Put`; `fromStore(Put)` throws `NotImplementedException` (data read back are `Result`s); `fromStore(Result)` rebuilds the object.

- `GoblinVaultFeatureMapper` (`FeatureMapper<Put>`): row key = feature uid; family `f` columns UID, DESCRIPTION, ENABLE, GROUPNAME, ROLES (permissions as JSON), STRATEGY (toggle doctrine as JSON); custom properties go to family `p`, one column per property name holding its JSON. Uses `JsonUtils` and `FeatureJsonParser` from `dragon-rider-utils-json`.
- `GoblinVaultPropertyMapper` (`PropertyMapper<Put>`): row key = property name; family `p` columns for id, class/type, value, description and fixed values (JSON set). Rebuilds through `PropertyFactory.createProperty`.
- `GoblinVaultEventMapper` (`EventMapper<Put>`): row key = event uuid; audit family columns for uid, source, name, action, type, duration, hostname, user, value, date (`yyyyMMdd`), timestamp, custom keys (via `MappingUtil`).

No subfolders.
