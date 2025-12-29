# Observability (Phase 4)

## Logging

- rsyslog forwarders send to `log-collector01`
- rsyslog collector writes per-host logs under `/var/log/remote/<host>`
- promtail ships logs to Loki (`loki01`)

## Metrics

- node_exporter runs on each host
- prometheus scrapes node_exporter on all inventory hosts
- grafana includes a Prometheus datasource and metrics dashboard

## Alerting

- Prometheus loads `alerts.yml` rules
- Alertmanager runs on `alertmanager01` and receives alerts from Prometheus

## Dashboards

- Logs Overview (Loki)
- FreeIPA Auth Events (Loki)
- System Activity (Loki)
- Metrics Overview (Prometheus)
