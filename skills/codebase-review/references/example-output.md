# Output

| severity | file path | line | issue | fix |
|---|---|---:|---|---|
| High | `orders/views.py` | 4 | `Order.objects.all()` exposes every user's orders through list and detail actions because the queryset is not scoped to the authenticated user. | Return `Order.objects.filter(owner=self.request.user)` and add cross-user list and detail authorization tests. |
| Medium | `orders/serializers.py` | 4 | The serializer's owner field must remain server-controlled; the read-only declaration should be verified through a request test. | Keep owner read-only and assert that submitted owner values cannot assign another user. |
