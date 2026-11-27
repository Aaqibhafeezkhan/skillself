# Django review checklist

## Security

- [ ] Scope every object queryset to the authenticated user or authorized tenant.
- [ ] Keep ownership and privilege fields read-only in serializers.
- [ ] Protect list, retrieve, update, delete and custom actions with explicit permissions.
- [ ] Validate upload size, content type and storage path.
- [ ] Match CSRF, cookie and trusted-origin settings to the deployment model.

## Performance

- [ ] Check list serializers for N+1 relations and use select_related or prefetch_related when measured.
- [ ] Paginate collection endpoints that can return unbounded records.
- [ ] Index frequently filtered fields when query plans justify it.
- [ ] Move expensive work to a bounded task queue when request latency requires it.
- [ ] Avoid per-row writes when safe bulk operations preserve semantics.

## Structure

- [ ] Keep domain rules in services or model methods instead of duplicating them in views.
- [ ] Keep serializers focused on transport validation and mapping.
- [ ] Use a consistent app-level URL and namespace convention.
- [ ] Separate environment settings without committing production secrets.
- [ ] Encode uniqueness and cross-row invariants as explicit database constraints.

## Testing

- [ ] Test authenticated and anonymous access for protected endpoints.
- [ ] Test cross-user and cross-tenant reads and writes.
- [ ] Test serializer validation for missing, malformed and boundary values.
- [ ] Test model constraints against the configured database engine.
- [ ] Test transaction rollback when a multi-step write fails.

## Error handling

- [ ] Return consistent client errors for validation and permission failures.
- [ ] Handle missing objects without leaking cross-tenant existence.
- [ ] Use atomic transactions for related state changes.
- [ ] Keep exception responses free of tracebacks and secret values.
- [ ] Log request identifiers without credentials or personal data.
