# dragon-rider-core/src/main/java/org/dragonrider/audit/proxy

Package `org.dragonrider.audit.proxy`: decorators that publish audit events for every mutation/read on a store.

## Classes

- `RelicVaultAuditProxy` - implements `RelicVault`; wraps a target vault, built with `(DragonRider, RelicVault)`, and delegates every call (create, delete, update, enable/disable, group and role operations, createSchema) while emitting events through the DragonRider's publisher.
- `PropertyStoreAuditProxy` - same pattern for `PropertyStore` (create/update/delete/read of properties).

Applied when audit is enabled on `DragonRider` (see `audit()` there). Events go through `EventPublisher` in [../](../CLAUDE.md).

## Subfolders

None.

## Parent

[`../CLAUDE.md`](../CLAUDE.md)
