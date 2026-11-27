## Alert

`payments-api-p95-latency` fires when p95 exceeds 1.5 seconds for 10 minutes in `prod-eu-1`, namespace `payments`.

## Symptoms

Observed p95 is 2.4 seconds, HTTP 5xx is 1.8%, database pool utilization is 94% and CPU is 42%. These measurements suggest database pool pressure; they do not establish a root cause.

## Impact

Payment requests are slower than the configured alert threshold and 1.8% of responses are 5xx. Exact affected customer count and transaction loss are not supplied.

## Diagnosis

1. Confirm the active context: `kubectl config current-context`. Expected output: `prod-eu-1`.
2. Inspect deployment state: `kubectl -n payments get deployment payments-api`. Record desired, ready and available replicas.
3. Inspect pods: `kubectl -n payments get pods -l app=payments-api -o wide`. Identify unhealthy or restarting pods.
4. Inspect recent events: `kubectl -n payments get events --sort-by=.lastTimestamp`. Look for probe failures and scheduling errors.
5. Inspect recent service logs: `kubectl -n payments logs deployment/payments-api --since=15m --all-pods=true`. Correlate pool timeout errors with the alert window.
6. Compare database pool and database health metrics before deciding whether a pod restart is likely to help.
7. Record the current replica count with `kubectl -n payments get deployment payments-api -o jsonpath='{.spec.replicas}'` and retain the returned integer in the operator session before any change.

## Safe auto-remediation

Only after capturing pod state and confirming one unhealthy pod, request on-call approval to delete that single pod by its exact name. Do not restart the whole deployment. Stop if multiple replicas are unhealthy or database health is degraded.

## Rollback

A pod deletion is reconciled by the deployment controller and does not require a reverse delete operation. If an approved operation changed replica count, use the integer captured during diagnosis in `kubectl -n payments scale deployment/payments-api --replicas=3` after confirming that the deployment still owns three desired replicas. Verify replica readiness before proceeding.

## Verification

Observe p95 and 5xx rate for 10 minutes. Success requires p95 below 1.5 seconds, 5xx below 1% and database pool usage returning toward its established operating baseline without new connection timeout errors. Confirm a synthetic payment succeeds.

## Escalation

Escalate to Payments on-call if 5xx remains above 1% after 10 minutes, if multiple replicas fail, or if database health degrades. Attach the alert window, pod state, events, logs and metric snapshots.
