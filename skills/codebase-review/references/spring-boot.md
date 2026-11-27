# Spring Boot review checklist

## Security

- [ ] Check authorization for every resource operation.
- [ ] Scope repository queries to the authenticated principal or tenant.
- [ ] Validate request fields with explicit constraints and allowlists.
- [ ] Keep secrets outside committed application properties.
- [ ] Check actuator exposure, CORS, CSRF and security headers.

## Performance

- [ ] Paginate collection endpoints and bound result sizes.
- [ ] Inspect JPA relationships for N+1 queries and eager loading.
- [ ] Use read-only transactions for query paths where supported.
- [ ] Bound thread pools, connection pools and outbound HTTP timeouts.
- [ ] Check indexes and query plans for high-volume operations.

## Structure

- [ ] Keep controllers focused on transport mapping and HTTP semantics.
- [ ] Place business rules in services and persistence access in repositories.
- [ ] Use request and response DTOs instead of exposing entities.
- [ ] Keep mapping rules explicit and consistent.
- [ ] Use one exception-handling convention for API errors.

## Testing

- [ ] Test service rules with isolated dependencies.
- [ ] Test controller status codes and JSON contracts.
- [ ] Test owner, non-owner and anonymous authorization.
- [ ] Test repository queries against the production database dialect when relevant.
- [ ] Test transaction rollback and duplicate submissions.

## Error handling

- [ ] Map domain exceptions to stable HTTP statuses and codes.
- [ ] Apply explicit timeouts and bounded retries to outbound requests.
- [ ] Preserve interrupt status when handling InterruptedException.
- [ ] Avoid swallowing exceptions or returning success after partial failure.
- [ ] Log request and correlation IDs without tokens or sensitive payloads.
