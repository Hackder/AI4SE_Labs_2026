# dragon-rider-test/src/main/java/org/dragonrider/test/audit

Parent: [test/](../CLAUDE.md)

No subfolders, no package-info.

- `EventRepositoryTestSupport`: abstract JUnit suite for any `EventRepository`. Subclasses implement `initRepository()`. Provides helpers to generate (random) feature-usage `Event`s and populate the repository; tests include saving a single event, saving null (expects `IllegalArgumentException`), audit trail saving and bar-chart computation of feature usage.
