# Lab 04: Chain Agents with Handoffs (Web UI)

This lab uses an explicit approval gate to adapt agent handoffs for the HackShack environment.
The workflow is designed to work even when the custom `planner` and `implementer` files are not
registered as callable agent types in the current session.

This is an existing OpenCode Web session. Do not use `opencode run --agent ...`; that is a CLI
command for a separate process and cannot be launched from the Web composer.

## 1. Generate a plan

First click **New session** or the **+** button. Begin Exercise 1 in that new session so OpenCode
reloads the project instructions and agent contracts from Labs 2 and 3.

**Why:** The handoff starts with a structured plan so the next role receives explicit scope, risks,
and tests rather than an ambiguous request. We ask the active agent to follow the planner contract
instead of assuming that it can invoke a custom subagent internally.

Ask the active OpenCode agent:

```
Act as the planner described in .opencode/agents/planner.md. Analyze this request: add a CSV export
option to the sample service. Write the complete handoff to handoff-plan.md with these sections:
objective, impacted files, implementation steps, risks, tests, and open questions. Do not edit
application code or create any other files.
```

If OpenCode reports `Unknown agent type: planner`, continue with the prompt as written. That warning
means the active session cannot invoke the custom agent through its internal task mechanism; the
primary agent can still follow the planner contract and produce the handoff artifact.

## 2. Review the handoff

**Why:** Human review is the control point between proposal and execution. Check the plan before
allowing an implementation agent to edit files.

Ask OpenCode to inspect and review the handoff:

```
Read handoff-plan.md. Check that it names impacted files, implementation steps, risks, tests, and
open questions. If it is incomplete, revise handoff-plan.md to add the missing sections. Do not edit
application code.
```

**Why:** The learner does not need direct filesystem access. OpenCode reads the plan, checks it
against the handoff contract, and either confirms it or repairs the planning artifact.

## 3. Approve explicitly

**Why:** The explicit approval makes the handoff observable and prevents the implementer from
silently extending the planner's scope.

When the review is complete, ask the active OpenCode agent to act as the implementer:

```
I approve handoff-plan.md. Act as the implementer described in .opencode/agents/implementer.md.
Execute only the approved plan, update tests, and run the focused verification. Stop and ask if the
plan requires a new assumption. Do not commit or push.
```

If OpenCode reports `Unknown agent type: implementer`, continue in the primary session using the
same prompt. Do not ask it to invoke the unavailable agent again; the important learning objective
is the explicit approval gate and the separation between the planner and implementer contracts.

## 4. Record the result

**Why:** Comparing planned work with actual work teaches verification and exposes deviations,
failed tests, or assumptions that would otherwise be hidden.

Ask:

```
Act as a reviewer. Read handoff-plan.md and inspect the resulting diff and test output. Create
handoff-review.md with the original objective, planned files, actual files changed, tests run,
results, and any deviation from handoff-plan.md. Do not hide failures.
```

## Checkpoint

Ask OpenCode to verify the complete handoff:

```
Verify the Lab 4 checkpoint using file inspection tools. Read handoff-plan.md and handoff-review.md.
Confirm that the conversation and files show this sequence: plan, review, explicit approval,
implementation, and review. Confirm that handoff-review.md distinguishes planned files from actual
files changed, lists the test command and result, and records deviations or says none were found.
Also confirm that no commit or push was performed. Do not create or modify files while verifying.
```

The checkpoint passes when OpenCode reports evidence for every stage. Do not rely on a learner
visually inspecting the files outside OpenCode.
