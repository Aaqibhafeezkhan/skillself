Component: DismissibleAlert
Purpose: display an important status message.
Props: title required string; message required string; variant optional success | warning | error; dismissible optional boolean default true; onDismiss required callback when dismissible.
State: visible is internal and starts true.
Behavior: role=alert, close button is keyboard operable, focus stays stable after dismissal, error variant does not rely on color alone.
Disabled state: when dismissible is false, no close button appears.
Visual layout: title first, message second, optional dismiss action aligned after message.
Style: existing CSS module conventions; no component library.
Stack: React 18, TypeScript, Vitest, Testing Library and user-event.
Keyboard: native button Enter and Space activation.
Focus: button has visible focus and normal tab order.
Announcements: status message is exposed by role=alert.
Color: variant has a text label or icon-free text cue.
Props table: document every public prop.
Tests: render each variant, dismiss by keyboard, no close action when non-dismissible.
Tests: verify onDismiss callback is called once.
Tests: verify component unmounts from the rendered tree after dismissal.
Tests: query the dismiss control by role and accessible name.
Tests: no DOM query may depend on CSS class names.
Output: complete TSX component and complete test file.
