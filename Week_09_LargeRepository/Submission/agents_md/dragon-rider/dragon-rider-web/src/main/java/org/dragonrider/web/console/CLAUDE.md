# src/main/java/org/dragonrider/web/console

Parent: [web/](../CLAUDE.md)

Small support classes for the Thymeleaf console. No subfolders.

- `CustomMessageResolver`: Thymeleaf `IMessageResolver` loading `dragonrider-messages[_lang].properties` from the classpath, with fallback to the default bundle and a red "not found" marker for missing keys. Near duplicate of the one in [thymeleaf/](../thymeleaf/CLAUDE.md) (this one reads properties without an explicit UTF-8 reader). Lazily-filled plain `HashMap` cache, not synchronized.
- `ImageProvider`: singleton (`getInstance()` is synchronized) that loads `static/img/<name>.<png|jpg|jpeg>` from the classpath, resizes to 130x180, caches the base64 string in a map, and `addImageToContext(WebContext, name, ImageType)` puts it in the template context as the variable `flagFrance` (a data URI). `ImageType` is the nested enum.
