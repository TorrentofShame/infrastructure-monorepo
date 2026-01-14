# domain_auth

Configures hosts to use FreeIPA for authentication and group-based sudo.

## Variables

- `domain_auth.enabled`: run ipa-client-install (default false).
- `domain_auth.domain`: DNS domain.
- `domain_auth.realm`: Kerberos realm.
- `domain_auth.ipa_server`: IPA server hostname.
- `domain_auth.join_user`: IPA join user.
- `domain_auth.join_password`: IPA join password (use vault in real deployments).
- `domain_auth.sudo_groups`: list of groups granted sudo.
