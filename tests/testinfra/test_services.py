
def _service_running_if_installed(host, package_name, service_name):
    pkg = host.package(package_name)
    if pkg.is_installed:
        svc = host.service(service_name)
        assert svc.is_enabled
        assert svc.is_running


def test_rsyslog_service(host, host_roles):
    if "rsyslog_collector" in host_roles or "rsyslog_forwarder" in host_roles:
        _service_running_if_installed(host, "rsyslog", "rsyslog")


def test_grafana_service(host, host_roles):
    if "grafana" in host_roles:
        _service_running_if_installed(host, "grafana", "grafana-server")


def test_loki_service(host, host_roles):
    if "loki" in host_roles:
        _service_running_if_installed(host, "loki", "loki")


def test_promtail_service(host, host_roles):
    if "promtail" in host_roles:
        _service_running_if_installed(host, "promtail", "promtail")


def test_postgresql_service(host, host_roles):
    if "postgresql" in host_roles:
        _service_running_if_installed(host, "postgresql-server", "postgresql")


def test_web_service(host, host_roles):
    if "web_server" in host_roles:
        # httpd on RHEL; apache2 on SLES
        _service_running_if_installed(host, "httpd", "httpd")
        _service_running_if_installed(host, "apache2", "apache2")


def test_redis_service(host, host_roles):
    if "redis" in host_roles:
        _service_running_if_installed(host, "redis", "redis")


def test_node_exporter_service(host, host_roles):
    if "node_exporter" in host_roles:
        _service_running_if_installed(host, "prometheus-node-exporter", "node_exporter")


def test_prometheus_service(host, host_roles):
    if "prometheus" in host_roles:
        _service_running_if_installed(host, "prometheus", "prometheus")


def test_alertmanager_service(host, host_roles):
    if "alertmanager" in host_roles:
        _service_running_if_installed(host, "alertmanager", "alertmanager")
