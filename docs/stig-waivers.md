# STIG Waivers

This file documents the waiver mechanism used by the hardening role. Waivers live in `docs/stig-waivers.yml` and are evaluated by the hardening role during configuration.

## How It Works

- Each waiver is keyed by a control `id` from `roles/hardening/vars/controls.yml`.
- `hosts` can be a list of hostnames or `all` to apply globally.
- `justification`, `approved_by`, and `expires` are required fields for auditability.
- CI and the hardening role enforce required fields and expiration dates.

## Adding a Waiver

1. Add an entry in `docs/stig-waivers.yml` with the control `id`.
2. Specify the affected `hosts` (list or `all`).
3. Provide a clear `justification`, approver, and expiration date.
4. Re-run the hardening role and review `/var/lib/infra/stig-report.yml` on targets.

## OpenSCAP Waivers

OpenSCAP scan waivers are tracked separately in `docs/openscap-waivers.yml` using the same fields.

## Removing a Waiver

- Delete the entry or narrow the `hosts` list.
- Ensure the control is implemented or otherwise remediated.
