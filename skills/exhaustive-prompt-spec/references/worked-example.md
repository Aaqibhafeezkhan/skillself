# Worked example: neighborhood skill directory

## Product goal

Build a responsive directory where residents can find local classes and community workshops. Visitors browse and filter listings; maintainers update the catalogue through a reviewed JSON file.

## Users and roles

- Visitor: search, filter, open details and share a listing.
- Maintainer: edit the catalogue file through version control. There is no in-app admin role.

## Stack and rationale

Use TypeScript, React, Vite and plain CSS. The data is a checked-in JSON document, so a backend database is unnecessary for this first release.

## Repository file tree

```text
src/App.tsx
src/components/ListingCard.tsx
src/components/FilterBar.tsx
src/data/listings.ts
src/types.ts
src/styles.css
src/main.tsx
public/index.html
tests/listings.test.ts
```

## Screens and routes

- `/`: directory with search, category filter and cards.
- `/listing/:id`: details view; unknown IDs show a not-found state.

## Component behavior and states

- Search updates results as the user types and ignores leading/trailing whitespace.
- Filter options combine with search using AND semantics.
- Cards expose title, category, neighborhood, schedule and detail link.
- Loading state appears only while the data module is imported asynchronously.
- Empty state explains that no listings match and provides a clear-filter action.
- Error state displays a retry action if data loading fails.

## Data model

`Listing` contains `id`, `title`, `description`, `category`, `neighborhood`, `schedule`, `contactUrl` and `published`. The ID is unique; `contactUrl` must be HTTPS.

## API contracts

No network API exists in this release. The data module exports a read-only array of validated `Listing` values.

## Validation and business rules

Unpublished entries never render. Categories must match the declared union. Detail links must point to a known listing ID.

## Edge cases

Duplicate IDs fail validation. An empty catalogue shows the directory empty state. A malformed URL fails the data test.

## Accessibility and responsive behavior

Use semantic headings, labeled search and select controls, visible focus, keyboard-operable links and a single-column layout below 640px.

## Security and privacy

Do not collect visitor identity. Render listing text as text, not trusted HTML. Validate outbound HTTPS URLs.

## Tests and acceptance criteria

Test combined filters, no results, unknown IDs, duplicate IDs, invalid URLs and unpublished records. Verify keyboard navigation and narrow-screen layout manually.

## Hosting and deployment

Build with `npm run build` and publish the Vite output directory to GitHub Pages. The repository must include the matching Pages base path.

## Hard rules

Do not add a backend, tracking scripts, fake content, placeholder actions or unimplemented routes. Every file listed above must be complete.

## Definition of done

All checks pass, the directory and detail route render, empty and error states are covered, and the deployed page loads under its project path.
