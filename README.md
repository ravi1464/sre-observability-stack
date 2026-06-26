# SRE Observability Stack

A production-grade observability platform demonstrating core Site Reliability Engineering practices including Golden Signals monitoring, SLO-based alerting, incident response runbooks, and blameless postmortems.

---

## What This Project Covers

| SRE Concept | Implementation |
|---|---|
| 4 Golden Signals | Prometheus alert rules (Latency, Traffic, Errors, Saturation) |
| SLI / SLO / Error Budget | Defined SLOs with alert thresholds |
| Monitoring & Observability | Prometheus + Grafana dashboards |
| Incident Response | AlertManager routing by severity |
| Postmortem Practices | Blameless postmortem template |
| Toil Reduction | Python health monitor automation |

---

## Architecture

```
Flask App (Port 5000)
      |
      | exposes /metrics
      v
Prometheus (Port 9090)  ------>  AlertManager (Port 9093)
      |
      v
Grafana (Port 3000)
```

---

## Quick Start

### Prerequisites
- Docker
- Docker Compose

### Run the entire stack
```bash
git clone https://github.com/YOUR_USERNAME/sre-observability-stack.git
cd sre-observability-stack
docker-compose up -d
```

### Access the services

| Service | URL | Credentials |
|---|---|---|
| App | http://localhost:5000 | - |
| Prometheus | http://localhost:9090 | - |
| Grafana | http://localhost:3000 | admin / admin |
| AlertManager | http://localhost:9093 | - |

### Run the health monitor
```bash
pip install requests
python scripts/health_monitor.py
```

---

## SLO Definitions

| SLI | Measurement | SLO Target |
|---|---|---|
| Availability | % of successful requests | 99.9% |
| Latency | p99 response time | < 500ms |

**Monthly Error Budget:**
- 99.9% SLO = 43 minutes of allowed downtime per month

---

## App Endpoints

| Endpoint | Description | Behavior |
|---|---|---|
| / | Home | Always 200 |
| /health | Health check | Always 200 |
| /api/orders | Orders API | 100-500ms latency |
| /api/payments | Payments API | 15% error rate (simulated) |
| /slow | Slow endpoint | 3 second response |
| /metrics | Prometheus metrics | Scraped every 15s |

---

## Alert Rules

| Alert | Condition | Severity |
|---|---|---|
| HighErrorRate | Error rate > 10% for 2min | Critical |
| HighLatency | p99 > 1 second for 2min | Warning |
| HighMemoryUsage | Memory > 200MB for 5min | Warning |
| SLOAvailabilityBreach | Error rate burning budget | Critical |

---

## Project Structure

```
sre-observability-stack/
├── app/
│   ├── app.py                  # Flask application
│   ├── Dockerfile              # Container definition
│   └── requirements.txt        # Python dependencies
├── prometheus/
│   ├── prometheus.yml          # Scrape config
│   └── alerts.yml              # Alert rules (Golden Signals + SLO)
├── alertmanager/
│   └── alertmanager.yml        # Alert routing by severity
├── runbooks/
│   ├── high-error-rate.md      # Incident runbook
│   ├── high-latency.md         # Incident runbook
│   └── postmortem-template.md  # Blameless postmortem template
├── scripts/
│   └── health_monitor.py       # Python SLO health checker
└── docker-compose.yml          # Orchestrates full stack
```

---

## Key SRE Concepts Demonstrated

### Golden Signals
All 4 signals monitored — Latency (p99), Traffic (RPS), Errors (rate), Saturation (memory/CPU).

### Error Budget
SLO of 99.9% = 43 minutes monthly budget. Alerts fire when budget burns faster than expected.

### Incident Runbooks
Structured investigation and mitigation steps for every alert — reduces MTTR and enables any on-call engineer to respond confidently.

### Blameless Postmortem
Template focused on systemic improvement, not individual blame — following Google SRE culture.

### Toil Reduction
Health monitor script automates manual endpoint checking — frees SRE time for higher-value work.

---

## Author
Ravi Sharma — Site Reliability Engineer
