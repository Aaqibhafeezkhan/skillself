# React review checklist

## Security

- [ ] Render untrusted strings as text and avoid unsafe HTML injection.
- [ ] Keep access tokens and secrets out of client bundles and browser storage.
- [ ] Enforce authorization on the server rather than hidden client controls.
- [ ] Validate link destinations and avoid executable URLs from untrusted values.
- [ ] Use safe navigation attributes for external links.

## Performance

- [ ] Check expensive calculations in frequently rendered components.
- [ ] Use stable list keys across inserts and reordering.
- [ ] Split heavy routes or dependencies when bundle evidence justifies it.
- [ ] Avoid duplicate requests caused by unstable effect dependencies.
- [ ] Virtualize long lists only when measured size and interaction justify it.

## Structure

- [ ] Keep component responsibilities narrow and extract shared domain behavior.
- [ ] Type public props and event payloads without broad any types.
- [ ] Make server data and UI state boundaries explicit.
- [ ] Co-locate tests and styles according to repository convention.
- [ ] Use controlled inputs when parent state owns the value.

## Testing

- [ ] Test user-visible behavior instead of private state details.
- [ ] Test keyboard interaction and focus restoration for custom controls.
- [ ] Test loading, empty, error and disabled states.
- [ ] Test form validation and repeated submission behavior.
- [ ] Test responsive behavior at the supported breakpoints.

## Error handling

- [ ] Handle rejected promises with a recoverable visible state.
- [ ] Prevent stale responses from overwriting newer search results.
- [ ] Use error boundaries for independently recoverable regions.
- [ ] Preserve user input when a save request fails.
- [ ] Expose background refresh failures without discarding valid data.
