# STIG Mapping

This document maps STIG controls to implementation points in the repository.

| Control ID | Description | Role | Task/Reference |
| --- | --- | --- | --- |
| STIG-SSH-ROOTLOGIN | Disable SSH root login | hardening | roles/hardening/tasks/controls/sshd.yml |
| STIG-SSH-EMPTY-PW | Disallow empty SSH passwords | hardening | roles/hardening/tasks/controls/sshd.yml |
| STIG-SSH-AUTH-RETRIES | Limit SSH authentication retries | hardening | roles/hardening/tasks/controls/sshd.yml |
| STIG-SSH-IDLE-TIMEOUT | Enforce SSH idle timeout | hardening | roles/hardening/tasks/controls/sshd.yml |
| STIG-SSH-CLIENTALIVE-COUNT | Enforce SSH client alive count max | hardening | roles/hardening/tasks/controls/sshd.yml |
| STIG-SSH-LOGLEVEL | Enforce SSH log level | hardening | roles/hardening/tasks/controls/sshd.yml |
| STIG-SSH-PORT | Enforce SSH listen port | hardening | roles/hardening/tasks/controls/sshd.yml |
| STIG-SSH-PERMS | Secure sshd_config permissions | hardening | roles/hardening/tasks/controls/sshd_permissions.yml |
| STIG-BANNERS | Configure login banners | hardening | roles/hardening/tasks/controls/banners.yml |
| STIG-SUDO-PTY | Enforce sudo use_pty/logfile | hardening | roles/hardening/tasks/controls/sudo.yml |
| STIG-SUDO-LOGFILE | Enforce sudo logfile | hardening | roles/hardening/tasks/controls/sudo.yml |
| STIG-RSYSLOG-ENABLED | Ensure rsyslog enabled | hardening | roles/hardening/tasks/controls/rsyslog.yml |
| RHEL7-AUDITD-ENABLED | Enable auditd | hardening | roles/hardening/tasks/controls/auditd.yml |
| RHEL8-AUDITD-ENABLED | Enable auditd | hardening | roles/hardening/tasks/controls/auditd.yml |
| SLES12-AUDITD-ENABLED | Enable auditd | hardening | roles/hardening/tasks/controls/auditd.yml |
| RHEL7-PASSWORD-POLICY | Enforce password policy | hardening | roles/hardening/tasks/controls/password_policy.yml |
| RHEL8-PASSWORD-POLICY | Enforce password policy | hardening | roles/hardening/tasks/controls/password_policy.yml |
| SLES12-PASSWORD-POLICY | Enforce password policy | hardening | roles/hardening/tasks/controls/password_policy.yml |
| RHEL7-FW-ENABLED | Enforce firewall configuration | hardening | roles/hardening/tasks/controls/firewall.yml |
| RHEL8-FW-ENABLED | Enforce firewall configuration | hardening | roles/hardening/tasks/controls/firewall.yml |
| SLES12-FW-ENABLED | Enforce firewall configuration | hardening | roles/hardening/tasks/controls/firewall.yml |
| RHEL7-FIPS-ENABLED | Enable FIPS mode | hardening | waived (docs/stig-waivers.yml) |
| RHEL8-FIPS-ENABLED | Enable FIPS mode | hardening | waived (docs/stig-waivers.yml) |
| SLES12-FIPS-ENABLED | Enable FIPS mode | hardening | waived (docs/stig-waivers.yml) |
