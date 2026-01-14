import os


def test_motd_exists(host):
    motd = host.file("/etc/motd")
    assert motd.exists
    assert motd.user == "root"
