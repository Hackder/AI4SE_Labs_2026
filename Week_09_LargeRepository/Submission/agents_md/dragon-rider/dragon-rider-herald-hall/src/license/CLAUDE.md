# dragon-rider/dragon-rider-herald-hall/src/license

Parent: [../CLAUDE.md](../CLAUDE.md)

Module-local license plugin inputs. No subfolders. (The module's pom sets `license.licenseResolver` to `${project.baseUri}/../src/license`, i.e. the repository-level folder, so these local files may not be what the build resolves; not verified.)

- `header.ftl` - FreeMarker header template: a single line `${file.name} (${projectName}) by Cedrick LUNVEN`.
- `licenses.properties` - empty file.
