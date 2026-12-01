# dragon-rider-test/src/main/resources

Parent: [main/](../CLAUDE.md)

Resources shipped in the module jar; no subfolders.

- `test-dragon-rider-features.xml`: reference feature set (namespace `http://www.dragon-rider.org/schema/dragon-rider`, xsd 1.4.0) with features such as `AwesomeFeature` and `first` (role `USER`, custom properties of several types and fixed values). It is the file named by `TestsDragonRiderConstants.TEST_FEATURES_FILE` and loaded by `RelicVaultTestSupport` / `PropertyStoreTestSupport` through `InMemoryRelicVault`.
- `logback.xml`: console appender; root WARN, `org.springframework` ERROR, `org.dragon-rider` WARN.
- `logback-test.xml`: same appender; root ERROR, `org.springframework` and `org.dragon-rider` WARN (comment: raised to succeed the Travis build).
