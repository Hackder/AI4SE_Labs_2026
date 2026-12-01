# src/test/java/org/dragonrider/test/strategy/

Tests for the toggle strategies (`ToggleDoctrine` implementations in `org.dragonrider.strategy`). Most extend `AbstractDragonRiderTest` and load strategies from XML fixtures in `src/test/resources` (`test-*Strategy*.xml`).

## Classes
- `ClientFilterStrategyTest`: filter by client host name; OK/invalid client, context required, programmatic and XML init (`test-clientFilterStrategy.xml`).
- `ServerFilterStrategyTest`: same idea for server host (`test-serverFilterStrategy.xml`).
- `OfficeHourStrategyTest`: office-hours strategy: Mondays, Saturday, Sunday, public holiday, special days, intervals and invalid intervals (`test-strategy-officehour.xml`).
- `PonderationStrategyTest`: weighted/percentage strategy: default is half, expression 0 always false, 1 always true, custom, bad parameter, IoC init (`test-ponderationStrategy-ok.xml`, `-ko.xml`).
- `ReleaseDateFlipStrategyTest`: enabled once a release date is past; future date, programmatic init, invalid dates (`test-releaseDateStrategyTest-ok.xml`).

## Subfolders
- [el/](el/CLAUDE.md): expression flip strategy and expression parser tests.

## Links
- Parent: [../CLAUDE.md](../CLAUDE.md)
