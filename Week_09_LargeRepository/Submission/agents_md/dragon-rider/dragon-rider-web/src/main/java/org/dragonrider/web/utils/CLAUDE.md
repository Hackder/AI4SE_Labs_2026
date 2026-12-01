# src/main/java/org/dragonrider/web/utils

Parent: [web/](../CLAUDE.md)

Static helper classes (private constructors / no state) used by controllers and console rendering. No subfolders.

- `FileUtils`: classpath resource loading. `getResourceAsStream` (private) tries `Class.getResourceAsStream`, then the class loader, then the thread context class loader, and throws `FileNotFoundException` if all fail. Public helpers: `loadFileAsString` (UTF-8, line by line, re-joined with the platform line separator), `loadFileAsStringWithBuffer`, `loadFileAsOutputStream` / `loadFileAsByteArray` (binary, used for fonts and images), `loadAndResizeImage*` (reads with `ImageIO`, rescales to fixed 130x180, optionally base64 via `DatatypeConverter`), and `getFileExtension`. Used by `StaticResourceController` (in-memory caches there) and the embedded renderer.
- `WebUtils`: servlet helpers: `getCookie`, `getSessionId`, `getSessionAttribute` (never creates a session), `setSessionAttribute` (null value removes the attribute). Used by `AbstractController` for the console language (session then cookie).
