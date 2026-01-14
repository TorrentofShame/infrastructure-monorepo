# Infrastructure Monorepo

This repository provides an Ansible-driven workflow to provision and configure RHEL and SLES systems with equal emphasis. The goal is a single codebase that can build unattended install media, deploy via vSphere or PXE/iPXE, apply configuration roles, and run compliance checks through CI.

## High-Level Workflow

1. Edit YAML config in `host_vars/` or `group_vars/`.
2. Commit and push.
3. GitLab CI validates configs, runs linting/tests, and executes playbooks.
4. Systems are installed/configured, hardened, and verified.

## Repo Layout

- `ansible.cfg` default Ansible settings.
- `inventories/` environment inventories.
- `group_vars/` and `host_vars/` declarative configuration.
- `roles/` reusable roles.
- `playbooks/` orchestration playbooks.
- `scripts/` helper utilities.
- `tests/` Molecule, Robot, and Testinfra examples.
- `docs/` design and usage guides.

## Quickstart

- Copy `host_vars/_template.yml` to `host_vars/<hostname>.yml` and edit.
- Run config validation:
  - `scripts/validate-config.py`
- Run a local syntax check:
  - `ansible-playbook --syntax-check playbooks/configure.yml`

See `docs/quickstart.md` for more detail.

## CI

The GitLab pipeline (`.gitlab-ci.yml`) includes linting, config validation, syntax checks, and optional integration/compliance jobs controlled by variables. See `docs/usage.md` for CI usage.
