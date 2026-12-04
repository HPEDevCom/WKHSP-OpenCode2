# Lab 04: Chain Agents with Handoffs (CLI)

Start a **new** OpenCode session and ask the active agent to follow the planner contract. In the
CLI, exit the previous session with `/quit` or `Ctrl+C`, then run `opencode` again. Do this before
Exercise 1 so the project instructions and role contracts are reloaded:

The planning step creates a reviewable handoff rather than sending an open-ended implementation
request. Do not assume the primary agent can invoke the custom `planner` agent through its internal
task tool.

```text
Act as the planner described in .opencode/agents/planner.md. Analyze the request: add a CSV export
option to the sample service. Write handoff-plan.md with objective, impacted files, implementation
steps, risks, tests, and open questions. Do not edit application code or create other files.
```

Then ask OpenCode to read and review the plan:

```text
Read handoff-plan.md. Check that it names impacted files, implementation steps, risks, tests, and
open questions. If it is incomplete, revise handoff-plan.md to add the missing sections. Do not edit
application code.
```

Review the result in the conversation, then explicitly approve it:

The approval is a human gate. It confirms that the requested scope, risks, and tests are acceptable
before the active agent is allowed to follow the implementer contract.

```text
I approve handoff-plan.md. Act as the implementer described in .opencode/agents/implementer.md.
Execute only that plan, update tests, and run the focused verification. Stop if the plan requires a
new assumption. Do not commit or push.
```

If OpenCode reports `Unknown agent type: implementer`, continue in the primary session using this
prompt. That message describes an unavailable internal agent type; it does not prevent the active
agent from following the implementer contract.

Finally request `handoff-review.md` with planned versus actual changes, tests, results, and
deviations. Do not treat a failed test as success.

This final report provides evidence that the handoff was followed and that verification actually
ran. Then ask OpenCode:

```text
Verify the Lab 4 checkpoint using file inspection tools. Read handoff-plan.md and handoff-review.md.
Confirm the plan-review-approval-implementation-review sequence, compare planned and actual files,
report the test command and result, list deviations, and confirm no commit or push occurred. Do not
create or modify files while verifying.
```
