# Blameless postmortem template

## Summary

State what happened, when it happened, which service was involved and how the incident was resolved. Keep the summary factual and concise.

## Impact

Describe affected users, requests, functions, regions and duration. Include exact measurements only when the timeline or telemetry provides them. Distinguish availability, latency, data integrity and security impact.

## Timeline

Use a chronological table with local or UTC timestamps, events and a source reference. Preserve timezone notation. Include detection, acknowledgement, investigation, mitigation, recovery and monitoring completion.

## Root cause

Explain the technical mechanism that caused the failure. Describe system behavior and missing controls rather than attributing blame to an individual. Separate facts from hypotheses.

## Contributing factors

List conditions that increased likelihood, impact, duration or difficulty of recovery. Do not repeat the primary root cause as a separate factor.

## What went well

Record controls and actions that reduced impact or improved recovery, supported by timeline evidence.

## What went badly

Record gaps in detection, diagnosis, mitigation, communication, rollback or prevention. Phrase each as an observable process or system gap.

## Action items

For each action include the corrective change, one accountable owner, a due date and a verification method. When the source lacks owner or due date, mark `Unassigned` or `Not set` and identify it as a follow-up decision.
