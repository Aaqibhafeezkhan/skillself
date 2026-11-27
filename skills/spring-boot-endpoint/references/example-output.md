## Assumptions

- The application uses Java 21, Spring Boot 3.3, Spring Security JWT, Spring Data JPA, PostgreSQL and Jakarta Bean Validation.
- An authenticated JWT contains the caller's customer identifier in `customer_id`.
- The generated `ProductEntity` and `ProductRepository` represent the existing catalogue's active products and current unit prices.
- The existing test dependencies include JUnit 5, Mockito and Spring Security's JWT test support.

## File tree

```text
com/acme/shop/orders/api/CreateOrderItemRequest.java
com/acme/shop/orders/api/CreateOrderRequest.java
com/acme/shop/orders/api/OrderResponse.java
com/acme/shop/orders/api/OrderController.java
com/acme/shop/orders/application/OrderService.java
com/acme/shop/orders/application/OrderMapper.java
com/acme/shop/orders/domain/OrderEntity.java
com/acme/shop/orders/domain/OrderItemEntity.java
com/acme/shop/orders/domain/ProductEntity.java
com/acme/shop/orders/persistence/OrderRepository.java
com/acme/shop/orders/persistence/ProductRepository.java
com/acme/shop/orders/error/OrderConflictException.java
com/acme/shop/orders/error/ApiExceptionHandler.java
com/acme/shop/orders/application/OrderServiceTest.java
com/acme/shop/orders/api/OrderControllerTest.java
```

## Complete source files

### `CreateOrderItemRequest.java`

```java
package com.acme.shop.orders.api;

import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Positive;
import java.util.UUID;

public record CreateOrderItemRequest(
    @NotNull UUID productId,
    @Positive int quantity
) {}
```

### `CreateOrderRequest.java`

```java
package com.acme.shop.orders.api;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotEmpty;
import jakarta.validation.constraints.NotNull;
import java.util.List;
import java.util.UUID;

public record CreateOrderRequest(
    @NotNull UUID customerId,
    @NotEmpty List<@Valid CreateOrderItemRequest> items
) {}
```

### `OrderResponse.java`

```java
package com.acme.shop.orders.api;

import java.math.BigDecimal;
import java.time.Instant;
import java.util.UUID;

public record OrderResponse(
    UUID id,
    UUID customerId,
    BigDecimal totalAmount,
    Instant createdAt
) {}
```

### `OrderEntity.java`

```java
package com.acme.shop.orders.domain;

import jakarta.persistence.CascadeType;
import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.OneToMany;
import jakarta.persistence.Table;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.UUID;

@Entity
@Table(name = "orders")
public class OrderEntity {
    @Id
    private UUID id;
    @Column(nullable = false)
    private UUID customerId;
    @Column(nullable = false, unique = true, length = 120)
    private String idempotencyKey;
    @Column(nullable = false, length = 64)
    private String requestDigest;
    @Column(nullable = false, precision = 19, scale = 4)
    private BigDecimal totalAmount;
    @Column(nullable = false)
    private Instant createdAt;
    @OneToMany(mappedBy = "order", cascade = CascadeType.ALL, orphanRemoval = true)
    private List<OrderItemEntity> items = new ArrayList<>();

    protected OrderEntity() {}

    public OrderEntity(UUID id, UUID customerId, String idempotencyKey, String requestDigest, Instant createdAt) {
        this.id = id;
        this.customerId = customerId;
        this.idempotencyKey = idempotencyKey;
        this.requestDigest = requestDigest;
        this.createdAt = createdAt;
    }

    public void addItem(ProductEntity product, int quantity) {
        items.add(new OrderItemEntity(this, product.getId(), quantity, product.getUnitPrice()));
    }

    public UUID getId() { return id; }
    public UUID getCustomerId() { return customerId; }
    public String getIdempotencyKey() { return idempotencyKey; }
    public String getRequestDigest() { return requestDigest; }
    public BigDecimal getTotalAmount() { return totalAmount; }
    public Instant getCreatedAt() { return createdAt; }
    public List<OrderItemEntity> getItems() { return List.copyOf(items); }
    public void setTotalAmount(BigDecimal totalAmount) { this.totalAmount = totalAmount; }
}
```

### `OrderItemEntity.java`

```java
package com.acme.shop.orders.domain;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import jakarta.persistence.Table;
import java.math.BigDecimal;
import java.util.UUID;

@Entity
@Table(name = "order_items")
public class OrderItemEntity {
    @Id
    @GeneratedValue(strategy = GenerationType.UUID)
    private UUID id;
    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "order_id", nullable = false)
    private OrderEntity order;
    @Column(nullable = false)
    private UUID productId;
    @Column(nullable = false)
    private int quantity;
    @Column(nullable = false, precision = 19, scale = 4)
    private BigDecimal unitPrice;

    protected OrderItemEntity() {}

    OrderItemEntity(OrderEntity order, UUID productId, int quantity, BigDecimal unitPrice) {
        this.order = order;
        this.productId = productId;
        this.quantity = quantity;
        this.unitPrice = unitPrice;
    }
}
```

### `ProductEntity.java`

```java
package com.acme.shop.orders.domain;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.Table;
import java.math.BigDecimal;
import java.util.UUID;

@Entity
@Table(name = "products")
public class ProductEntity {
    @Id
    private UUID id;
    @Column(nullable = false)
    private boolean active;
    @Column(nullable = false, precision = 19, scale = 4)
    private BigDecimal unitPrice;

    protected ProductEntity() {}

    public UUID getId() { return id; }
    public boolean isActive() { return active; }
    public BigDecimal getUnitPrice() { return unitPrice; }
}
```

### `OrderRepository.java`

```java
package com.acme.shop.orders.persistence;

import com.acme.shop.orders.domain.OrderEntity;
import java.util.Optional;
import java.util.UUID;
import org.springframework.data.jpa.repository.JpaRepository;

public interface OrderRepository extends JpaRepository<OrderEntity, UUID> {
    Optional<OrderEntity> findByIdempotencyKey(String idempotencyKey);
}
```

### `ProductRepository.java`

```java
package com.acme.shop.orders.persistence;

import com.acme.shop.orders.domain.ProductEntity;
import java.util.UUID;
import org.springframework.data.jpa.repository.JpaRepository;

public interface ProductRepository extends JpaRepository<ProductEntity, UUID> {}
```

### `OrderMapper.java`

```java
package com.acme.shop.orders.application;

import com.acme.shop.orders.api.OrderResponse;
import com.acme.shop.orders.domain.OrderEntity;
import org.springframework.stereotype.Component;

@Component
public class OrderMapper {
    public OrderResponse toResponse(OrderEntity order) {
        return new OrderResponse(order.getId(), order.getCustomerId(), order.getTotalAmount(), order.getCreatedAt());
    }
}
```

### `OrderConflictException.java`

```java
package com.acme.shop.orders.error;

public class OrderConflictException extends RuntimeException {
    public OrderConflictException(String message) {
        super(message);
    }
}
```

### `OrderService.java`

```java
package com.acme.shop.orders.application;

import com.acme.shop.orders.api.CreateOrderRequest;
import com.acme.shop.orders.api.OrderResponse;
import java.util.UUID;

public interface OrderService {
    OrderResponse create(CreateOrderRequest request, String idempotencyKey, UUID principalCustomerId);
}
```

### `OrderServiceImpl.java`

```java
package com.acme.shop.orders.application;

import com.acme.shop.orders.api.CreateOrderItemRequest;
import com.acme.shop.orders.api.CreateOrderRequest;
import com.acme.shop.orders.api.OrderResponse;
import com.acme.shop.orders.domain.OrderEntity;
import com.acme.shop.orders.domain.ProductEntity;
import com.acme.shop.orders.error.OrderConflictException;
import com.acme.shop.orders.persistence.OrderRepository;
import com.acme.shop.orders.persistence.ProductRepository;
import jakarta.persistence.EntityNotFoundException;
import java.math.BigDecimal;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.time.Instant;
import java.util.HexFormat;
import java.util.Map;
import java.util.UUID;
import java.util.function.Function;
import java.util.stream.Collectors;
import org.springframework.security.access.AccessDeniedException;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
public class OrderServiceImpl implements OrderService {
    private final OrderRepository orders;
    private final ProductRepository products;
    private final OrderMapper mapper;

    public OrderServiceImpl(OrderRepository orders, ProductRepository products, OrderMapper mapper) {
        this.orders = orders;
        this.products = products;
        this.mapper = mapper;
    }

    @Override
    @Transactional
    public OrderResponse create(CreateOrderRequest request, String idempotencyKey, UUID principalCustomerId) {
        if (!request.customerId().equals(principalCustomerId)) {
            throw new AccessDeniedException("Customer does not match authenticated principal");
        }
        if (idempotencyKey == null || idempotencyKey.isBlank() || idempotencyKey.length() > 120) {
            throw new IllegalArgumentException("Idempotency-Key must contain 1 to 120 characters");
        }
        String digest = digest(request);
        var existing = orders.findByIdempotencyKey(idempotencyKey);
        if (existing.isPresent()) {
            OrderEntity order = existing.get();
            if (!order.getRequestDigest().equals(digest)) {
                throw new OrderConflictException("Idempotency key was already used with a different request");
            }
            return mapper.toResponse(order);
        }
        Map<UUID, ProductEntity> productById = request.items().stream()
            .map(CreateOrderItemRequest::productId).distinct()
            .map(id -> products.findById(id).orElseThrow(() -> new EntityNotFoundException("Product not found: " + id)))
            .collect(Collectors.toMap(ProductEntity::getId, Function.identity()));
        OrderEntity order = new OrderEntity(UUID.randomUUID(), principalCustomerId, idempotencyKey, digest, Instant.now());
        BigDecimal total = BigDecimal.ZERO;
        for (CreateOrderItemRequest item : request.items()) {
            ProductEntity product = productById.get(item.productId());
            if (!product.isActive()) {
                throw new EntityNotFoundException("Product is not active: " + item.productId());
            }
            order.addItem(product, item.quantity());
            total = total.add(product.getUnitPrice().multiply(BigDecimal.valueOf(item.quantity())));
        }
        order.setTotalAmount(total);
        return mapper.toResponse(orders.save(order));
    }

    private String digest(CreateOrderRequest request) {
        String canonical = request.customerId() + "|" + request.items().stream()
            .map(item -> item.productId() + ":" + item.quantity()).sorted().collect(Collectors.joining("|"));
        try {
            byte[] value = MessageDigest.getInstance("SHA-256").digest(canonical.getBytes(StandardCharsets.UTF_8));
            return HexFormat.of().formatHex(value);
        } catch (NoSuchAlgorithmException exception) {
            throw new IllegalStateException("SHA-256 is unavailable", exception);
        }
    }
}
```

### `OrderController.java`

```java
package com.acme.shop.orders.api;

import com.acme.shop.orders.application.OrderService;
import jakarta.validation.Valid;
import java.net.URI;
import java.util.UUID;
import org.springframework.http.ResponseEntity;
import org.springframework.security.core.annotation.AuthenticationPrincipal;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.validation.annotation.Validated;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestHeader;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@Validated
@RequestMapping("/api/v1/orders")
public class OrderController {
    private final OrderService service;

    public OrderController(OrderService service) {
        this.service = service;
    }

    @PostMapping
    public ResponseEntity<OrderResponse> create(
        @Valid @RequestBody CreateOrderRequest request,
        @RequestHeader("Idempotency-Key") String idempotencyKey,
        @AuthenticationPrincipal Jwt jwt
    ) {
        UUID customerId = UUID.fromString(jwt.getClaimAsString("customer_id"));
        OrderResponse response = service.create(request, idempotencyKey, customerId);
        return ResponseEntity.created(URI.create("/api/v1/orders/" + response.id())).body(response);
    }
}
```

### `ApiExceptionHandler.java`

```java
package com.acme.shop.orders.error;

import jakarta.persistence.EntityNotFoundException;
import org.springframework.http.HttpStatus;
import org.springframework.http.ProblemDetail;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.ResponseStatus;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class ApiExceptionHandler {
    @ExceptionHandler(OrderConflictException.class)
    @ResponseStatus(HttpStatus.CONFLICT)
    public ProblemDetail handleConflict(OrderConflictException exception) {
        return ProblemDetail.forStatusAndDetail(HttpStatus.CONFLICT, exception.getMessage());
    }

    @ExceptionHandler(EntityNotFoundException.class)
    @ResponseStatus(HttpStatus.NOT_FOUND)
    public ProblemDetail handleNotFound(EntityNotFoundException exception) {
        return ProblemDetail.forStatusAndDetail(HttpStatus.NOT_FOUND, exception.getMessage());
    }
}
```

### `OrderServiceTest.java`

```java
package com.acme.shop.orders.application;

import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.verifyNoInteractions;

import com.acme.shop.orders.api.CreateOrderItemRequest;
import com.acme.shop.orders.api.CreateOrderRequest;
import com.acme.shop.orders.persistence.OrderRepository;
import com.acme.shop.orders.persistence.ProductRepository;
import java.util.List;
import java.util.UUID;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.access.AccessDeniedException;

@ExtendWith(MockitoExtension.class)
class OrderServiceTest {
    @Mock OrderRepository orders;
    @Mock ProductRepository products;
    @Mock OrderMapper mapper;
    @InjectMocks OrderServiceImpl service;

    @Test
    void rejectsCustomerOutsidePrincipalBeforeRepositoryAccess() {
        UUID requestedCustomer = UUID.randomUUID();
        UUID principalCustomer = UUID.randomUUID();
        CreateOrderRequest request = new CreateOrderRequest(requestedCustomer,
            List.of(new CreateOrderItemRequest(UUID.randomUUID(), 1)));
        assertThrows(AccessDeniedException.class, () -> service.create(request, "key-01", principalCustomer));
        verifyNoInteractions(orders, products, mapper);
    }
}
```

### `OrderControllerTest.java`

```java
package com.acme.shop.orders.api;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import com.acme.shop.orders.application.OrderService;
import java.math.BigDecimal;
import java.time.Instant;
import java.util.List;
import java.util.UUID;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.oauth2.jwt.Jwt;
import org.springframework.http.HttpStatus;

@ExtendWith(MockitoExtension.class)
class OrderControllerTest {
    @Mock OrderService service;

    @Test
    void returnsCreatedOrderForPrincipalCustomer() {
        UUID customerId = UUID.randomUUID();
        UUID orderId = UUID.randomUUID();
        CreateOrderRequest request = new CreateOrderRequest(customerId,
            List.of(new CreateOrderItemRequest(UUID.randomUUID(), 1)));
        OrderResponse response = new OrderResponse(orderId, customerId, new BigDecimal("12.50"), Instant.parse("2026-11-27T10:00:00Z"));
        Jwt jwt = Jwt.withTokenValue("token-value").header("alg", "none").claim("customer_id", customerId.toString()).build();
        when(service.create(request, "key-01", customerId)).thenReturn(response);
        OrderController controller = new OrderController(service);
        var result = controller.create(request, "key-01", jwt);
        assertEquals(HttpStatus.CREATED, result.getStatusCode());
        assertEquals(response, result.getBody());
        verify(service).create(request, "key-01", customerId);
    }
}
```

## Tests

- Service rejects customer IDs that do not belong to the JWT principal before repository access.
- Controller returns 201 and passes the principal customer ID to the service.
- Add repository integration tests in the existing project test module for idempotent replay, payload mismatch, inactive products and transaction rollback.

## Commands and results

Run `./mvnw test` and `./mvnw verify` from the repository root. Record actual exit codes after execution.
