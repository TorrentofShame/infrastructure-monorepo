# freeipa

FreeIPA server role for domain services.

## Variables

- `freeipa.install_enabled`: run ipa-server-install (default false).
- `freeipa.domain`: DNS domain.
- `freeipa.realm`: Kerberos realm.
- `freeipa.admin_password`: admin password (use vault in real deployments).
- `freeipa.ds_password`: directory server password.
- `freeipa.hostname`: optional hostname override.
- `freeipa.ip_address`: optional IP override.
- `freeipa.packages`: OS-specific package list.
