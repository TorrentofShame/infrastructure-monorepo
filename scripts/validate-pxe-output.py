#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path
import sys
import yaml

ROOT = Path(__file__).resolve().parents[1]


def load_yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text()) or {}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="/srv/pxe", help="PXE output directory")
    args = parser.parse_args()

    output_dir = Path(args.output_dir)
    host_vars_dir = ROOT / "host_vars"

    errors = []
    for host_file in host_vars_dir.glob("*.yml"):
        if host_file.name.startswith("_template"):
            continue
        data = load_yaml(host_file)
        deploy_method = data.get("deploy_method")
        os_family = data.get("os_family")
        hostname = data.get("hostname", host_file.stem)

        if deploy_method != "pxe_iso":
            continue

        ipxe_path = output_dir / f"{hostname}.ipxe"
        if not ipxe_path.exists():
            errors.append(f"Missing iPXE config: {ipxe_path}")

        if os_family == "rhel":
            ks_path = output_dir / "ks" / f"{hostname}.cfg"
            if not ks_path.exists():
                errors.append(f"Missing Kickstart: {ks_path}")
        elif os_family == "sles":
            ay_path = output_dir / "autoyast" / f"{hostname}.xml"
            if not ay_path.exists():
                errors.append(f"Missing AutoYaST: {ay_path}")

    if errors:
        print("PXE output validation failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("PXE output validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
