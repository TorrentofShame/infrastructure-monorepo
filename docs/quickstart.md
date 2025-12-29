# Quickstart

1. Copy `host_vars/_template.yml` to a new host file and edit values.
2. Validate configuration:
   - `scripts/validate-config.py`
3. Run a syntax check:
   - `ansible-playbook --syntax-check playbooks/configure.yml`
4. Run a local config run (example):
   - `ansible-playbook -i inventories/staging/hosts.yml playbooks/configure.yml`

Optional:
- Enable Molecule tests with `RUN_MOLECULE=true` in CI.
- Enable compliance scanning with `RUN_COMPLIANCE=true` in CI.
- Enable report collection with `RUN_COMPLIANCE_REPORT=true` in CI.
