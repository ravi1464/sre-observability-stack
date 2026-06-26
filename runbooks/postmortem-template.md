# Postmortem: [Incident Title Here]

> Blameless postmortem — goal is to improve systems, not assign blame.

## Incident Summary

| Field | Value |
|---|---|
| Date | YYYY-MM-DD |
| Severity | P1 / P2 / P3 |
| Duration | X hours Y minutes |
| Author | [Name] |

## Impact
- Users affected: X
- Duration: X minutes
- Error budget consumed: X minutes of Y remaining

## Timeline

| Time | Event |
|---|---|
| HH:MM | Alert fired |
| HH:MM | On-call acknowledged |
| HH:MM | Root cause identified |
| HH:MM | Mitigation applied |
| HH:MM | Incident resolved |

## Root Cause
Detailed explanation of what caused the incident.

## What Went Well
- Monitoring caught issue before customers reported it
- Runbook made investigation systematic

## What Could Be Better
- Alert fired 3 minutes after issue started
- Rollback took longer than expected

## Action Items

| Action | Owner | Due Date |
|---|---|---|
| Add pre-deploy validation | Dev team | MM-DD |
| Automate rollback | SRE team | MM-DD |
