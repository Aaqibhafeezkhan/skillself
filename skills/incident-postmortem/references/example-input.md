Incident: catalog-api elevated latency
Timezone: UTC
Timeline:
2026-11-27 09:02 UTC deployment release 2.8.0 completed
2026-11-27 09:05 UTC p95 latency rose from 220ms to 2.1s
2026-11-27 09:08 UTC alert fired for p95 above 1s
2026-11-27 09:12 UTC on-call identified database pool saturation at 98%
2026-11-27 09:18 UTC rollback started
2026-11-27 09:22 UTC p95 returned below 300ms
Impact: list and detail endpoints slow for 17 minutes; 4.2% of requests returned 5xx
Root cause evidence: release increased per-request parallel database calls from 2 to 12; pool max remained 30
Contributors: load test used low concurrency; pool saturation metric had no alert
Detection source: p95 latency alert
Mitigation: rollback to release 2.7.4
Recovery: p95 returned below 300ms after rollback
Data integrity: no reports of missing or duplicated records
Security impact: no evidence of unauthorized access or data exposure
Affected region: eu-west
Affected endpoints: GET /catalog and GET /catalog/{id}
Customer count: not measured
Request count: not supplied
Communication: status update posted at 09:15 UTC
Follow-up monitoring: p95 and 5xx stayed within baseline for 15 minutes
Owner and due date: not assigned
