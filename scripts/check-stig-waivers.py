#!/usr/bin/env python3
from __future__ import annotations

from datetime import date, datetime
from pathlib import Path
import sys
import yaml

WAIVERS_PATH = Path(__file__).resolve().parents[1] / "docs" / "stig-waivers.yml"


def _parse_date(value: str) -> date | None:
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except Exception:
        return None


def main() -> int:
    if not WAIVERS_PATH.exists():
        print(f"Missing waivers file: {WAIVERS_PATH}")
        return 1

    data = yaml.safe_load(WAIVERS_PATH.read_text()) or {}
    waivers = data.get("waivers", [])
    if not isinstance(waivers, list):
        print("Invalid waivers format: expected 'waivers' list")
        return 1

    today = date.today()
    errors = []

    for waiver in waivers:
        if not isinstance(waiver, dict):
            errors.append("Waiver entries must be mappings")
            continue
        waiver_id = waiver.get("id", "<missing id>")
        justification = waiver.get("justification")
        approved_by = waiver.get("approved_by")
        expires = waiver.get("expires")

        if not justification:
            errors.append(f"{waiver_id}: missing justification")
        if not approved_by:
            errors.append(f"{waiver_id}: missing approved_by")
        if not expires:
            errors.append(f"{waiver_id}: missing expires")
            continue

        expires_date = _parse_date(str(expires))
        if not expires_date:
            errors.append(f"{waiver_id}: expires must be YYYY-MM-DD")
            continue

        if expires_date < today:
            errors.append(f"{waiver_id}: expired on {expires_date.isoformat()}")

    if errors:
        print("STIG waiver validation failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print("STIG waiver validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
