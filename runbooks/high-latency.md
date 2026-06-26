# Runbook: High Latency

## Alert Details
- **Alert Name:** HighLatency
- **Severity:** Warning
- **Threshold:** p99 latency > 1 second for 2 minutes

## Investigation Steps

### Step 1 - Check which endpoint is slow
- Open Grafana → Latency panel

### Step 2 - Check CPU and memory
```bash
docker stats sre-demo-app
```

### Step 3 - Check logs for slow operations
```bash
docker logs sre-demo-app --tail 200 | grep -i "slow\|timeout"
```

## Mitigation Actions

| Root Cause | Action |
|---|---|
| CPU saturation | docker-compose restart app |
| Traffic spike | Scale up replicas |
| Memory pressure | Increase memory limit in docker-compose |

## Resolution
- p99 latency back below 500ms for 5+ minutes
