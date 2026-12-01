# src/test/java/org/dragonrider/test/audit/

Tests for the audit subsystem (`org.dragonrider.audit`): events, workers, repositories and audit proxies.

## Classes
- `AbstractEventRepositoryTest`: shared suite for event repositories: save events, audit trail, pie/bar charts, hit counts per feature/source/user/host, usage history and search. Subclassed by:
  - `InMemoryEventRepositoryTest` (in-memory repository),
  - `SettlementLedgerTest` (JDBC event repository).
- `SettlementLedgerSchemaTest`, `SettlementLedgerWithSchema`: JDBC audit repository with schema creation and persistence checks.
- `AuditBeanTest`: plain beans: `MutableHitCount`, `EventBuilder`, `EventQueryDefinition`, bar/pie/time-series charts, `EventSeries`.
- `EventWorkerTest`: asynchronous event worker, error on submit and rejected execution.
- `RelicVaultAuditProxyTest` (extends `CoreRelicVaultTestSupport`) and `PropertyStoreAuditProxyTest` (extends `AbstractPropertyStoreJunitTest`): run the standard store contracts through the audit proxies.

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
