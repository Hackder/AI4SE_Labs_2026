# dragon-rider-store-shaman-scroll-v3/src/main/java/org/dragonrider/mongo/store

Package `org.dragonrider.mongo.store`: the MongoDB store implementations. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

Key classes (all offer constructors taking a `MongoClient`, `MongoDatabase` or `MongoCollection<Document>`, with optional db/collection names; each has `createSchema()` and a collection getter):
- `RelicVaultMongo` (extends `AbstractRelicVault`): feature store over the features collection. Implements create/read/update/delete, enable/disable, exist, role grant/removal, `readAll`, group operations (`existGroup`, `readAllGroups`, `readGroup`, `enableGroup`, `disableGroup`, `addToGroup`, `removeFromGroup`) and `clear`. Validates null/empty feature id and group name. Constructors with a collection also accept an XML conf file.
- `PropertyStoreMongo` (extends `AbstractPropertyStore`): property store (create/read/update/delete/exist, `readAllProperties`, `listPropertyNames`, `clear`) using `MongoPropertyMapper`.
- `EventRepositoryMongo` (extends `AbstractEventRepository`): event repository. Implements `saveEvent`, `getEventByUUID`, audit trail and feature usage search/purge methods; the hit-count methods (feature, host, user, source) return empty maps.
- `package-info.java`: package javadoc only.
