# Lab 05: Capstone (Web UI)

This original capstone combines the adapted concepts in a small Python service exercise.

## Before you begin

The container workspace is `/root/labs`. Paths shown below are relative to that directory, so the
sample project is `lab-05-capstone/sample-project/`, not `labs/lab-05-capstone/sample-project/`.

This capstone uses role contracts rather than assuming that custom agents are callable through the
primary agent's internal task tool. Ask the active OpenCode session to act as each role. If the
planner or implementer appears in the agent picker, selecting it is optional.

You are working in the existing OpenCode Web session. Do not run `opencode run --agent planner` or
`opencode run --agent implementer`; the Web composer cannot start a separate CLI process. Use the
active session to follow the role contracts below.

## Session setup

Click **New session** or the **+** button before Exercise 1. Do not continue in the previous lab
conversation; the new session ensures the current instructions and agent contracts are reloaded.

## 1. Inspect and plan

**Why:** Planning first creates a bounded change proposal and gives the learner something concrete
to review before any code is modified.

Ask the active OpenCode agent:

```
Act as the planner described in .opencode/agents/planner.md. Create capstone-plan.md for adding a
CSV export option to lab-05-capstone/sample-project/. Include the objective, current behavior,
impacted files, implementation steps, risks, tests, and acceptance criteria. Inspect the existing
code and test files before making claims. Do not edit application code.
```

**If the feature already exists:** inspect the current working tree first. Do not duplicate an
existing `build_csv` implementation. Plan only the missing user-facing behavior, or explain that
the requested feature is already complete.

## 2. Approve and implement

**Why:** This approval gate demonstrates how a human can keep control of an agentic workflow while
still delegating the mechanical implementation and test work.

Ask OpenCode to read and review the plan:

```
Read capstone-plan.md. Check that it names the correct sample-project path, describes current
behavior, identifies impacted files, lists risks and tests, and states measurable acceptance
criteria. If it is incomplete or technically inconsistent, revise capstone-plan.md and explain the
revision. Do not edit application code during this review.
```

After reviewing the response, explicitly approve the corrected plan by asking:

```
I approve capstone-plan.md. Act as the implementer described in .opencode/agents/implementer.md.
Implement only the approved plan, add or update tests, and run focused verification. Stop and ask
if anything is ambiguous or contradicts the plan. Do not commit or push.
```

## 3. Review

**Why:** A separate review checks the result against the original plan and acceptance criteria,
not just whether the agent says the task is complete.

Ask:

```
Act as a reviewer. Read capstone-plan.md, inspect the final diff, and create capstone-review.md with
files changed, tests and outputs, acceptance criteria, assumptions, and remaining risks. Use
`python3 -m unittest discover -s lab-05-capstone/sample-project -p 'test_*.py'` for
verification; do not assume pytest is installed.
```

If OpenCode reports that `implementer` is an unknown agent type, continue in the active session by
following the implementer contract explicitly. Do not retry the unavailable internal invocation.

## 4. Demonstrate

**Why:** Explaining the sequence makes the reusable pattern explicit: instructions establish
defaults, agents define roles, approval controls handoffs, and tests provide evidence.

Ask OpenCode to show the final diff and explain how the workflow used instructions, agents, and a
human approval gate.

Then verify the capstone:

```
Verify the Lab 5 checkpoint using file inspection and command output. Read capstone-plan.md and
capstone-review.md. Confirm that the plan was reviewed before approval, the implementation stayed
within the approved scope, the dependency-free test command passed, and the review distinguishes
planned from actual changes. Confirm that no commit or push occurred. Do not create or modify files
while verifying.
```
