# Roadmap

This roadmap turns the current gaps into actionable tickets with owners and acceptance criteria. Dates are not assigned; prioritize by phase order.

## Phase A — Tooling & Environments (Stabilize)

### A1. Define artifact layout for PXE/ISO/Packer
- Owner: Platform
- Scope: Document base URL, filesystem layout, and artifact naming in `docs/provisioning.md`.
- Acceptance criteria:
  - Provisioning doc includes authoritative PXE file paths and ISO storage locations.
  - `pxe_install.yml` examples match the documented paths.

### A2. Vault preflight checks
- Owner: Platform
- Scope: Add CI step that fails if `inventories/*/group_vars/*/vault.yml` is unencrypted.
- Acceptance criteria:
  - CI job fails on plaintext vault files.
  - Docs updated with encryption instructions.

### A3. Centralized OS package/service maps
- Owner: Configuration
- Scope: Create shared vars for package/service names per distro for auditd, firewall, node_exporter, rsyslog.
- Acceptance criteria:
  - Roles read from central map instead of inline strings.
  - Works for RHEL 7/8 and SLES 12.

### A4. Storage schema enforcement
- Owner: Platform
- Scope: Extend storage validation rules for LUKS and partition layout per distro.
- Acceptance criteria:
  - Validation fails for LUKS without passphrase.
  - Validation rejects invalid filesystem values.

## Phase B — Compliance Completion

### B1. Waiver governance
- Owner: Security
- Scope: Require `approved_by` and `expires` enforcement; add CI lint for expired waivers.
- Acceptance criteria:
  - CI fails if any waiver expires in the past.
  - Waivers include explicit justification.

### B2. OpenSCAP CI integration
- Owner: Security
- Scope: Add CI job to run OpenSCAP on at least one test host per distro.
- Acceptance criteria:
  - CI produces HTML/XML report artifacts.
  - Job fails on High/Medium findings without waivers.

### B3. Expand hardening controls
- Owner: Security
- Scope: Implement additional STIG controls beyond the initial subset, update mapping.
- Acceptance criteria:
  - `docs/stig-mapping.md` updated with control-to-task links.
  - Unimplemented controls reduced to agreed waivers only.

## Phase C — Real Provisioning (Validate)

### C1. PXE workflow validation
- Owner: Platform
- Scope: Stand up PXE server, validate Kickstart/AutoYaST automation.
- Acceptance criteria:
  - `pxe_install.yml` generates usable configs/answer files.
  - A test host boots and installs unattended.

### C2. Packer build validation (RHEL + SLES)
- Owner: Platform
- Scope: Run packer builds using the HCL template for both distros.
- Acceptance criteria:
  - Image artifacts created for RHEL and SLES.
  - Bootable and configurable via Ansible.

### C3. vSphere deployment validation
- Owner: Platform
- Scope: Create test host config and run `vsphere_deploy.yml` in staging.
- Acceptance criteria:
  - VM provisioned with configured disks and networks.
  - Playbook idempotent on repeat.

## Phase D — Operational Readiness

### D1. Log retention policies
- Owner: Operations
- Scope: Add logrotate config for rsyslog collector and Loki retention policy enforcement.
- Acceptance criteria:
  - Log retention is documented and active.
  - Disk usage remains bounded in tests.

### D2. Alertmanager receivers
- Owner: Operations
- Scope: Configure at least one real receiver (email or webhook).
- Acceptance criteria:
  - Alertmanager config includes a valid receiver.
  - Test alert reaches destination.

### D3. Integration tests on real hosts
- Owner: QA/Operations
- Scope: Run integration tests against staging inventory in CI.
- Acceptance criteria:
  - CI job runs against staging inventory.
  - Fails on service down or missing configs.
