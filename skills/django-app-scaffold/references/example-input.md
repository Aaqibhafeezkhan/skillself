App: workshops
Resource: Workshop
Fields: title (max 160), description, starts_at, ends_at, venue, organizer (settings.AUTH_USER_MODEL FK), published boolean
Rule: ends_at must be later than starts_at; only organizer can edit; public users see published workshops only
Stack: Django 5, Django REST Framework, router-based APIs
Route: /api/v1/workshops/
Tests: APIClient, pytest-django
List ordering: starts_at ascending, then primary key
Public queryset: published workshops only
Organizer queryset: published workshops plus unpublished workshops owned by the organizer
Create: authenticated user becomes organizer; client cannot set organizer
Update: only owner may edit or publish
Delete: only owner may delete
Validation: reject ends_at equal to or earlier than starts_at
Pagination: use the project default DRF pagination
Database: use settings.AUTH_USER_MODEL and generated primary key
Permissions: IsAuthenticatedOrReadOnly plus object-level organizer check
Serializer: expose title, description, start/end, venue, organizer, published and timestamps
Migration: include index on published and starts_at
URL registration: include app router below /api/v1/
No extra dependencies: use existing Django and DRF packages
