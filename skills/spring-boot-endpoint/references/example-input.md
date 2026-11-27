Resource: Order
Base package: com.acme.shop.orders
Route: POST /api/v1/orders
Request: customerId (UUID), items (one or more productId UUID and quantity integer >= 1)
Response: id (UUID), customerId, totalAmount (decimal), createdAt (ISO-8601)
Persistence: Spring Data JPA with PostgreSQL
Authorization: authenticated user may create orders for their own customer ID
Existing pattern: constructor injection; ProblemDetail error bodies; JUnit 5 and MockMvc
Idempotency: require Idempotency-Key header and reject reuse with a different request body
Java version: 21
Spring Boot: 3.3
Validation: Jakarta Bean Validation
Authentication principal: JWT claim `customer_id` contains the authorized customer UUID
Product behavior: order creation requires every product to exist and be active
Price source: product repository stores the current unit price as BigDecimal
Persistence boundary: order header and item records must commit atomically
Duplicate key: same key and same request returns prior response
Duplicate key conflict: same key with a different request digest returns 409
Unknown product: return 404 without persisting an order
Test approach: JUnit 5, Mockito and MockMvc
No new dependencies: use existing Spring Data JPA, Security, Web and Validation modules
Order line items are persisted with the order header in one transaction.
ProductEntity has UUID id, active flag and BigDecimal unitPrice fields.
Idempotency key column is unique and limited to 120 characters.
Request digest uses SHA-256 over a canonical customer and item representation.
Created response includes a Location header for the new order resource.
Use ProblemDetail for conflict and not-found errors.
