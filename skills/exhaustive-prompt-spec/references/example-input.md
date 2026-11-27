Product idea: neighborhood skills and workshops directory.
Users: residents searching for classes and community workshops.
Primary task: find an upcoming listing by title, category or neighborhood.
Secondary task: open a listing detail view and share its link.
Maintainer workflow: listings are reviewed and committed as JSON by the project maintainer.
Data source: checked-in JSON file, no remote service.
Listing fields: id, title, description, category, neighborhood, schedule, contactUrl, published.
Search: case-insensitive title and description matching.
Category filter: one selected category or all categories.
Filters: search and category combine with AND semantics.
Directory route: /.
Detail route: /listing/:id.
Unknown detail ID: display a not-found view.
No result state: explain that no listing matches and provide a clear-filters action.
Loading state: show a concise loading message while the data module loads.
Error state: offer retry if the data import fails.
Accessibility: semantic headings, labeled controls and visible keyboard focus.
Responsive behavior: single-column layout below 640px.
Privacy: no user accounts, analytics or visitor tracking.
Stack preference: TypeScript, React, Vite and plain CSS.
Hosting: GitHub Pages under the repository project path.
Delivery rule: every listed file must be complete and have working tests; do not add placeholder screens or fake backend calls.
