# Runbook: High Error Rate

## Alert Details
- **Alert Name:** HighErrorRate
- **Severity:** Critical
- **Threshold:** Error rate > 10% for 2 minutes

## Investigation Steps

### Step 1 - Confirm scope in Grafana
- Open http://localhost:3000
- Check Error Rate panel — which endpoint is failing?

### Step 2 - Check application logs
```bash
docker logs sre-demo-app --tail 100
docker logs sre-demo-app --tail 100 | grep ERROR
```

### Step 3 - Check recent changes
```bash
git log --oneline -10
```

### Step 4 - Check resource usage
```bash
docker stats sre-demo-app
docker-compose ps
```

## Mitigation Actions

| Root Cause | Action |
|---|---|
| Bad deployment | git revert HEAD && docker-compose up --build -d |
| Memory leak | docker-compose restart app |
| Traffic spike | Scale replicas in docker-compose.yml |

## Resolution
- Error rate back below 1% for 5+ minutes in Grafana
- Schedule postmortem within 24 hours
