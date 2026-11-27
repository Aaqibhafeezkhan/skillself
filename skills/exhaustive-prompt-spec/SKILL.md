---
name: exhaustive-prompt-spec
description: The skill converts a loose product idea into an exhaustive, unambiguous build prompt; use it when asking for a coding-agent spec that covers stack, file tree, screens, states, data, edge cases, accessibility, hosting and hard rules.
---

## Purpose

Turn an incomplete application idea into a build specification that leaves implementation decisions explicit and testable.


## When to use

Use this skill when asked to write a complete app-building prompt, exhaustive coding-agent brief, feature specification, or implementation-ready product prompt.


## Inputs needed

- The product idea and intended users.
- The hosting target when deployment constraints matter.
- Existing stack or repository constraints when the work extends a codebase.


## Step-by-step procedure

1. Extract the users, problem, primary outcomes and explicit constraints from the supplied idea.
2. Identify missing decisions that materially change architecture, behavior or delivery; ask for one missing blocking input rather than inventing it.
3. Select a coherent stack only when the user delegates that decision, and state the rationale and compatibility constraints.
4. Enumerate the exact file tree and assign a responsibility to each file.
5. Specify every screen, route, component, interaction, loading state, empty state, error state and success state.
6. Define data entities, fields, types, relationships, validation rules and API request/response shapes.
7. Specify authentication, authorization, persistence, secrets, logging and failure behavior where applicable.
8. Define accessibility expectations, keyboard behavior, responsive layout and semantic markup.
9. Define edge cases, acceptance criteria, automated tests, hosting target and deployment steps.
10. Add hard rules that forbid placeholders, skipped screens, fake data in production paths and incomplete files.
11. Cross-check the prompt against `references/worked-example.md` and return the finished specification in the exact section order.


## Exact output format

Use these headings in order: Product goal, Users and roles, Stack and rationale, Repository file tree, Screens and routes, Component behavior and states, Data model, API contracts, Validation and business rules, Edge cases, Accessibility and responsive behavior, Security and privacy, Tests and acceptance criteria, Hosting and deployment, Hard rules, Definition of done.


## Edge cases

- When the user has an existing stack, preserve it unless they explicitly request a migration.
- When the hosting provider is unknown and affects the architecture, ask for the provider instead of naming one.
- When payment, identity or regulated data is involved, describe required integrations and boundaries without fabricating credentials or compliance status.


## Do not

- Do not leave a screen or state implicit.
- Do not use placeholder values to fill unknown business rules.
- Do not silently choose an external service when the user has not delegated that decision.


## Worked example summary

A community directory idea becomes a prompt for a small responsive app. The worked example specifies a searchable directory, profile details, filters, empty and loading states, typed API contracts, validation, keyboard operation, tests and a concrete static hosting target.
