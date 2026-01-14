# Phase 5: Production Readiness

## Dependency Orchestration

- Dependencies are declared per host in `depends_on`.
- `scripts/validate-config.py` now detects dependency cycles.
- `playbooks/configure.yml` waits for dependency markers and logs resolution.

## Compliance Reporting

- Hardening writes a report to `/var/lib/infra/stig-report.yml`.
- Use `playbooks/compliance_report.yml` to collect reports from hosts.
- CI job `compliance-report` uploads reports when `RUN_COMPLIANCE_REPORT=true`.

## Operational Docs

- Identity: `docs/identity.md`
- Provisioning: `docs/provisioning.md`
- Observability: `docs/observability.md`
- Waivers: `docs/stig-waivers.md`
