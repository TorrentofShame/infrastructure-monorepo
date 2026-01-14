# Troubleshooting

## Common Issues

- **Validation failures**: Run `scripts/validate-config.py` locally to see missing keys.
- **Role failures**: Confirm host vars contain required role-specific settings.
- **Pipeline failures**: Inspect job logs to see which lint/test stage failed.

## Where to Look

- Ansible output in CI job logs.
- `tests/` reports for Robot or Testinfra.
- `/tmp/iso-output` and `/tmp/image-output` for build artifacts when running locally.
