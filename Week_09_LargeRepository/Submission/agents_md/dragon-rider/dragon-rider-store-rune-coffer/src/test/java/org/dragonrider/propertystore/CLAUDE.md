# dragon-rider-store-rune-coffer/src/test/java/org/dragonrider/propertystore

Property store tests. Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `PropertyStoreRuneCofferTest`: standalone JUnit suite of the `PropertyStore` contract: exists, add (simple, log level, date, already exists, null/empty/invalid), read, update, delete, fixed values, `listPropertyNames`, `readAllProperties`, `clear`; expects `IllegalArgumentException`, `PropertyAlreadyExistException`, `PropertyNotFoundException`. Uses an `InMemoryRelicVault` as default store.
- `PropertyStoreRuneCofferTestRICache`: extends core `PropertyStoreTestSupport`; builds `PropertyStoreRuneCoffer` on `RICachingProvider`.
