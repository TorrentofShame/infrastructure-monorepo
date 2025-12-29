# rsyslog_collector

Central rsyslog collector role.

## Variables

- `rsyslog_collector.package`: package name.
- `rsyslog_collector.service`: service name.
- `rsyslog_collector.listen_tcp`: enable TCP listener.
- `rsyslog_collector.listen_port`: TCP port.
- `rsyslog_collector.logrotate.*`: log rotation settings for `/var/log/remote`.
