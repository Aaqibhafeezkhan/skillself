# Input

OpenAPI excerpt for payment processing

```yaml
openapi: 3.0.3
info:
  title: Payments API
  version: 1.0.0
paths:
  /createPayment:
    post:
      summary: Create a payment
      security:
        - bearerAuth: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [amount, currency, customerId]
              properties:
                amount:
                  type: number
                currency:
                  type: string
                customerId:
                  type: string
      responses:
        "200":
          description: Payment created
        "400":
          description: Invalid request
components:
  securitySchemes:
    bearerAuth:
      type: http
      scheme: bearer
```

Clients retry after timeouts. The gateway applies a global quota, but the contract does not document 429 or rate-limit headers. Error bodies are not defined. This is the only supplied operation.
The amount has no declared minimum or maximum.
The currency is an unconstrained string.
The customer identifier has no format constraint.
The response does not include a resource identifier or Location header.
There is no documented pagination because the contract has no collection operation.
There is no API deprecation policy in the supplied material.
