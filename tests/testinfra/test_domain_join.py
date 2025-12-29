
def test_sssd_config_exists(host, host_roles):
    if "domain_auth" in host_roles:
        sssd = host.file("/etc/sssd/sssd.conf")
        assert sssd.exists
        assert sssd.user == "root"


def test_domain_sudoers_exists(host, host_roles):
    if "domain_auth" in host_roles:
        sudoers = host.file("/etc/sudoers.d/domain-groups")
        assert sudoers.exists
