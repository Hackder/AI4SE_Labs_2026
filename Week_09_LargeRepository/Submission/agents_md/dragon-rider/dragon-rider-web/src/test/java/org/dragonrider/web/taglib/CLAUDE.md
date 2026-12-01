# src/test/java/org/dragonrider/web/taglib/CLAUDE.md

Path: `src/test/java/org/dragonrider/web/taglib/`

`FeatureTagEnableTest.java` (JUnit 4, Mockito spy, Spring `MockPageContext`) tests `FeatureTagEnable`:
- `it_should_render_feature_using_current_execution_context` - with `shareHttpSession=false`, `doStartTag()` returns `EVAL_BODY_INCLUDE` and `DragonRider.check(feature, currentContext)` is called with the shared current context.
- `it_should_render_feature_using_new_execution_context_because_of_http_session_sharing` - with `shareHttpSession=true`, check is called with a new non-empty `ToggleContext` (containing `LOCALE` = request local name) rather than the current context.

The DragonRider instance is put in the page context under `ConsoleConstants.DRAGONRIDER_SESSIONATTRIBUTE_NAME`. No test exists for `FeatureTagDisable`.

Parent: [../CLAUDE.md](../CLAUDE.md)
