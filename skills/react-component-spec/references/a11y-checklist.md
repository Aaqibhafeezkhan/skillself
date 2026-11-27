# React accessibility checklist

## Semantics and names

- Prefer a native element that matches the control's purpose.
- Give every input a programmatic label.
- Give icon-only buttons an accessible name.
- Associate help and error text using `aria-describedby`.
- Preserve a logical heading hierarchy.
- Use link semantics for navigation and button semantics for actions.

## Keyboard

- Ensure every interactive element is reachable by keyboard.
- Preserve native Enter and Space activation behavior.
- Provide visible focus indicators.
- Maintain a logical tab sequence.
- Support Escape to close dismissible overlays when appropriate.
- Return focus to the trigger after closing a dialog.
- Do not create keyboard traps outside modal interactions.

## State and announcements

- Expose expanded, selected, pressed and checked state accurately.
- Use live regions only when a change needs announcement.
- Announce validation errors without moving focus unexpectedly.
- Do not rely on color alone to communicate status.
- Preserve focus when asynchronous content updates.

## Structure and contrast

- Use lists and tables with correct structural elements.
- Ensure text and controls meet applicable contrast expectations.
- Support zoom and reflow without clipping content.
- Avoid redundant or conflicting ARIA attributes.
- Respect reduced-motion preferences.

## Testing

- Query controls by role and accessible name.
- Test keyboard activation and focus order.
- Test disabled and invalid states.
- Test accessible descriptions and live announcements.
- Check at least one narrow viewport and browser zoom scenario.
