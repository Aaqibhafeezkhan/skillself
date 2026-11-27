## Assumptions

- The project uses Django 5, Django REST Framework, `settings.AUTH_USER_MODEL` and a router-based API.
- The project root URL configuration includes the app URL module under `/api/v1/`.
- The existing test settings provide a working test database and APIClient support.

## File tree

```text
workshops/apps.py
workshops/models.py
workshops/serializers.py
workshops/permissions.py
workshops/views.py
workshops/urls.py
workshops/tests.py
```

## Complete files

### `apps.py`

```python
from django.apps import AppConfig


class WorkshopsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "workshops"
```

### `models.py`

```python
from django.conf import settings
from django.db import models


class Workshop(models.Model):
    title = models.CharField(max_length=160)
    description = models.TextField()
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    venue = models.CharField(max_length=240)
    organizer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="workshops")
    published = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ("starts_at", "id")
        indexes = [models.Index(fields=("published", "starts_at"), name="workshop_pub_start_idx")]

    def __str__(self):
        return self.title
```

### `serializers.py`

```python
from rest_framework import serializers
from .models import Workshop


class WorkshopSerializer(serializers.ModelSerializer):
    class Meta:
        model = Workshop
        fields = ("id", "title", "description", "starts_at", "ends_at", "venue", "organizer", "published", "created_at", "updated_at")
        read_only_fields = ("id", "organizer", "created_at", "updated_at")

    def validate(self, attrs):
        starts_at = attrs.get("starts_at", getattr(self.instance, "starts_at", None))
        ends_at = attrs.get("ends_at", getattr(self.instance, "ends_at", None))
        if starts_at is not None and ends_at is not None and ends_at <= starts_at:
            raise serializers.ValidationError({"ends_at": "End time must be later than start time."})
        return attrs
```

### `permissions.py`

```python
from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsOrganizerOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.method in SAFE_METHODS:
            return obj.published or (request.user.is_authenticated and obj.organizer_id == request.user.pk)
        return request.user.is_authenticated and obj.organizer_id == request.user.pk
```

### `views.py`

```python
from django.db.models import Q
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from rest_framework.viewsets import ModelViewSet
from .models import Workshop
from .permissions import IsOrganizerOrReadOnly
from .serializers import WorkshopSerializer


class WorkshopViewSet(ModelViewSet):
    serializer_class = WorkshopSerializer
    permission_classes = (IsAuthenticatedOrReadOnly, IsOrganizerOrReadOnly)

    def get_queryset(self):
        queryset = Workshop.objects.all()
        if self.request.user.is_authenticated:
            return queryset.filter(Q(published=True) | Q(organizer=self.request.user)).distinct()
        return queryset.filter(published=True)

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)
```

### `urls.py`

```python
from rest_framework.routers import DefaultRouter
from .views import WorkshopViewSet

router = DefaultRouter()
router.register("workshops", WorkshopViewSet, basename="workshop")
urlpatterns = router.urls
```

### `tests.py`

```python
from datetime import timedelta
from django.contrib.auth import get_user_model
from django.urls import reverse
from django.utils import timezone
from django.utils.crypto import get_random_string
from rest_framework.test import APITestCase
from .models import Workshop


class WorkshopApiTests(APITestCase):
    def setUp(self):
        user_model = get_user_model()
        self.organizer = user_model.objects.create_user(username="organizer", password=get_random_string(32))
        self.other_user = user_model.objects.create_user(username="other", password=get_random_string(32))
        self.starts_at = timezone.now() + timedelta(days=2)
        self.url = reverse("workshop-list")

    def create_workshop(self, organizer, published=True):
        return Workshop.objects.create(
            title="Community pottery",
            description="A weekend pottery class.",
            starts_at=self.starts_at,
            ends_at=self.starts_at + timedelta(hours=2),
            venue="Civic studio",
            organizer=organizer,
            published=published,
        )

    def test_public_list_contains_only_published_workshops(self):
        self.create_workshop(self.organizer, published=True)
        self.create_workshop(self.other_user, published=False)
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data["results"] if isinstance(response.data, dict) else response.data), 1)

    def test_anonymous_user_cannot_create_workshop(self):
        response = self.client.post(self.url, {
            "title": "Community pottery",
            "description": "A weekend class.",
            "starts_at": self.starts_at.isoformat(),
            "ends_at": (self.starts_at + timedelta(hours=2)).isoformat(),
            "venue": "Civic studio",
        }, format="json")
        self.assertIn(response.status_code, (401, 403))

    def test_organizer_can_create_workshop(self):
        self.client.force_authenticate(self.organizer)
        response = self.client.post(self.url, {
            "title": "Community pottery",
            "description": "A weekend class.",
            "starts_at": self.starts_at.isoformat(),
            "ends_at": (self.starts_at + timedelta(hours=2)).isoformat(),
            "venue": "Civic studio",
        }, format="json")
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["organizer"], self.organizer.pk)

    def test_end_time_must_follow_start_time(self):
        self.client.force_authenticate(self.organizer)
        response = self.client.post(self.url, {
            "title": "Community pottery",
            "description": "A weekend class.",
            "starts_at": self.starts_at.isoformat(),
            "ends_at": self.starts_at.isoformat(),
            "venue": "Civic studio",
        }, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("ends_at", response.data)

    def test_non_owner_cannot_update_an_unpublished_workshop(self):
        workshop = self.create_workshop(self.organizer, published=False)
        self.client.force_authenticate(self.other_user)
        response = self.client.patch(reverse("workshop-detail", args=(workshop.pk,)), {"title": "Changed"}, format="json")
        self.assertEqual(response.status_code, 404)
```

## Migration commands

```bash
python manage.py makemigrations workshops
python manage.py migrate
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test workshops
```

Include `path("api/v1/", include("workshops.urls"))` in the existing project URL configuration after checking its current route structure.

## Tests and verification

The tests cover public filtering, anonymous write denial with status determined by the configured authentication class, organizer creation, invalid time ranges and access to another organizer's unpublished workshop. Run the listed commands in the existing project; no local Django environment was assumed for this worked example.
