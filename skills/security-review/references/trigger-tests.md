# Trigger tests

## Should activate

1. "security-review: The skill performs an OWASP-aligned review of source and configuration for injection," — directly requests this workflow.
2. "Audit the current security review for release readiness." — names the target review.
3. "Use security-review on the attached source and report findings." — explicitly invokes the skill.
4. "Please run a security review against this implementation." — asks for the defined task.
5. "I need the exact security review output for this input." — requests its output contract.

## Near misses

1. "Explain what security review means." — asks for a definition, not execution.
2. "Give me general software engineering advice." — lacks the specific input and workflow.
3. "Write a poem about code review." — requests unrelated creative writing.
