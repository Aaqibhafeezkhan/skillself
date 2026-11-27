2026-11-27T10:12:11Z ERROR OrderNotFound order_id=41875
 at com.shop.order.OrderService.load(OrderService.java:84)
 at com.shop.api.OrderController.get(OrderController.java:45)
2026-11-27T10:13:19Z ERROR OrderNotFound order_id=99102
 at com.shop.order.OrderService.load(OrderService.java:84)
 at com.shop.api.OrderController.get(OrderController.java:45)
2026-11-27T10:14:02Z ERROR ConnectionTimeout request_id=8d3a2b1c-1111-4111-8111-123456789abc
 at com.shop.inventory.InventoryClient.fetch(InventoryClient.java:61)
 at com.shop.order.OrderService.create(OrderService.java:109)
2026-11-27T10:14:10Z INFO order-api request accepted
2026-11-27T10:14:11Z INFO cache warmup completed
2026-11-27T10:14:12Z INFO request queue depth=4
2026-11-27T10:14:13Z INFO worker healthy
2026-11-27T10:14:14Z INFO inventory retry scheduled
2026-11-27T10:14:15Z INFO health probe succeeded
2026-11-27T10:14:16Z INFO order-api request completed
2026-11-27T10:14:17Z INFO connection pool active=12
2026-11-27T10:14:18Z INFO worker healthy
2026-11-27T10:14:19Z INFO shutdown signal absent
2026-11-27T10:14:20Z INFO alert state remains stable
