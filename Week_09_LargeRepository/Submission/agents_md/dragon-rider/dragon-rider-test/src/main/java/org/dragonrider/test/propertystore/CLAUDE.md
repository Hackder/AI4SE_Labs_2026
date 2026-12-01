# dragon-rider-test/src/main/java/org/dragonrider/test/propertystore

Parent: [test/](../CLAUDE.md)

No subfolders.

- `PropertyStoreTestSupport`: abstract JUnit suite for any `PropertyStore`. Subclasses implement `initPropertyStore()`; it provides a `DragonRider` and an `InMemoryRelicVault` default store, and groups tests by exist, create, read, update and delete (e.g. `existKONull`, `addPropertyOKsimple`, `readOKFixed`, `updateOK`, `deleteOK`), with null/empty arguments expecting `IllegalArgumentException`.
- `package-info.java`: package doc ("SuperClasses to test property stores").
