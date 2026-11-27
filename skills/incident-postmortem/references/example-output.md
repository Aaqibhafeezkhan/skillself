## Summary

On 27 November 2026, catalog-api release 2.8.0 increased concurrent database work per request and saturated the existing connection pool. Elevated latency began at 09:05 UTC, the alert fired at 09:08 UTC and rollback restored normal latency by 09:22 UTC.

## Impact

List and detail endpoints were slow for 17 minutes. The supplied incident record reports 4.2% of requests returning 5xx. No evidence of data loss or integrity impact was supplied.

## Timeline

| time | event | evidence |
|---|---|---|
| 09:02 UTC | Release 2.8.0 deployment completed. | Deployment timeline |
| 09:05 UTC | p95 latency rose from 220 ms to 2.1 s. | Latency telemetry |
| 09:08 UTC | Alert fired for p95 above 1 s. | Alert timeline |
| 09:12 UTC | On-call identified database pool saturation at 98%. | Pool metric and investigation note |
| 09:18 UTC | Rollback started. | Deployment timeline |
| 09:22 UTC | p95 returned below 300 ms. | Latency telemetry |

## Root cause

Release 2.8.0 increased parallel database calls per request from 2 to 12 while the connection pool maximum remained 30. Under production concurrency, this raised connection demand beyond the available pool capacity and caused requests to wait or fail.

## Contributing factors

- Load testing used low concurrency and did not reproduce production connection demand.
- Pool saturation had no alert, so the primary bottleneck was found during manual diagnosis.

## What went well

- A p95 latency alert detected the degradation three minutes after the recorded rise.
- Rollback restored p95 below 300 ms within four minutes of rollback start.

## What went badly

- The release validation did not test realistic concurrent database usage.
- The connection pool saturation signal was not alerting before user-facing latency increased.

## Action items

| action | owner | due date | verification |
|---|---|---|---|
| Add a concurrency load test that validates per-request database demand under production-like traffic. | Unassigned | Not set | CI load test demonstrates stable pool usage at the agreed request rate. |
| Add an alert for sustained database connection pool saturation. | Unassigned | Not set | Alert test fires above the configured saturation threshold and links to the service runbook. |
| Review the per-request parallel call limit and enforce a bounded concurrency budget. | Unassigned | Not set | Integration test verifies the configured maximum and telemetry confirms production behavior. |
