# Trigger tests

## Should activate

1. "dockerfile-audit: The skill audits Dockerfiles for base-image pinning, non-root execution, package-laye" — directly requests this workflow.
2. "Audit the current dockerfile audit for release readiness." — names the target review.
3. "Use dockerfile-audit on the attached source and report findings." — explicitly invokes the skill.
4. "Please run a dockerfile audit against this implementation." — asks for the defined task.
5. "I need the exact dockerfile audit output for this input." — requests its output contract.

## Near misses

1. "Explain what dockerfile audit means." — asks for a definition, not execution.
2. "Give me general software engineering advice." — lacks the specific input and workflow.
3. "Write a poem about code review." — requests unrelated creative writing.
