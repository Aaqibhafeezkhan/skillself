Alert: payments-api-p95-latency
Trigger: p95 latency above 1.5 seconds for 10 minutes
Service: payments-api
Environment: production
Namespace: payments
Cluster context: prod-eu-1
Observed: p95 2.4 seconds, HTTP 5xx 1.8%, database pool active 94%, CPU 42%
Deployment replicas: 3 desired, 2 ready
Pod condition: one pod has repeated readiness probe failures
Allowed remediation: restart one unhealthy deployment pod after evidence capture; no database changes
Authorization: on-call approval required before pod deletion
Retry limit: one pod action per alert occurrence
Cooldown: wait 5 minutes before another remediation attempt
Stop condition: stop when more than one replica is unhealthy
Rollback: stop rollout and scale deployment to its recorded replica count when an approved scale operation changes it
Verification window: 10 minutes
Success signal: p95 below 1.5 seconds and 5xx below 1%
Database verification: connection pool returns toward its normal operating baseline
Escalation: Payments on-call if errors remain above 1% after 10 minutes
Communication: attach pod state, events, logs and metric snapshots
Data constraint: do not delete or modify database records
