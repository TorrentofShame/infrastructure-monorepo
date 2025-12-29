#!/usr/bin/env python3
from __future__ import annotations

import argparse
from datetime import date, datetime
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
import yaml


def parse_date(value: str) -> date | None:
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except Exception:
        return None


def load_waivers(path: Path) -> dict[str, list[dict]]:
    if not path.exists():
        return {}
    data = yaml.safe_load(path.read_text()) or {}
    waivers = data.get("waivers", [])
    if not isinstance(waivers, list):
        return {}

    today = date.today()
    valid = {}
    for waiver in waivers:
        if not isinstance(waiver, dict):
            continue
        waiver_id = waiver.get("id")
        if not waiver_id:
            continue
        approved_by = waiver.get("approved_by")
        justification = waiver.get("justification")
        expires = waiver.get("expires")
        expires_date = parse_date(str(expires)) if expires else None
        if not (approved_by and justification and expires_date and expires_date >= today):
            continue
        valid.setdefault(waiver_id, []).append(waiver)
    return valid


def waiver_applies(waiver_entries: list[dict], hostname: str) -> bool:
    for waiver in waiver_entries:
        hosts = waiver.get("hosts")
        if hosts is None:
            return True
        if isinstance(hosts, list):
            if "all" in hosts or hostname in hosts:
                return True
        if isinstance(hosts, str) and hosts == "all":
            return True
    return False


def extract_failures(results_xml: Path) -> list[tuple[str, str]]:
    try:
        root = ET.parse(results_xml).getroot()
    except Exception as exc:
        return [("<parse-error>", f"parse error: {exc}")]

    failures: list[tuple[str, str]] = []
    for rule_result in root.findall(".//{*}rule-result"):
        result = rule_result.findtext("{*}result", default="").lower()
        if result in {"pass", "notapplicable", "notchecked", "notselected", "informational"}:
            continue
        severity = (rule_result.get("severity") or rule_result.findtext("{*}severity") or "unknown").lower()
        if severity not in {"high", "medium"}:
            continue
        rule_id = rule_result.get("idref") or rule_result.get("id") or "<unknown>"
        failures.append((rule_id, severity))
    return failures


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("reports_dir", help="Directory containing fetched OpenSCAP reports")
    parser.add_argument(
        "--waivers",
        default="docs/openscap-waivers.yml",
        help="Path to OpenSCAP waivers file",
    )
    args = parser.parse_args()

    reports_dir = Path(args.reports_dir)
    waivers = load_waivers(Path(args.waivers))

    if not reports_dir.exists():
        print(f"Reports directory not found: {reports_dir}")
        return 1

    failures = []
    for results_xml in reports_dir.glob("**/results.xml"):
        hostname = results_xml.parent.name
        for rule_id, severity in extract_failures(results_xml):
            waiver_entries = waivers.get(rule_id, [])
            if waiver_entries and waiver_applies(waiver_entries, hostname):
                continue
            failures.append((hostname, rule_id, severity))

    if failures:
        print("OpenSCAP findings without waivers:")
        for hostname, rule_id, severity in failures:
            print(f"- {hostname}: {rule_id} ({severity})")
        return 2

    print("OpenSCAP checks passed: no High/Medium findings without waivers.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
