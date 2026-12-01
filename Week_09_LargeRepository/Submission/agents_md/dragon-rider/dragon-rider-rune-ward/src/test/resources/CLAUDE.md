# src/test/resources

Spring XML contexts and a feature/property store used by the tests. Leaf folder. Parent: [../CLAUDE.md](../CLAUDE.md)

- `applicationContext-dragon-rider-rune-ward-test.xml` - component-scans the rune-ward packages and defines a `DragonRider` bean with `autocreate=true`; used by the runeward tests (advisor, greeting, service, wholeclass, noalterbean, cglib).
- `applicationContext-no-annotation.xml` - declares the `DragonRider`, the greeting beans (English/French `*Impl2`) and the `ff.advisor` / `ff.autoproxy` beans explicitly, without component scan; used by `RuneWardWithoutAnnotationTest`.
- `applicationContext-dragon-rider-placeholder.xml` - uses the custom namespace (`dragon-rider` and `property-placeholder` tags) and a `SampleBean` with `@...Property{pInt}` / `@...Feature{AwesomeFeature}` placeholders; used by `PlaceHolderTest`.
- `dragon-rider-test.xml` - DragonRider store file loaded via `fileName`: features plus properties (e.g. `pInt`, `pExo` of type `PropertyExotic`, date, double, boolean, log level).
- `springctx-dragonridertags-1.xml`, `-2.xml`, `-3.xml` - minimal contexts for the `dragon-rider` tag: with `fileName` and `autocreate`; bare id only; with `authManager` referencing bean `refManager`. Used by `DRAGONRIDERBeanPostProcessorTest`.

Note: the XML files use hyphenated names (`org.dragon-rider...`, `dragon-rider:` prefix) and the test classes reference context names without the hyphen (e.g. `applicationContext-dragonrider-runeward-test.xml`); this mismatch exists in the files as read.
