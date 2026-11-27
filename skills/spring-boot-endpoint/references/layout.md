# Spring Boot package layout

Use the existing project layout when one is established. For a new feature, keep one feature package and separate HTTP, application and persistence responsibilities.

```text
com.acme.orders
  api
    OrderController.java
    CreateOrderRequest.java
    OrderResponse.java
  application
    OrderService.java
    OrderMapper.java
  domain
    Order.java
    OrderLine.java
  persistence
    OrderRepository.java
  error
    ApiExceptionHandler.java
```

## Naming rules

- Controllers use the singular resource name followed by `Controller`.
- Request DTOs describe the operation, such as `CreateOrderRequest`.
- Response DTOs use the resource name plus `Response`.
- Services use the resource name plus `Service` and own transactional use cases.
- Repository interfaces use the resource name plus `Repository`.
- Mappers use the resource name plus `Mapper` and expose explicit mapping methods.
- Domain types contain domain state and invariants, not transport annotations.
- Use constructor injection and immutable request/response fields where supported.
- Keep API versioning in the route and avoid duplicating it in Java package names.
- Use `@Transactional` at the application service boundary for multi-step writes.
- Map domain exceptions to a stable error contract in one centralized handler.
- Test service rules independently from MVC request binding.
