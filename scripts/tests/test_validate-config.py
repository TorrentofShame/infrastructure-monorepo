#!/usr/bin/env python3
"""
pytest suite for validate-config.py
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from typing import List

import pytest

# Import the script as a module without installing it.
SCRIPT_PATH = Path(__file__).parent.parent / "validate-config.py"


def import_script(path: Path):
    """Import a .py file located anywhere on disk as ``validate_config``."""
    spec = importlib.util.spec_from_file_location("validate_config", path)
    module = importlib.util.module_from_spec(spec)  # type: ignore[arg-type]
    assert spec and spec.loader
    spec.loader.exec_module(module)  # type: ignore[assignment]
    return module

validate_config = import_script(SCRIPT_PATH)

### Fixures ###

@pytest.fixure(autouse=True)
def mock_schemas(monkeypatch, tmp_path: Path):
    schemas_dir = tmp_path / "schemas"
    schemas_dir.mkdir()
    base_schema_path = schemas_dir / "base_host_schema.yml"
    base_schema_path.write_text(
            """
            $schema: "http://json-schema.org/draft-07/schema#"
            type: object
            required:
              - hostname
              - os_family
              - depends_on
              - roles
            additionalProperties: true
            properties:
              hostname:
                type: string
              os_family:
                type: string
                enum: [rhel, sles]
              deploy_method:
                type: string
                enum:
                  - pxe_iso
                  - pxe_netboot
                  - iscsi_image
                  - vsphere
              depends_on:
                type: array
                items:
                  type: string
              roles:
                type: array
                items:
                  type: string
            """
    )

    roles_dir = tmp_path / "roles"
    domain_auth_dir = roles_dir / "domain_auth" / "meta"
    domain_auth_dir.mkdir(parents=True)

    (domain_auth_dir / "vars_schema.yml").write_text(
        """
        type: object
        additionalProperties: false
        properties:
            domain_auth:
                type: object
                required: []
                additionalProperties: false
                properties:
                    enabled:
                        type: boolean
            secondary_domain_auth_key:
                type: string
        """
    )

    monkeypatch.setattr(validate_config, "BASE_SCHEMA_PATH", base_schema_path)
    monkeypatch.setattr(validate_config, "ROLES_ROOT", roles_dir)

    return {
        "base_schema": base_schema_path,
        "roles_root": roles_dir
    }
