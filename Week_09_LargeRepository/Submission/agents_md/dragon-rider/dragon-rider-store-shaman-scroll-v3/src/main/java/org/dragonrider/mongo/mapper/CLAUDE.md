# dragon-rider-store-shaman-scroll-v3/src/main/java/org/dragonrider/mongo/mapper

Package `org.dragonrider.mongo.mapper`: converts core beans to and from MongoDB `Document`s. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

Key classes:
- `MongoFeatureMapper` (implements `FeatureMapper<Document>`): `toStore(Feature)` and `fromStore(Document)`; rebuilds roles (authorization), flip strategy init params and custom properties (parsed from a JSON string).
- `MongoPropertyMapper` (implements `PropertyMapper<Document>`): `toStore(Property)`, `fromStore(Document)` (handles fixed values list) and a legacy `fromStore(DBObject)` overload.
- `MongoEventMapper` (implements `EventMapper<Document>`): `toStore(Event)` / `fromStore(Document)`, including custom keys map.
- `FeatureDocumentBuilder` / `PropertyDocumentBuilder`: final fluent helpers (`addX` chaining and `getX` single-field documents) producing `Document`s with field names from `ShamanScrollConstants` (e.g. uid, enable, description, strategy, expression, groupname, roles).
- `package-info.java`: package javadoc only.
