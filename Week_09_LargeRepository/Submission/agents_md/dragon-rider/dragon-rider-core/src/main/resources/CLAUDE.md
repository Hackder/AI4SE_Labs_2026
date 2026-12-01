# src/main/resources/

Resources packaged in the core jar.

## XSD (namespace `http://www.dragon-rider.org/schema/dragon-rider`)
- `dragon-rider-1.2.0.xsd`, `-1.3.0.xsd`: older schemas (root `features`).
- `dragon-rider-1.4.0.xsd`, `dragon-rider-1.5.xsd`, `dragon-rider-1.6.xsd`: later versions with a `dragon-rider` root element containing `features` (and properties). Used to validate XML configuration files read by `org.dragonrider.conf.XmlParser`; test fixtures reference 1.4.0.

## SQL
- `schema-ddl.sql`: DDL for the JDBC stores: `DRAGONRIDER_FEATURES`, `DRAGONRIDER_ROLES`, `DRAGONRIDER_CUSTOM_PROPERTIES`, `DRAGONRIDER_PROPERTIES`, `DRAGONRIDER_AUDIT`.
- `schema-drop.sql`: drops those tables.
- `schema-ddl-db2.sql`: DB2 variant with tables under the `CONFIGURATION` schema (`FEATURES`, `PROPERTIES`, `CUSTOM_PROPERTIES`, `ROLES`, `AUDIT`).

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
