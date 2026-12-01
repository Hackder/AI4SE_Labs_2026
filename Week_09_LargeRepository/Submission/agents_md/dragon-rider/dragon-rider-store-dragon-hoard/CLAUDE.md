# dragon-rider-store-dragon-hoard

Maven module (jar) that stores flip state (features, properties, events) as documents in a **CouchDB-style document database** (default port 5984) through the Ektorp HTTP client. Parent: [../CLAUDE.md](../CLAUDE.md) (Maven parent `org.dragon-rider:dragon-rider-parent`).

## Entry points
- `org.dragonrider.dragonhoard.store.RelicVaultDragonHoard`: feature store.
- `org.dragonrider.dragonhoard.store.PropertyStoreDragonHoard`: property store.
- `org.dragonrider.dragonhoard.store.EventStoreDragonHoard`: event repository.

## Configuration
Build a `DragonHoardConnection` (URL, or db name/host/port/user/password/SSL/max connections/timeout, `createDatabaseIfNotExists`, custom type names), create the matching view (`DragonHoardFeatureView`, `DragonHoardPropertyView`, `DragonHoardEventView`) and pass both to the store constructor. Defaults in `DragonHoardConstants`.

## Extension points
Stores extend core `AbstractRelicVault`, `AbstractPropertyStore`, `AbstractEventRepository`; views extend the Ektorp-style repository support class; documents extend `DragonHoardDocument`.

## Dependencies (pom.xml)
- Sibling: `dragon-rider-core`, `dragon-rider-utils-json` (compile), `dragon-rider-test` (test).
- External: `lightcouch` 0.2.0, `lombok` 1.18.10, `commons-codec` 1.13, `org.ektorp` and `org.ektorp.spring` 1.5.0; test: spring-test, junit, mockito-all, jcl-over-slf4j, logback-classic, testcontainers 1.11.2.

## Subfolders
- [src/](src/CLAUDE.md): main code and tests.
