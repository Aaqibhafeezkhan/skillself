| id | scenario | type (unit, integration, e2e) | input | expected result | priority |
|---|---|---|---|---|---|
| ORD-001 | Create an order with valid active products | integration | Authorized customer, one active product, quantity 2, new key | One order persists and API returns 201 with its identifier | P1 |
| ORD-002 | Reject a customer identifier owned by another account | integration | Authenticated principal A and customer B | Request is denied and no order is persisted | P0 |
| ORD-003 | Reject an empty line-item list | unit | `items: []` | Validation error identifies the items field | P1 |
| ORD-004 | Reject quantity zero | unit | One item with quantity 0 | Validation error; no repository write occurs | P1 |
| ORD-005 | Reject a fractional quantity | unit | One item with quantity 1.5 | Type or validation error; no order is created | P1 |
| ORD-006 | Reject an unknown product | integration | Valid key and missing product ID | Not-found response; transaction leaves no order rows | P1 |
| ORD-007 | Repeat the same key and body | integration | Two identical requests with the same key | Both responses reference the same order; one order persists | P1 |
| ORD-008 | Reuse a key with a different body | integration | Same key with a changed quantity | API returns 409 and original order remains unchanged | P1 |
| ORD-009 | Roll back when a line write fails | integration | Force repository failure after order insert | Transaction leaves no partial order | P0 |
| ORD-010 | Complete checkout through the user interface | e2e | Authenticated user submits a valid cart | Confirmation displays the persisted order identifier | P2 |

## Boundary cases

- Quantity values zero, one and two.
- Empty list, one item and multiple items.
- Idempotency key at the accepted length limits, if the API contract specifies limits.
- Active product and product changing to inactive during checkout.

## Negative cases

- Missing or expired authentication.
- Customer ID does not match the authenticated principal.
- Malformed product ID.
- Same idempotency key paired with a different payload.
- Database failure between parent and line-item persistence.
