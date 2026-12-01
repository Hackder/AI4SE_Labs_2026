# dragon-rider-store-sorceress-chronicle/src/main/resources

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `ddl-create.-cql.sql`: reference CQL script (comments in the file) creating the `features`, `properties` and `audit` tables (audit grouped per date), with sample audit inserts. It is documentation/manual setup material; the Java code builds its own DDL via `SorceressChronicleQueryBuilder`, and nothing in the sources read loads this file. It uses the keyspace name `dragon-rider`, unlike the code's default `dragonrider`.
