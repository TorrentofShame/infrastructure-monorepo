# ldap_server

Example LDAP server role. Keeps defaults generic to support RHEL and SLES.

## Variables

- `ldap_server.enabled`: enable or disable the role.
- `ldap_server.service_name`: service name (varies by distro).
- `ldap_server.base_dn`: base DN for directory.
