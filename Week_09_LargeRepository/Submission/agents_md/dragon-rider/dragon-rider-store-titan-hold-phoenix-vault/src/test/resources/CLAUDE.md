# dragon-rider-store-titan-hold-phoenix-vault/src/test/resources

Parent: [../CLAUDE.md](../CLAUDE.md). No subfolders.

- `dragon-rider-phoenix-vault.properties` - sample store configuration: feature table `dragon-rider-features-table` and property table `dragon-rider-properties-table`, both PROVISIONED with RCU 10 and WCU 8, using keys of the form `dragon-rider.store.phoenix-vault.*`. Note the file name and key prefix differ from what `PhoenixVaultConstants` reads (`dragonrider-phoenixvault.properties`, `dragonrider.store.phoenixvault.*`), so as named it is not picked up by `PhoenixVaultClient`.
