# Input

Repository excerpt: Django order API

`orders/models.py`
```python
class Order(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20)
```

`orders/serializers.py`
```python
class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["id", "owner", "total", "status"]
        read_only_fields = ["owner"]
```

`orders/views.py`
```python
class OrderViewSet(ModelViewSet):
    serializer_class = OrderSerializer
    queryset = Order.objects.all()

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
```

`orders/urls.py` registers `OrderViewSet` at `/orders/`. The API uses session authentication. Tests cover authenticated create and list requests for one user. There is no test for reading another user's order by ID. The production database contains orders for multiple customers.
