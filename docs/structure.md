# Repository Structure

This repository follows Ansible best practices with a clean separation between data and code.

- `inventories/`: per-environment inventory files.
- `group_vars/` and `host_vars/`: declarative config for hosts and groups.
- `roles/`: reusable building blocks (common, hardening, services).
- `playbooks/`: orchestration entry points for deploy/config/install tasks.
- `scripts/`: validation or automation helpers.
- `tests/`: Molecule, Robot Framework, and Testinfra examples.
- `docs/`: project docs and onboarding.

## Adding a Role

1. Create a new role folder under `roles/`.
2. Add `tasks/main.yml`, `defaults/main.yml`, and a `README.md`.
3. Reference the role in `host_vars/<hostname>.yml` under `roles:`.
