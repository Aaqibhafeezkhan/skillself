# Severity guide

## Critical

Use Critical when the change creates an immediately exploitable path to broad data exposure, irreversible data loss, authentication bypass or a production outage with no practical mitigation. Require evidence that the path is reachable.

## High

Use High when a realistic request can violate a security boundary, corrupt financial or business state, lose user data, cause repeatable service failure or break a supported workflow. State the precondition and affected operation.

## Medium

Use Medium when a defect affects a bounded workflow, causes recoverable data inconsistency, materially degrades performance or leaves a meaningful error path unhandled.

## Low

Use Low only for a concrete, low-impact correctness or maintainability issue. Do not report formatting preferences as findings.

## Ordering and verdict

Order findings Critical, High, Medium, Low, then file and line. Quote a changed line verbatim. Require `REQUEST CHANGES` for Critical or High findings. A Medium finding blocks approval only when the supplied context proves a supported production path is affected.
