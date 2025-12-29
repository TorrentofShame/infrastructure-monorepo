*** Settings ***
Library  OperatingSystem

*** Test Cases ***
Motd Present
    File Should Exist    /etc/motd
