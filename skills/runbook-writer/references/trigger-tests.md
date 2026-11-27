# Trigger tests

## Should activate

1. "runbook-writer: The skill writes AIOps runbooks for a specific alert with symptoms, impact, exact diagnosi" — directly requests this workflow.
2. "Write a runbook writer from this operational input." — names the requested artifact.
3. "Use runbook-writer to process these logs or requirements." — explicitly invokes it.
4. "Apply the runbook writer workflow and give me the full output." — matches the procedure.
5. "Return the exact runbook writer structure for this incident." — asks for the defined format.

## Near misses

1. "Explain runbook writer as a concept." — requests a definition only.
2. "Suggest a new programming language." — unrelated advisory request.
3. "Write a fictional scene about an outage." — unrelated creative task.
