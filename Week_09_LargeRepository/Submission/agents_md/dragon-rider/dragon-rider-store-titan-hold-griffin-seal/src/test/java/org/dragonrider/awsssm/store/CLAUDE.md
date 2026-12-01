# dragon-rider/dragon-rider-store-titan-hold-griffin-seal/src/test/java/org/dragonrider/awsssm/store

Parent: [../CLAUDE.md](../CLAUDE.md)

Tests for `PropertyStoreTitanHoldGRIFFINSEAL`. No subfolders. Both classes extend `PropertyStoreTestSupport` (from dragon-rider-test), build the store with path `/Dev/dragonrider` (default AWS client, i.e. real SSM access), seed properties `a`=AMER and `b`=12 in `setUp`, and call `clear()` in `tearDown`. **Both classes are annotated `@Ignore`**, so nothing runs by default.

- `PropertyStoreTitanHoldGRIFFINSEALTest` - checks bad path constructors (`"Toto"` and `"/Toto/"` throw `IllegalArgumentException`), overrides `readOKFixed`, `updateOK`, `clear` with String-based expectations, and ignores `updateKOInvalidValue` / `updateOKProperties` (everything is stored as String).
- `PropertyStoreTitanHoldGRIFFINSEALIT` - the same checks plus `loadXML` (loads `dragonrider-properties.xml`, asserts `c` and `d` exist) and `loadXMLNotExist` (missing file throws `IllegalArgumentException`).
