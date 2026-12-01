# src/main/java/org/dragonrider/web/taglib

Parent: [web/](../CLAUDE.md)

JSP tag library to guard page fragments by feature state. No subfolders. Tags are declared in `src/main/resources/META-INF/tags/dragon-rider.tld`.

- `AbstractFeatureTag` (extends `TagSupport`): base class. Attributes: `featureid`, `shareHttpSession`, `var`, `scope` (default page scope). `doStartTag` looks up the `DragonRider` attribute (`DRAGONRIDER`) in any scope, prints a red error message if it is missing or the feature does not exist (unless autocreate is on), otherwise calls `eval`. Returns `EVAL_BODY_INCLUDE` or `SKIP_BODY` and optionally exposes the boolean result in `var`. With `shareHttpSession=true`, a copy of the current `ToggleContext` is enriched with the request parameters (comma-joined values) and a LOCALE entry, evaluated, and the original context is restored in `finally`. Subclasses implement `evalWithExecutionContext`.
- `FeatureTagEnable`: body shown when `dragonrider.check(featureid, ctx)` is true.
- `FeatureTagDisable`: body shown when it is false.
