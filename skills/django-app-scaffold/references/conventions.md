# Django app conventions

## Layout

```text
workshops/
  __init__.py
  admin.py
  apps.py
  migrations/
    __init__.py
  models.py
  serializers.py
  permissions.py
  views.py
  urls.py
  tests.py
```

## Naming and behavior

- Use a plural app package when it represents a collection of related resources.
- Name model classes in singular PascalCase.
- Use explicit `related_name` values for reverse relations.
- Name serializers after the model and operation where multiple shapes exist.
- Use viewsets for resource-oriented endpoints already using DRF routers.
- Scope querysets by the authenticated user's permitted objects.
- Keep object permissions separate from request-wide authentication.
- Validate invariants at serializer and model boundaries as appropriate.
- Use database constraints for uniqueness and race-sensitive invariants.
- Keep API URLs versioned consistently with the project.
- Name migrations with Django's generated timestamp and descriptive operation.
- Use `transaction.atomic` for multi-model writes that must succeed together.
- Test migrations against the configured database engine.
