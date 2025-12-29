*** Settings ***
Library  OperatingSystem

*** Test Cases ***
Loki Config Present
    File Should Exist    /etc/loki/loki.yml

Grafana Datasource Provisioned
    File Should Exist    /etc/grafana/provisioning/datasources/datasources.yml

Grafana Dashboards Provisioned
    File Should Exist    /etc/grafana/provisioning/dashboards/dashboards.yml
