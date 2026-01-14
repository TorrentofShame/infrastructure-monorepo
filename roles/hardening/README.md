# hardening

Security hardening and STIG-aligned configuration for RHEL 7, RHEL 8 v2r5, and SLES 12 v3r3.

## Variables

- `apply_stig`: enable hardening (default: false).
- `hardening.enabled`: enable the framework.
- `hardening.controls_file`: controls catalog.
- `hardening.waivers_file`: waivers registry.
- `hardening.report_path`: report output file.
- `hardening.fail_on_unimplemented`: fail when unimplemented controls exist.
- `hardening.ssh`: SSH settings (root login, timeouts, log level).
- `hardening.banners`: login banners.
- `hardening.sudo`: sudo use_pty and logfile.

## Notes

- Controls are defined in `roles/hardening/vars/controls.yml`.
- Waivers are defined in `docs/stig-waivers.yml`.
- The report is written to `/var/lib/infra/stig-report.yml` by default.
