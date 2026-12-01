# src/test/java/org/dragonrider/runeward/test

Grouping package of fixtures and tests for different `@Flip` usages. No files directly here. Parent: [../CLAUDE.md](../CLAUDE.md)

- [context/](context/CLAUDE.md) - flipping driven by a `ToggleContext` and a custom strategy.
- [exception/](exception/CLAUDE.md) - `ApplicationException` used to test exception propagation.
- [goodbye/](goodbye/CLAUDE.md) - goodbye services, including exception-throwing methods.
- [greeting/](greeting/CLAUDE.md) - greeting services (alterBean / alterClazz) and `GreetingServiceTest`.
- [limit/](limit/CLAUDE.md) - ignored invalid-parameter test.
- [noalterbean/](noalterbean/CLAUDE.md) - feature off without alternative returns null.
- [noannotation/](noannotation/CLAUDE.md) - XML-declared beans without component scan.
- [service/](service/CLAUDE.md) - `@Service`/`@Repository` beans with type-level `@Flip`.
- [wholeclass/](wholeclass/CLAUDE.md) - interface-level `@Flip` covering all methods.
