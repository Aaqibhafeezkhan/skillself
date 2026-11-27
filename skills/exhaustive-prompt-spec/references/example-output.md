## Product goal

Build a responsive directory where residents can search local classes and community workshops.

## Users and roles

- Visitor: search, filter, open listing details and share a listing.
- Maintainer: edits the checked-in listing catalogue through version control.

## Stack and rationale

Use TypeScript, React, Vite and plain CSS. Static JSON is sufficient for the supplied scope; do not add a backend.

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

- `/`: searchable listing directory with category filters and result cards.
- `/listing/:id`: listing details. Unknown IDs show a not-found state.

## Component behavior and states

Search is case-insensitive and trims outer whitespace. Category and search filters combine with AND semantics. The page includes loading, empty, error and success states. Clear filters restores all published listings.

## Data model

`Listing` has `id`, `title`, `description`, `category`, `neighborhood`, `schedule`, `contactUrl` and `published`. IDs are unique; links use HTTPS.

## API contracts

No network API is required. Export validated read-only listing data from the data module.

## Validation and business rules

Do not render unpublished entries. Reject duplicate IDs, invalid categories and malformed contact URLs.

## Edge cases

Handle zero listings, no filter matches, duplicate IDs, malformed links and unknown detail IDs.

## Accessibility and responsive behavior

Use semantic headings, associated labels, visible focus, keyboard-operable controls and a single-column layout below 640px.

## Security and privacy

Do not collect visitor identity or render listing text as HTML. Validate outbound HTTPS links.

## Tests and acceptance criteria

Test filters, empty states, invalid data and unknown IDs. Confirm keyboard use and narrow viewport behavior.

## Hosting and deployment

Build with `npm run build` and deploy the generated Vite output to GitHub Pages with the exact project base path.

## Hard rules

Do not add a backend, tracking, placeholder actions, fake content or incomplete files.

## Definition of done

All tests pass, all states work and the deployed page loads at its project URL.
