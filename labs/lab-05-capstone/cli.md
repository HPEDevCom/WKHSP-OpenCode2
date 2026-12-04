# Lab 05: Capstone (CLI)

Start a **new OpenCode session before Exercise 1**. Exit the previous session with `/quit` or
`Ctrl+C`, then run `opencode` again so the project instructions and agent contracts are reloaded.

The container workspace is `/root/labs`, so use the relative path
`lab-05-capstone/sample-project/` without an extra `labs/` prefix. Start OpenCode and ask the
active session to act as the planner:

```text
Act as the planner described in .opencode/agents/planner.md. Create capstone-plan.md for adding a
CSV export option to lab-05-capstone/sample-project/. Inspect the existing code and tests first.
Include current behavior, impacted files, implementation steps, risks, tests, and measurable
acceptance criteria. Do not edit application code.
```

**Why:** This creates a bounded proposal before implementation and gives the learner a reviewable
artifact.

Ask OpenCode to review the plan:

```text
Read capstone-plan.md. Check the path, current behavior, impacted files, risks, tests, and
acceptance criteria. If it is incomplete or inconsistent, revise the plan and explain why. Do not
edit application code during the review.
```

Review and approve the plan explicitly. Then ask the active session to act as the implementer:

```text
I approve capstone-plan.md. Act as the implementer described in .opencode/agents/implementer.md.
Execute only the approved plan, add tests, and run focused verification. Stop if the plan is
ambiguous or contradictory. Do not commit or push.
```

**Why:** The approval is the human control gate; the final review records evidence that the agent
implemented the requested scope and verified it.

Use the dependency-free verification command:

```bash
python3 -m unittest discover -s lab-05-capstone/sample-project -p 'test_*.py'
```

Show the final diff and explain the instruction → plan → approval → implementation → review path.

Finally ask OpenCode to verify the checkpoint:

```text
Verify the Lab 5 checkpoint using file inspection and command output. Read capstone-plan.md and
capstone-review.md. Confirm plan review, explicit approval, scope-constrained implementation,
passing tests, planned versus actual changes, and no commit or push. Do not create or modify files.
```
