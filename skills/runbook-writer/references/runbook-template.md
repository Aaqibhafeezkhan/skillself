# Operational runbook template

## Alert

Record the exact alert name, expression or trigger, evaluation window, severity and source monitor.

## Symptoms

List observed behavior, relevant logs, traces, metrics and timestamps. Separate observed evidence from hypotheses.

## Impact

State affected users, requests, regions and dependencies. Quantify only from supplied evidence. Mark unknown dimensions explicitly.

## Diagnosis

Number read-only steps first. Each step contains a command, expected output, interpretation and next decision. Use the correct cluster, namespace, service and time range.

## Safe auto-remediation

For every automated action define preconditions, authorization, idempotency, maximum attempts, cooldown, timeout, expected result and stop condition. Require approval when the action changes durable data, traffic routing or production capacity beyond approved bounds.

## Rollback

Provide the exact reverse action, required state, expected result and a manual fallback. Never claim reversibility when the system has irreversible side effects.

## Verification

Check service health, user-visible success, error rate, latency, dependency saturation and recovery duration. Use a stated observation window.

## Escalation

Name the owning team or role, the evidence package to attach, severity thresholds, time-to-escalate and customer communication trigger. Use real ownership data or explicitly state that owner details are not supplied.
