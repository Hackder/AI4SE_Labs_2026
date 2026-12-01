# META-INF/tags/CLAUDE.md

Path: `src/main/resources/META-INF/tags/`

Contains `dragon-rider.tld`, the JSP tag library descriptor (short-name `dragon-rider`, uri `http://www.dragon-rider.org/taglibs/dragon-rider`, tlib-version 1.0). It declares two tags, each with a required `featureid` (rtexprvalue) and optional `shareHttpSession`, `var` and `scope` attributes, body-content JSP:
- `enable` - tag class `org.dragon-rider.web.taglib.FeatureTagEnable`: render body when the feature is enabled.
- `disable` - tag class `org.dragon-rider.web.taglib.FeatureTagDisable`: render body when the feature is disabled.

Implementations live in `src/main/java/.../web/taglib` (see [../../../java/CLAUDE.md](../../../java/CLAUDE.md)); tested by `FeatureTagEnableTest` ([../../../../test/CLAUDE.md](../../../../test/CLAUDE.md)). Note the descriptor's tag-class values use the literal package `org.dragon-rider...` while the test imports `org.dragonrider...`, so the names look rewritten inconsistently.

Parent: [../CLAUDE.md](../CLAUDE.md)
