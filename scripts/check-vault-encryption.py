#!/usr/bin/env python3
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]


def is_encrypted(path: Path) -> bool:
    try:
        first_line = path.read_text().splitlines()[0]
    except Exception:
        return False
    return first_line.startswith("$ANSIBLE_VAULT")


def main() -> int:
    vault_files = list(ROOT.glob("inventories/*/group_vars/*/vault.yml"))
    if not vault_files:
        print("No vault.yml files found.")
        return 0

    failures = []
    for vault_file in vault_files:
        if not is_encrypted(vault_file):
            failures.append(vault_file)

    if failures:
        print("Plaintext vault files detected:")
        for path in failures:
            print(f"- {path}")
        print("Encrypt vault files with: ansible-vault encrypt <path>")
        return 1

    print("All vault.yml files are encrypted.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
