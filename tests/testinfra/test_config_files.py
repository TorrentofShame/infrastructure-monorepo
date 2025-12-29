
def test_rsyslog_forwarding_config(host, host_roles):
    if "rsyslog_forwarder" in host_roles:
        cfg = host.file("/etc/rsyslog.d/90-forwarding.conf")
        assert cfg.exists
        assert "@" in cfg.content_string


def test_promtail_config(host, host_roles):
    if "promtail" in host_roles:
        cfg = host.file("/etc/promtail/promtail.yml")
        assert cfg.exists
        assert "loki" in cfg.content_string


def test_loki_config(host, host_roles):
    if "loki" in host_roles:
        cfg = host.file("/etc/loki/loki.yml")
        assert cfg.exists
        assert "http_listen_port" in cfg.content_string


def test_grafana_config(host, host_roles):
    if "grafana" in host_roles:
        cfg = host.file("/etc/grafana/grafana.ini")
        assert cfg.exists
        assert "[server]" in cfg.content_string


def test_grafana_datasources(host, host_roles):
    if "grafana" in host_roles:
        cfg = host.file("/etc/grafana/provisioning/datasources/datasources.yml")
        assert cfg.exists
        assert "datasources" in cfg.content_string


def test_grafana_dashboards(host, host_roles):
    if "grafana" in host_roles:
        provider = host.file("/etc/grafana/provisioning/dashboards/dashboards.yml")
        assert provider.exists
        assert "providers" in provider.content_string


def test_prometheus_config(host, host_roles):
    if "prometheus" in host_roles:
        cfg = host.file("/etc/prometheus/prometheus.yml")
        assert cfg.exists
        assert "scrape_configs" in cfg.content_string


def test_alertmanager_config(host, host_roles):
    if "alertmanager" in host_roles:
        cfg = host.file("/etc/alertmanager/alertmanager.yml")
        assert cfg.exists
        assert "receivers" in cfg.content_string
