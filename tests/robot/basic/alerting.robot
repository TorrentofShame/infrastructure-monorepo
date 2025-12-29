*** Settings ***
Library  OperatingSystem

*** Test Cases ***
Alertmanager Config Present
    File Should Exist    /etc/alertmanager/alertmanager.yml

Prometheus Rules Present
    File Should Exist    /etc/prometheus/rules/alerts.yml
