#!/usr/bin/env python3
import argparse
from pathlib import Path
import sys
import yaml

REQUIRED_KEYS = {"hostname", "os_family", "os_version", "deploy_method"}
VALID_DEPLOY_METHODS = {"vsphere", "pxe_iso", "pxe_netboot", "iscsi_image"}
VALID_OS = {"rhel", "sles"}
DEFAULT_VALID_FS = {"xfs", "ext4", "swap"}
VALID_FS_BY_OS = {
    "rhel7": {"xfs", "ext4", "swap"},
    "rhel8": {"xfs", "ext4", "swap"},
    "sles12": {"xfs", "ext4", "swap", "btrfs"},
}
REQUIRED_MOUNTS_BY_OS = {
    "rhel7": {"/", "swap"},
    "rhel8": {"/", "swap"},
    "sles12": {"/", "swap"},
}


def load_yaml(path: Path):
    try:
        return yaml.safe_load(path.read_text()) or {}
    except Exception as exc:
        raise ValueError(f"Failed to parse {path}: {exc}")


def validate_host(path: Path) -> list[str]:
    data = load_yaml(path)
    errors = []
    missing = REQUIRED_KEYS - set(data)
    if missing:
        errors.append(f"{path}: missing keys: {', '.join(sorted(missing))}")
    os_family = data.get("os_family")
    if os_family and os_family not in VALID_OS:
        errors.append(f"{path}: os_family must be one of {sorted(VALID_OS)}")
    deploy_method = data.get("deploy_method")
    if deploy_method and deploy_method not in VALID_DEPLOY_METHODS:
        errors.append(
            f"{path}: deploy_method must be one of {sorted(VALID_DEPLOY_METHODS)}"
        )

    if deploy_method == "vsphere":
        vsphere_cfg = data.get("vsphere", {})
        if not isinstance(vsphere_cfg, dict):
            errors.append(f"{path}: vsphere must be a mapping for vsphere deploy_method")
        elif "template" not in vsphere_cfg and "guest_id" not in vsphere_cfg:
            errors.append(f"{path}: vsphere.template or vsphere.guest_id is required")

    if deploy_method in {"pxe_iso", "pxe_netboot"}:
        pxe_cfg = data.get("pxe", {})
        if not isinstance(pxe_cfg, dict):
            errors.append(f"{path}: pxe must be a mapping for PXE deploy_method")
        elif deploy_method == "pxe_iso" and "iso_name" not in pxe_cfg:
            errors.append(f"{path}: pxe.iso_name is required for pxe_iso")

    os_family = data.get("os_family")
    os_version = data.get("os_version")
    if os_family == "rhel" and isinstance(os_version, str) and os_version.startswith("7"):
        os_key = "rhel7"
    elif os_family == "rhel" and isinstance(os_version, str) and os_version.startswith("8"):
        os_key = "rhel8"
    elif os_family == "sles":
        os_key = "sles12"
    else:
        os_key = "default"

    valid_fs = VALID_FS_BY_OS.get(os_key, DEFAULT_VALID_FS)
    required_mounts = REQUIRED_MOUNTS_BY_OS.get(os_key, {"/"})

    storage_cfg = data.get("storage")
    if storage_cfg is not None:
        if not isinstance(storage_cfg, dict):
            errors.append(f"{path}: storage must be a mapping")
        else:
            mounts_seen = set()
            disks = storage_cfg.get("disks", [])
            if disks and not isinstance(disks, list):
                errors.append(f"{path}: storage.disks must be a list")
            elif isinstance(disks, list):
                for disk in disks:
                    if not isinstance(disk, dict):
                        errors.append(f"{path}: storage.disks entries must be mappings")
                        continue
                    if "device" not in disk:
                        errors.append(f"{path}: storage.disks.device is required")
                    parts = disk.get("partitions", [])
                    if parts and not isinstance(parts, list):
                        errors.append(f"{path}: storage.disks.partitions must be a list")
                        continue
                    for part in parts:
                        if not isinstance(part, dict):
                            errors.append(f"{path}: storage.partitions entries must be mappings")
                            continue
                        if "mount" not in part:
                            errors.append(f"{path}: storage.partitions.mount is required")
                        if "fs" not in part:
                            errors.append(f"{path}: storage.partitions.fs is required")
                        elif part.get("fs") not in valid_fs:
                            errors.append(f"{path}: storage.partitions.fs must be one of {sorted(valid_fs)} for {os_key}")
                        if "size_gb" not in part:
                            errors.append(f"{path}: storage.partitions.size_gb is required")
                        elif not isinstance(part.get("size_gb"), int):
                            errors.append(f"{path}: storage.partitions.size_gb must be an integer")
                        if part.get("mount") == "swap" and part.get("fs") != "swap":
                            errors.append(f"{path}: swap mount must use fs=swap")
                        if "mount" in part:
                            if part["mount"] in mounts_seen:
                                errors.append(f"{path}: duplicate mount point {part['mount']}")
                            mounts_seen.add(part["mount"])
            if required_mounts:
                missing_mounts = required_mounts - mounts_seen
                if missing_mounts:
                    errors.append(
                        f"{path}: storage.partitions must include mounts {sorted(missing_mounts)} for {os_key}"
                    )
            if storage_cfg.get("luks_enabled") and not storage_cfg.get("luks_passphrase"):
                errors.append(f"{path}: storage.luks_passphrase is required when luks_enabled is true")
    depends_on = data.get("depends_on", [])
    if depends_on and not isinstance(depends_on, list):
        errors.append(f"{path}: depends_on must be a list of hostnames")
    elif isinstance(depends_on, list):
        for dep in depends_on:
            if not isinstance(dep, str):
                errors.append(f"{path}: depends_on must contain only strings")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--host-vars",
        default="host_vars",
        help="Directory containing host var files",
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

    # build dependency graph for cycle detection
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
                errors.append(f\"{path}: depends_on references unknown host '{dep}'\")

    # detect cycles
    temp = set()
    perm = set()

    def visit(node, stack):
        if node in perm:
            return
        if node in temp:
            cycle = " -> ".join(stack + [node])
            errors.append(f\"dependency cycle detected: {cycle}\")
            return
        temp.add(node)
        for dep in graph.get(node, []):
            if dep in graph:
                visit(dep, stack + [node])
        temp.remove(node)
        perm.add(node)

    for node in graph:
        visit(node, [])

    if errors:
        print("Configuration validation failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("Configuration validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
