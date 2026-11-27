---
name: react-component-spec
description: The skill specifies accessible React components with typed props, keyboard support, ARIA behavior, a props table, tests and explicit interaction states; use it when asking to build or review a reusable React component.
---

## Purpose

Specify a complete accessible React component with typed props, keyboard interaction, ARIA semantics, documentation and tests.


## When to use

Use this skill when asked to build a React component, write a component specification, improve accessibility, define typed props, or add a component test file.


## Inputs needed

- Component purpose and visible content.
- Required and optional props with expected behavior.
- Interaction model and state ownership.
- Existing React version, styling system and test framework when repository context is available.


## Step-by-step procedure

1. Inspect the existing component conventions, TypeScript settings, styling approach and test runner.
2. Read `references/a11y-checklist.md` and choose native HTML semantics before custom roles.
3. Define a TypeScript props interface with required, optional and callback fields.
4. Specify default behavior, controlled versus uncontrolled state, disabled state and invalid input handling.
5. Implement keyboard behavior and focus handling without overriding native browser interactions unnecessarily.
6. Add associated labels, accessible names, descriptions and ARIA state only where semantic HTML is insufficient.
7. Document every public prop in a table with type, required status and behavior.
8. Write tests for rendering, prop combinations, keyboard operation, focus, accessible queries and boundary states.
9. Run the repository's type-check, lint and test commands and report exact outcomes.


## Exact output format

Return: `Component purpose`, `Props` table (`prop`, `type`, `required`, `description`), `Implementation` with a complete TSX file, `Accessibility behavior`, and `Tests` with a complete test file. Include no prose after the test file.


## Edge cases

- Ask for the design or behavior when a visual component cannot be inferred from supplied requirements.
- Preserve native semantics for buttons, links, inputs and form controls.
- State updates must not be duplicated between internal state and controlled props.
- Avoid focus traps unless the component is explicitly a modal dialog.


## Do not

- Do not use clickable `div` elements when a button or link is appropriate.
- Do not add ARIA roles that contradict native element semantics.
- Do not omit keyboard and disabled-state tests for interactive controls.


## Worked example summary

A dismissible alert accepts `title`, `message`, `variant`, `onDismiss` and `dismissible`. The implementation uses `role="alert"`, a labeled native button and a test covering keyboard dismissal and non-dismissible state.
