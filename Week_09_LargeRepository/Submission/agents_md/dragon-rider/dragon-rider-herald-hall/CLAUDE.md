# dragon-rider/dragon-rider-herald-hall

Parent: [../CLAUDE.md](../CLAUDE.md)

## Purpose
Maven module `org.dragon-rider:dragon-rider-herald-hall` (parent `dragon-rider-parent` 1.8.3): "HeraldHall", an interactive, ANSI-coloured command line interface for DragonRider (README: meant for reaching systems over SSH; planned as a fat jar or batch, with credentials). Lets you connect to a configured environment, list/enable/disable features and groups, grant/revoke roles, toggle audit and update properties.

## Entry points
- `org.dragonrider.heraldhall.MainHeraldHall` (`main`) - REPL loop; README says try it with `mvn clean compile exec:java`, then `connect dev -u admin -p admin`. The pom's `exec-maven-plugin` (1.4.0, in pluginManagement) adds `src/test/resources` to the classpath.
- `DragonRiderHeraldHallProcessor` - the command interpreter used by main and tests.

## Configuration
Environments are Spring beans of type `DragonRider` in a classpath XML named `dragonrider-heraldhall-config.xml` (hardcoded in `MainHeraldHall`); an optional `AUTHORIZED_USERS` map enables login. Sample config is in test resources. `license.licenseResolver` points at `${project.baseUri}/../src/license`.

## Extension points
Add new commands in `DragonRiderHeraldHallProcessor` plus options in `DragonRiderHeraldHallOptions` and display in `DragonRiderHeraldHallDisplay`; add environments by declaring more `DragonRider` beans using any store (add store module jars to the classpath).

## Sibling dependencies (pom)
`dragon-rider-rune-ward`, `dragon-rider-store-rune-coffer`; external: jansi 1.11, commons-cli, commons-lang, jcl-over-slf4j, logback-classic, junit (test).

## Contents
`README.md` (usage and screenshot link), `pom.xml`.

## Subfolders
- [src/](src/CLAUDE.md) - license, main (CLI classes) and test (tests, fixtures).
