#!/usr/bin/env python3
import argparse
from pathlib import Path
import sys
import yaml


def load_yaml(path: Path):
    try:
        return yaml.safe_load(path.read_text()) or {}
    except Exception as exc:
        raise RuntimeError(f"Failed to parse {path}: {exc}")


def build_graph(host_vars_path: Path):
    nodes = []
    edges = []
    for path in sorted(host_vars_path.glob("*.yml")):
        if path.name.startswith("_template"):
            continue
        data = load_yaml(path)
        node = data.get("hostname", path.stem)
        nodes.append(node)
        for dep in data.get("depends_on", []) or []:
            edges.append((dep, node))
    return nodes, edges


def emit_dot(nodes, edges):
    lines = ["digraph dependencies {", "  rankdir=LR;"]
    for node in nodes:
        lines.append(f'  "{node}";')
    for src, dst in edges:
        lines.append(f'  "{src}" -> "{dst}";')
    lines.append("}")
    return "\n".join(lines)


def emit_mermaid(edges):
    lines = ["graph LR"]
    for src, dst in edges:
        lines.append(f"  {dst} --> {src}")
    if len(lines) == 1:
        lines.append("  empty[no dependencies]")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--host-vars", default="host_vars", help="Path to host_vars directory")
    parser.add_argument("--format", choices=["dot", "mermaid"], default="mermaid")
    args = parser.parse_args()

    host_vars_path = Path(args.host_vars)
    if not host_vars_path.exists():
        print(f"Missing host vars directory: {host_vars_path}", file=sys.stderr)
        return 1

    nodes, edges = build_graph(host_vars_path)
    if args.format == "dot":
        print(emit_dot(nodes, edges))
    else:
        print(emit_mermaid(edges))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
