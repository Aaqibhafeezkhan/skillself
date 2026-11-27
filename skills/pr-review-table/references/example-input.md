# Input

Diff: checkout customer lookup

```diff
diff --git a/src/checkout.py b/src/checkout.py
index 5a31a77..90bc4af 100644
--- a/src/checkout.py
+++ b/src/checkout.py
@@ -18,8 +18,10 @@ def complete_checkout(order_id, customer_id):
     order = orders.get(order_id)
     if order is None:
         raise OrderNotFound(order_id)
-    customer = customers.get(customer_id)
-    if customer is None:
-        raise CustomerNotFound(customer_id)
+    customer = customers.get(customer_id)
+    customer_email = customer.email.lower()
+    if not customer_email:
+        raise InvalidCustomerEmail(customer_id)
     payment = payments.authorize(order.total, customer_email)
     return receipts.create(order, payment)
```

The customer store returns `None` for deleted or unknown customers. `CustomerNotFound` is part of the checkout API contract. The new test covers a valid customer but not a missing customer. The affected method handles online card checkout and is called for every submitted order.
