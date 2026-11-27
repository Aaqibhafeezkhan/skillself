First failing component: `com.shop.order.OrderService`

| rank | count | first line | normalized trace | probable cause |
|---:|---:|---:|---|---|
| 1 | 2 | 1 | `OrderNotFound order_id=<NUM> / at com.shop.order.OrderService.load(OrderService.java:84) / at com.shop.api.OrderController.get(OrderController.java:45)` | Order lookup fails in the order service; verify data existence and identifier mapping. |
| 2 | 1 | 5 | `ConnectionTimeout request_id=<UUID> / at com.shop.inventory.InventoryClient.fetch(InventoryClient.java:61) / at com.shop.order.OrderService.create(OrderService.java:109)` | Inventory client call times out before order creation completes. |

**Evidence limits:** Stack frequency and frames do not establish whether the inventory timeout is caused by network, dependency saturation or client timeout configuration.
