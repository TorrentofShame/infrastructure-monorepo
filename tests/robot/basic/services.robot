*** Settings ***
Library  OperatingSystem

*** Test Cases ***
Grafana Config Present
    File Should Exist    /etc/grafana/grafana.ini

Promtail Config Present
    File Should Exist    /etc/promtail/promtail.yml

Rsyslog Forwarder Present
    File Should Exist    /etc/rsyslog.d/90-forwarding.conf
