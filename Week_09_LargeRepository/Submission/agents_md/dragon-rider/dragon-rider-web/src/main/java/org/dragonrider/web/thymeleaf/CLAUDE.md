# src/main/java/org/dragonrider/web/thymeleaf

Parent: [web/](../CLAUDE.md)

Thymeleaf 3 extensions for the console templates. No subfolders.

- `CustomMessageResolver` (`IMessageResolver`): resolves i18n keys from `dragonrider-messages.properties` and `dragonrider-messages_<lang>.properties` on the classpath (read as UTF-8). Per-language `Properties` are lazily loaded into a plain `HashMap` (not thread-safe; a missing language file is remembered as null and falls back to the default bundle). Missing key renders a red "not found" span; arguments are applied with `MessageFormat`. `initialize()` loads the default bundle. Registered in `DragonRiderServlet.initializeTemplateEngine()`. Note an almost identical class exists in [console/](../console/CLAUDE.md).
- `DRAGONRIDERDialect`: empty `AbstractDialect` subclass that only takes a dialect name; it registers no processors itself.
- `DragonRiderEnableAttrProcessor` / `DragonRiderDisableAttrProcessor`: conditional-visibility processors (extend `AbstractStandardConditionalVisibilityTagProcessor`) that show an element when the feature named by the attribute value is enabled / disabled. Their constructors are protected and they build a fresh `new DragonRider()` rather than looking up the shared instance (the lookup is commented out), so they look unfinished.
