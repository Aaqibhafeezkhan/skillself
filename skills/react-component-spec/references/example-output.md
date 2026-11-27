## Component purpose

`DismissibleAlert` displays a status message and optionally lets the user dismiss it.

## Props

| prop | type | required | description |
|---|---|---|---|
| title | `string` | Yes | Short alert heading. |
| message | `string` | Yes | Descriptive status text. |
| variant | `"success" | "warning" | "error"` | No | Visual and textual status variant; defaults to `warning`. |
| dismissible | `boolean` | No | Whether to render the dismiss action; defaults to `true`. |
| onDismiss | `() => void` | Conditional | Called when the user activates dismiss; required when `dismissible` is true. |

## Implementation

```tsx
import { useId, useState } from "react";

type AlertVariant = "success" | "warning" | "error";

export interface DismissibleAlertProps {
  title: string;
  message: string;
  variant?: AlertVariant;
  dismissible?: boolean;
  onDismiss?: () => void;
}

export function DismissibleAlert({
  title,
  message,
  variant = "warning",
  dismissible = true,
  onDismiss,
}: DismissibleAlertProps) {
  const [visible, setVisible] = useState(true);
  const titleId = useId();
  if (!visible) return null;
  return (
    <section className={`alert alert--${variant}`} role="alert" aria-labelledby={titleId}>
      <h2 id={titleId}>{title}</h2>
      <p>{message}</p>
      {dismissible && (
        <button type="button" onClick={() => { setVisible(false); onDismiss?.(); }} aria-label="Dismiss alert">
          Dismiss
        </button>
      )}
    </section>
  );
}
```

## Accessibility behavior

The alert uses a semantic live alert role, a visible heading, and a native button with an accessible name. The button supports native keyboard activation. The status is described in text rather than color alone.

## Tests

```tsx
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, expect, it, vi } from "vitest";
import { DismissibleAlert } from "./DismissibleAlert";

describe("DismissibleAlert", () => {
  it("renders an announced alert and dismisses by keyboard", async () => {
    const user = userEvent.setup();
    const onDismiss = vi.fn();
    render(<DismissibleAlert title="Payment delayed" message="Retry the transfer." onDismiss={onDismiss} />);
    expect(screen.getByRole("alert")).toBeInTheDocument();
    await user.tab();
    expect(screen.getByRole("button", { name: "Dismiss alert" })).toHaveFocus();
    await user.keyboard("{Enter}");
    expect(onDismiss).toHaveBeenCalledTimes(1);
    expect(screen.queryByRole("alert")).not.toBeInTheDocument();
  });

  it("does not render the dismiss button when dismissible is false", () => {
    render(<DismissibleAlert title="Saved" message="Your changes are stored." dismissible={false} />);
    expect(screen.queryByRole("button")).not.toBeInTheDocument();
  });
});
```
