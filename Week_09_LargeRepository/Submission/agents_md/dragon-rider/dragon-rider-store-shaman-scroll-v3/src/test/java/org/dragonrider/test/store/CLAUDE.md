# dragon-rider-store-shaman-scroll-v3/src/test/java/org/dragonrider/test/store

JUnit tests for the Mongo store, run against Fongo (in-memory fake Mongo, `FongoRule`). Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `RelicVaultMongoCollectionCore1Test`: extends core `RelicVaultTestSupport` (shared feature store contract tests) with a Fongo-backed `RelicVaultMongo`; adds an `emptyListAttributes` test reading the raw features collection.
- `PropertyStoreMongoCollectionCore1Test`: extends `PropertyStoreTestSupport` with a Fongo-backed `PropertyStoreMongo`; adds `testInit`.
- `DBObjectBuilderTest`: unit tests of the document builder (`tesDBBuilder`) and `MongoEventMapper` (`testMongoEventMapper`).
