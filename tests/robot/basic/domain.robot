*** Settings ***
Library  OperatingSystem

*** Test Cases ***
SSSD Config Present
    File Should Exist    /etc/sssd/sssd.conf

Domain Sudoers Present
    File Should Exist    /etc/sudoers.d/domain-groups
