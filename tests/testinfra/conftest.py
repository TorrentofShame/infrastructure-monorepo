from pathlib import Path
import yaml
import pytest


def _load_host_vars(hostname: str) -> dict:
    path = Path(__file__).resolve().parents[2] / "host_vars" / f"{hostname}.yml"
    if not path.exists():
        return {}
    try:
        return yaml.safe_load(path.read_text()) or {}
    except Exception:
        return {}


@pytest.fixture(scope="session")
def host_config(host):
    hostname = host.backend.get_hostname()
    return _load_host_vars(hostname)


@pytest.fixture(scope="session")
def host_roles(host_config):
    return set(host_config.get("roles", []))
