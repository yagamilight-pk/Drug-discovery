# Task 99: Monitoring

## Metadata
- **Task ID**: 99_monitoring
- **Trigger**: Continuous (starts after Task 01, runs every 5 minutes)
- **Timeout**: None (runs indefinitely)
- **Next Task**: None (continuous)
- **Priority**: Background

## Description
Continuously monitor pipeline health, track progress, check system resources,
and alert on errors or quota exhaustion.

## Monitored Metrics
1. **Pipeline Progress**: Current task, percent complete, ETA
2. **LLM Quota**: Usage per model, remaining capacity, fallback status
3. **System Health**: Database connectivity, disk space, API reachability
4. **Error Rate**: Failures per step, retry counts
5. **Performance**: Execution time per step vs. target

## Alert Conditions
| Condition | Severity | Action |
|-----------|----------|--------|
| Task failure | Critical | Log error, attempt retry |
| Execution time > 3× estimate | Warning | Log warning |
| LLM quota > 80% | Warning | Switch to next model |
| Storage > 90% capacity | Warning | Alert user |
| API response time > 5s | Info | Log latency |
| Database unreachable | Critical | Attempt reconnection |

## Health Check Procedure
```
Every 5 minutes:
1. Ping SQLite database (SELECT 1)
2. Check output directory disk space
3. Verify last checkpoint timestamp
4. Log system status
```

## Status Output
```json
{
  "timestamp": "2026-07-13T16:00:00",
  "pipeline_status": "running",
  "current_task": "05_molecular_docking",
  "progress_pct": 62,
  "llm_quota": {
    "gemini": {"used_pct": 24.5, "status": "ok"},
    "claude": {"used_pct": 0, "status": "standby"}
  },
  "system_health": {
    "database": "ok",
    "disk_space_gb": 42.3,
    "uptime_hours": 1.5
  },
  "alerts": []
}
```
