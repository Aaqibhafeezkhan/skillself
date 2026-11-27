# Test design techniques

## Equivalence partitions

Divide inputs into groups expected to behave alike. For a quantity field with rule `quantity >= 1`, valid values form one partition and values below one form an invalid partition. Add a separate partition for non-integer or missing values when the API accepts untyped input.

## Boundary values

Test the value immediately below, at and above each explicit boundary. For a minimum quantity of one, test zero, one and two. For a string maximum length of 160, test 159, 160 and 161 characters. When a boundary is not specified, request the rule rather than inventing a number.

## State transitions

List the valid states and allowed transitions. Test each valid transition and reject forbidden transitions, repeated transitions and transitions from terminal states. Assert both the resulting state and emitted side effects.

## Error guessing

Use domain and operational knowledge to predict likely failure modes: missing identity, stale state, duplicate request, timeout, partial persistence, malformed payload, unavailable dependency, expired token, race condition and unexpected null. Turn each plausible risk into an observable test with stated preconditions.

## Test-level selection

- Unit: isolated business rule or pure transformation.
- Integration: interaction with database, HTTP adapter, queue, identity provider or external contract using controlled dependencies.
- E2E: critical user journey through deployed or production-like boundaries.

## Traceability

Give every scenario a stable ID. Map each requirement to one or more scenario IDs, and ensure expected results can be asserted without relying on implementation-private details.
