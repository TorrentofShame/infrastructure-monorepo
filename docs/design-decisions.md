# Design Decisions

## Distro Neutrality

RHEL and SLES are treated equally in examples and workflows. Shared logic lives in common roles, and OS-specific tasks are gated by variables.

## Declarative Configuration

All host intent is captured in YAML files. The playbooks read from these definitions rather than embedding configuration logic.

## Testing Strategy

- Linting and config validation run on every pipeline.
- Molecule tests enforce idempotence for roles.
- Robot and Testinfra provide higher-level integration checks.
- OpenSCAP can be enabled for compliance verification.

## Deployment Methods

The repository supports vSphere, PXE/iPXE, and iSCSI image workflows. Playbooks are structured so new methods can be added via `deploy_method` values.
