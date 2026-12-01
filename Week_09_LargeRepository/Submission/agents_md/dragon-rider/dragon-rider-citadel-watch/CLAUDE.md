# dragon-rider/dragon-rider-citadel-watch

Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose
Maven module `org.dragon-rider:dragon-rider-citadel-watch` (jar, parent `dragon-rider-parent` 1.8.3). Per the pom and README it provides a ready-to-expose JMX MBean on top of DragonRider to list feature states, enable/disable features and manage feature roles.

## Entry points
- `org.dragonrider.citadelwatch.DRAGONRIDERMBean` - the main MBean (ObjectName `org.dragonrider.citadelwatch:type=DRAGONRIDER`).
- `RelicVaultMBeanSpring` - partial `RelicVault` MBean (only enable/disable/exist/create/read delegate).
- `client/` classes are empty placeholders.

## Configuration
Spring wiring: either define a Spring `MBeanExporter` with annotation metadata assembler and naming strategy plus `<context:component-scan>` of the package, or just component-scan if an exporter already exists (README shows both XML snippets, though with older package names; a working example is in test resources). A `DragonRider` bean must be available for autowiring. `license.licenseResolver` points at `${project.baseUri}/../src/license`.

## Extension points
Add `@ManagedOperation`/`@ManagedAttribute` methods to the MBean classes; flesh out the stub `RelicVaultMBeanSpring` and the `client` classes.

## Sibling dependencies (pom)
`dragon-rider-core`; spring-context; test: junit, `dragon-rider-test` (`AssertDragonRider`), jcl-over-slf4j, logback-classic, spring-test.

## Contents
`README.md` (usage, operations and Spring XML setup), `pom.xml`.

## Subfolders
- [src/](src/CLAUDE.md) - main (MBeans) and test (JMX tests, fixtures).
