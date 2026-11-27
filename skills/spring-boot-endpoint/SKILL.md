---
name: spring-boot-endpoint
description: The skill scaffolds a Spring Boot REST feature across controller, service, repository, DTO, mapper, exception handling and tests; use it when adding a Java endpoint or implementing a complete backend resource.
---

## Purpose

Generate a complete layered Spring Boot feature with consistent controller, service, repository, DTO, mapper, exception handling and tests.


## When to use

Use this skill when asked to add a Spring Boot REST endpoint, implement a Java backend feature, scaffold a CRUD resource, or create a controller-service-repository implementation.


## Inputs needed

- Resource name and business behavior.
- Request and response fields with types and validation rules.
- Existing package root and persistence technology when extending a repository.
- Authentication and authorization requirements for the endpoint.


## Step-by-step procedure

1. Inspect existing build files, Java version, package layout, API conventions and test framework.
2. Read `references/layout.md` and match the repository's existing naming and layering conventions.
3. Define request/response DTOs separately from persistence entities and expose only approved fields.
4. Implement a controller that validates input and delegates business behavior to a service.
5. Implement a service that owns transaction boundaries and domain rules.
6. Implement a repository using the project's persistence abstraction and explicit query boundaries.
7. Add a mapper that avoids leaking persistence entities through the API.
8. Add centralized exception mapping with stable error response fields and correct HTTP status codes.
9. Add unit tests for service behavior and web-layer tests for validation, success and error responses.
10. Run the repository's actual formatter, compile and test commands; return only complete files and observed results.


## Exact output format

Return sections in this order: Assumptions, File tree, Complete source files, Tests, Commands and results. Under Complete source files, use one heading per path and include the entire file. Include the controller, service implementation, repository interfaces, DTOs, mapper, domain types, exception handler and tests that the feature requires. Under Commands and results, list exact commands and observed exit codes.


## Edge cases

- Ask for the persistence technology if no existing repository pattern is visible.
- Keep a caller-provided ID out of create DTOs unless the business contract requires client-generated identifiers.
- Distinguish missing resources from validation failures and conflicts.
- Do not create a duplicate exception framework when one exists.


## Do not

- Do not put business rules in controllers.
- Do not return JPA entities directly.
- Do not invent dependencies, package names or authorization policy.


## Worked example summary

A `POST /api/v1/orders` feature accepts a validated customer ID and line items, creates an order in a service transaction, persists it through a repository and returns an order response DTO. Tests cover valid creation, invalid quantity, unknown customer and duplicate idempotency key.
