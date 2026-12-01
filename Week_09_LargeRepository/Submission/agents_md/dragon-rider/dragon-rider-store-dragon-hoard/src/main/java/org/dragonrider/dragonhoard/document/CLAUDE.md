# dragon-rider-store-dragon-hoard/src/main/java/org/dragonrider/dragonhoard/document

Document beans persisted in the CouchDB-style database (extend `org.ektorp.support.DragonHoardDocument`). Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `DragonHoardFeature`: `type` plus `feature` (the feature serialised as a String).
- `DragonHoardProperty`: `type` plus `property` (the property serialised as a String).
- `DragonHoardEvent`: `type` plus `event` (the event serialised as a String).

The `type` value discriminates documents; it matches the defaults in `DragonHoardConstants` and the view map functions.
