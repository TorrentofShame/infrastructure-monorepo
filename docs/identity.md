# Identity and Domain Join (FreeIPA)

This repo supports a FreeIPA server and client domain join via the `freeipa` and `domain_auth` roles.

## Staging Defaults

- FreeIPA server: `freeipa01.example.local`
- Domain: `example.local`
- Realm: `EXAMPLE.LOCAL`

These values live in `inventories/staging/group_vars/all/vars.yml`.

## Secrets (Vault)

Credentials live in `inventories/staging/group_vars/all/vault.yml`.

Encrypt the file before real use (CI enforces this):

```
ansible-vault encrypt inventories/staging/group_vars/all/vault.yml
```

Required keys:

- `vault_ipa_admin_password`
- `vault_ipa_ds_password`
- `vault_ipa_join_user`
- `vault_ipa_join_password`

## Enabling the Server

In `host_vars/freeipa01.yml`:

- `freeipa.install_enabled: true`
- `freeipa.admin_password` / `freeipa.ds_password` reference vault vars

## Joining Clients

In each client `host_vars/*.yml`:

- `domain_auth.enabled: true`
- `domain_auth.join_user` / `domain_auth.join_password` reference vault vars

## Sudo Group Mapping

- `domain_auth.sudo_groups` controls which FreeIPA groups get sudo rights.
