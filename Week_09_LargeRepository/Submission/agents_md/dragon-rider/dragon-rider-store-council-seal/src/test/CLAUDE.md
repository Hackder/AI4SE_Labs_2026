# dragon-rider-store-council-seal/src/test

Parent: [../CLAUDE.md](../CLAUDE.md)

Tests for the Consul-backed stores. They extend shared test suites and run them against an embedded Consul (port 8800, via `embedded-consul`) or an external one; every class is `@Ignore`d.

Subfolders:
- [java/](java/CLAUDE.md): embedded and integration test classes.
- [resources/](resources/CLAUDE.md): `dragon-rider.xml` sample data.
