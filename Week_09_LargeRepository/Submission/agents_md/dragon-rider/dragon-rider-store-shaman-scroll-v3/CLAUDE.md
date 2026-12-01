# dragon-rider-store-shaman-scroll-v3

Maven module (jar) that stores flip state (features, properties, events) in **MongoDB**. Parent: [../CLAUDE.md](../CLAUDE.md) (Maven parent `org.dragon-rider:dragon-rider-parent` 1.8.3).

## Entry points
- `org.dragonrider.mongo.store.RelicVaultMongo`: feature store.
- `org.dragonrider.mongo.store.PropertyStoreMongo`: property store.
- `org.dragonrider.mongo.store.EventRepositoryMongo`: event/audit repository.

## Configuration
Constructed with a `MongoClient`, `MongoDatabase` or `MongoCollection<Document>`. Defaults live in `ShamanScrollConstants` (db `dragonrider`, collections `dragonrider_feature`, `dragonrider_property`, `dragonrider_event`). Each store has `createSchema()`. Feature and property stores can also take an XML conf file.

## Extension points
Stores extend core abstractions `AbstractRelicVault`, `AbstractPropertyStore`, `AbstractEventRepository`; the mapper classes implement core `FeatureMapper`, `PropertyMapper`, `EventMapper` for `Document`.

## Dependencies (pom.xml)
- Sibling: `dragon-rider-core` (compile), `dragon-rider-test` (test).
- External: `mongo-java-driver` 3.2.2 (scope provided, so consumers pick the version); test: junit, jcl-over-slf4j, logback-classic, fongo 2.0.6, spring-test.

## Subfolders
- [src/](src/CLAUDE.md): main code (mongo stores and mappers) and tests (Fongo).

Other files: `.gitignore` (ignores `/bin`).
