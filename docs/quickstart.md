# Quickstart

1. Copy `host_vars/_template.yml` to a new host file and edit values.
2. Validate configuration:
   - `scripts/validate-config.py`
3. Run a syntax check:
   - `ansible-playbook --syntax-check playbooks/configure.yml`
4. Run a local config run (example):
   - `ansible-playbook -i inventories/staging/hosts.yml playbooks/configure.yml`

Optional:
- Build an unattended ISO with offline post-install Ansible:
  - `ansible-playbook playbooks/iso_build.yml -e "host_name=web01 os_family=rhel os_version=8.10 source_iso=/isos/rhel.iso output_iso=web01.iso"`
  - If `/tmp` is small, override `iso_output_dir` and `iso_work_dir` to a filesystem with enough space.
- Enable Molecule tests with `RUN_MOLECULE=true` in CI.
- Enable compliance scanning with `RUN_COMPLIANCE=true` in CI.
- Enable report collection with `RUN_COMPLIANCE_REPORT=true` in CI.
