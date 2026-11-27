---
name: django-app-scaffold
description: The skill scaffolds Django and Django REST Framework apps with models, serializers, viewsets, URLs, permissions, tests and migration commands; use it when adding a resource or generating a complete Django backend slice.
---

## Purpose

Generate a complete Django app slice with models, serializers, viewsets, URLs, permissions, tests and explicit migration commands.


## When to use

Use this skill when asked to scaffold a Django app, add a REST resource, implement a Django REST Framework endpoint, or generate a backend module with migrations and tests.


## Inputs needed

- App and resource names.
- Fields, types, validation and relationships.
- Authentication and object-level permission rules.
- Existing Django and Django REST Framework versions and project URL conventions.


## Step-by-step procedure

1. Inspect Django settings, installed apps, URL configuration, existing app patterns and migration history.
2. Read `references/conventions.md` and follow the current naming and import style.
3. Define the model with explicit constraints, indexes, relationships and deletion behavior.
4. Create serializers that expose only intended fields and validate cross-field rules.
5. Implement viewsets with explicit queryset scoping and permission classes.
6. Add router URLs and include them in the project URL configuration only when the existing configuration requires it.
7. Add tests for valid requests, field validation, unauthorized access, object ownership, filtering, not-found behavior and pagination.
8. State the exact migration generation and application commands in order.
9. Run Django system checks, migrations check and the test suite using repository-provided commands.
10. Return all files in full and record actual command results.


## Exact output format

Return sections: Assumptions, File tree, Complete files, Migration commands, Tests and verification. Under Migration commands, show `python manage.py makemigrations APP_NAME` followed by `python manage.py migrate` using the supplied app name in place of `APP_NAME`, then any project-specific check command evidenced by the repository.


## Edge cases

- Ask for the existing user model if the relationship target is not established.
- Specify `on_delete` behavior rather than using an unexplained default.
- Do not expose internal or ownership fields in serializers by default.
- A migration must reflect the actual model state and must not be fabricated without the existing migration history.


## Do not

- Do not omit object-level authorization.
- Do not create a second router convention in the same project.
- Do not claim a migration is valid without checking the model and migration history.


## Worked example summary

A `workshops` app exposes published workshop records. The serializer rejects an end date before the start date, the viewset scopes writes to authenticated organizers, and tests cover filtering, ownership and invalid date ranges.
