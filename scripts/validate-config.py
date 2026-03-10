#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
from typing import List, Dict, Set, FrozenSet
from jsonschema import Draft7Validator, ValidationError
import sys
import yaml

_KEY_TO_ROLE_CACHE: Dict[str, str] | None = None

def _build_key_to_role_map() -> Dict[str, str]:
    global _KEY_TO_ROLE_CACHE

    if _KEY_TO_ROLE_CACHE is not None:
        return _KEY_TO_ROLE_CACHE

    mapping: Dict[str, str] = {}

    for role_dir in ROLES_ROOT.iterdir():
        if not role_dir.is_dir():
            continue

        candidate = role_dir / "meta" / "vars_schema.yml"
        if not candidate.is_file():
            continue

        with candidate.open() as f:
            fragment = yaml.safe_load(f) or {}

        props = fragment.get("properties", {})
        if not isinstance(props, dict):
            continue

        for key in props.keys():
            mapping.setdefault(key, role_dir.name)

    _KEY_TO_ROLE_CACHE = mapping
    return mapping

BASE_SCHEMA_PATH = Path(__file__).parent / "schemas" / "base_host_schema.yml"
_BASE_SCHEMA_CACHE: dict | None = None

def _load_base_schema() -> dict:
    global _BASE_SCHEMA_CACHE
    if _BASE_SCHEMA_CACHE is not None:
        return _BASE_SCHEMA_CACHE

    if not BASE_SCHEMA_PATH.is_file():
        raise FileNotFoundError(f"Base host schema not found at {BASE_SCHEMA_PATH}")

    with BASE_SCHEMA_PATH.open() as f:
        data = yaml.safe_load(f) or {}
    if not isinstance(data, dict):
        raise ValueError(f"The schema file {BASE_SCHEMA_PATH} does not contain a mapping")
    _BASE_SCHEMA_CACHE = data
    return data

ROLES_ROOT = Path(__file__).parent.parent / "roles"
_ROLE_SCHEMA_CACHE: Dict[str, dict] = {}

def _load_role_schema(role: str, roles_root: Path) -> dict:
    if role in _ROLE_SCHEMA_CACHE:
        return _ROLE_SCHEMA_CACHE[role]

    candidate = roles_root / role / "meta" / "vars_schema.yml"

    if not candidate.is_file():
        _ROLE_SCHEMA_CACHE[role] = {}
        return {}

    with candidate.open() as f:
        fragment = yaml.safe_load(f) or {}

    if not isinstance(fragment, dict):
        raise ValueError(f"Invalid schema fragment in {candidate}")

    _ROLE_SCHEMA_CACHE[role] = fragment
    return fragment

def merge_schemas(base: dict, fragments: list[dict]) -> dict:
    merged = dict(base)
    merged_props = dict(merged.get("properties", {}))

    merged_required = set(merged.get("required", []))

    for frag in fragments:
        if isinstance(frag.get("required"), list):
            merged_required.update(frag["required"])

        frag_props = frag.get("properties", {})
        if isinstance(frag_props, dict):
            merged_props.update(frag_props)

    merged["properties"] = merged_props
    if merged_required:
        merged["required"] = sorted(merged_required)

    return merged

_VALIDATOR_CACHE: Dict[FrozenSet[str], Draft7Validator] = {}

def _validator_for_roles(role_names, List[str], roles_root: Path) -> Draft7Validator:
    role_set = frozenset(role_names)

    if role_set in _VALIDATOR_CACHE:
        return _VALIDATOR_CACHE[role_set]

    fragments = [_load_role_schema(r, roles_root) for r in role_set]
    combined_schema = merge_schemas(_load_base_schema(), fragments)

    validator = Draft7Validator(combined_schema)
    _VALIDATOR_CACHE[role_set] = validator
    return validator

def validate_host(path: Path) -> List[str]:
    try:
        data = yaml.safe_load(path.read_text()) or {}
    except Exception as e:
        return [f"{path}: failed to parse YAML - {e}"]

    role_names: List[str] = data.get("roles", [])
    validator = _validator_for_roles(role_names, ROLES_ROOT)

    errors: List[str] = []
    for err in sorted(validator.iter_errors(data), key=lambda e: e.path):
        location = ".".join(str(p) for p in err.absolute_path)
        if location:
            msg = f"{path}: {location}: {err.message}"
        else:
            msg = f"{path}: {err.message}"
        errors.append(msg)

    key_to_role = _build_key_to_role_map()

    declared_roles: Set[str] = set(role_names)

    base_schema = _load_base_schema()
    base_props = base_schema.get("properties", {})
    if not isinstance(base_props, dict):
        raise ValueError(f"Invalid `properties` in {BASE_SCHEMA_PATH}")
    base_top_keys = base_props.keys()

    for top_key in data.keys():
        if top_key in base_top_keys:
            continue

    owning_role = key_to_role.get(top_key)
    if owning_role is None:
        continue

    if owning_role not in declared_roles:
        errors.append(
            f"{path}: top-level key '{top_key}' belongs to role "
            f"'{owning_role}' but that role is not listed in the host's "
            f"`roles:` array"
        )

    return errors

def load_yaml(path: Path):
    try:
        return yaml.safe_load(path.read_text()) or {}
    except Exception as e:
        raise ValueError(f"Failed to parse {path}: {e}")

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--host-vars",
        default="host_vars",
        help="Directory containing host var files"
    )
    args = parser.parse_args()

    host_vars_path = Path(args.host_vars)
    if not host_vars_path.exists():
        print(f"Missing host vars directory: {host_vars_path}", file=sys.stderr)
        return 1

    errors = []
    host_names = {p.stem for p in host_vars_path.glob("*.yml") if not p.name.startswith("_template")}
    for path in host_vars_path.glob("*.yml"):
        if path.name.startswith("_template"):
            continue
        errors.extend(validate_host(path))

    graph = {}
    for path in host_vars_path.glob("*.yml"):
        if path.name.startswith("_template"):
            continue
        data = load_yaml(path)
        graph[path.stem] = data.get("depends_on", []) or []

    for path in host_vars_path.glob("*.yml"):
        if path.name.startswith("_template"):
            continue
        data = load_yaml(path)
        for dep in data.get("depends_on", []):
            if dep not in host_names:
                errors.append(f"{path}: depends_on references unknown host '{dep}'")

    tmp: set[str] = set()
    perm: set[str] = set()

    def visit(node: str, stack: list[str]) -> None:
        if node in perm:
            return
        if node in tmp:
            cycle = " -> ".join(stack + [node])
            errors.append(f"dependency cycle detected: {cycle}")
            return

        tmp.add(node)
        for dep in graph.get(node, []):
            visit(dep, stack + [node])
        tmp.remove(node)
        perm.add(node)

    for node in graph:
        visit(node, [])

    if errors:
        print("Configuration validation failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("Configuration validation passed")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
