# Output

API design score: 81/100

| points lost | check | operation | evidence | recommended change |
|---:|---|---|---|---|
| 4 | Idempotent retry behavior | `POST /createPayment` | A timeout can leave the client unsure whether the payment was created; no idempotency contract exists. | Accept an idempotency key and return the original result for a replay. |
| 4 | Stable error response schema | `POST /createPayment` | The `400` response has no schema or shared error model. | Define a stable error object with code, message, request identifier and field violations. |
| 3 | 429 retry guidance | `POST /createPayment` | The contract has no `429` response or retry guidance. | Document `429` and `Retry-After`. |
| 4 | Successful creation status | `POST /createPayment` | The operation returns `200` for a newly created resource. | Return `201` with a resource identifier or `Location` header. |
| 4 | Resource-oriented path naming | `POST /createPayment` | The path uses a verb rather than a resource name. | Use `POST /payments` with an explicit request schema. |

Scoring: 100 - 19 total points lost = 81/100
