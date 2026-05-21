## AI Response

```yaml
groups:
  - name: api-alerts
    rules:
      - alert: HighCPUUsage
        expr: cpu_usage > 80