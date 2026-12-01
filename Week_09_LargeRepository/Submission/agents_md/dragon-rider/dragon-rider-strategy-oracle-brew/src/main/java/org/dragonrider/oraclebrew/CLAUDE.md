# dragon-rider-strategy-oracle-brew/src/main/java/org/dragonrider/oraclebrew

Parent: [../CLAUDE.md](../CLAUDE.md)

Package `org.dragonrider.oraclebrew`: a toggle doctrine whose decision is made by Drools rules.

- `DragonRiderOracleBrewToggleDoctrine` (extends core `RevolvingDoctrine`): the strategy. Constructed with a KIE session name (`basename`) or a set of DRL files (`ruleFiles`); stores them in init params (`basename`, `ruleFiles` comma-joined); `init(...)` initializes the service from those params if not yet initialized (throws `IllegalArgumentException` if neither is present). `evaluate(uid, store, ctx)` wraps the inputs in a request and delegates to the service.
- `DragonRiderOracleBrewService`: serializable, synchronized singleton wrapping the Drools session. `initFromBaseName(name)` uses the classpath KIE container and `kmodule.xml`; `initFromRulesFiles(files)` builds a stream-mode session from DRL content with a pseudo clock. `isInitialized()`, `getInstance()` (throws if not initialized), `evaluate(request)` sets global `store`, inserts the request, fires all rules, deletes the fact and returns `request.isToggled()`. Initializing twice throws `IllegalStateException`.
- `DragonRiderOracleBrewRequest`: fact passed to rules: feature name, `RelicVault`, `ToggleContext`, plus `toggled` and `evaluated` flags that rules are expected to modify (default false).
- `package-info.java`: package documentation.

No subfolders.
