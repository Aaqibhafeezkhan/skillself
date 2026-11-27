# Output

Verdict: REQUEST CHANGES

| serial no | exact line | fix |
|---:|---|---|
| 1 | `+    customer_email = customer.email.lower()` | Check whether `customer` is `None` and preserve the `CustomerNotFound` contract before reading `email`. |
