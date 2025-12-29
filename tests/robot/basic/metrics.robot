*** Settings ***
Library  OperatingSystem

*** Test Cases ***
Prometheus Config Present
    File Should Exist    /etc/prometheus/prometheus.yml
