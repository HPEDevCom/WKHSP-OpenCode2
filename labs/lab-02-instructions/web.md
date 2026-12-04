# Lab 02: Configure OpenCode Instructions (Web UI)

This lab is an original OpenCode adaptation of the Microsoft Learn concepts listed in
`labs/docs/source-attribution.md`.

## Introduction: why instructions matter

OpenCode can read and change files, but a general-purpose model does not automatically know the
conventions your project expects. Repeating coding rules, testing expectations, and safety guidance
in every prompt is easy to forget and produces inconsistent results.

In this lab, you will put those expectations in `AGENTS.md` so they apply across sessions. You will
also turn a planning prompt into a reusable OpenCode command. This gives later custom agents a
shared baseline and creates a workflow that is easier to review than an improvised chat request.

The simple free model is enough for this exercise. We are practicing configuration and repeatable
workflow design, not model selection.

## 1. Inspect the sample project

**Why:** Instructions should be grounded in the project they govern. This prompt gives OpenCode
context about the files and likely change points before we write project rules.

In the OpenCode panel, ask:

```
Inspect labs/lab-05-capstone/sample-project/ and summarize its files, purpose, and likely change points.
```

## 2. Create project instructions

**Why:** Repeating coding and safety guidance in every prompt is inconsistent. `AGENTS.md` makes
the rules available to future sessions and gives every agent a shared baseline.

Ask OpenCode:

```
Create AGENTS.md in the workspace root with these project rules:
- Use Python 3.11+ and the standard library unless a dependency is necessary.
- Keep functions small and add type hints to new public functions.
- Add or update tests for behavior changes.
- Never add secrets or customer data.
- Explain assumptions before changing files.
- Run the focused tests after edits and report the command and result.
```

## 3. Create a reusable command

**Why:** A command turns a repeated prompt into a named, reusable workflow. The planning command
also creates a deliberate boundary: inspect and plan first, but do not edit files.

Ask:

```
Create .opencode/commands/plan-change.md with a concise reusable prompt named plan-change.
It should ask OpenCode to inspect the repository, identify files to change, list risks and tests,
and write a plan without editing files.
```

Start a new session so OpenCode reloads the project configuration.

## 4. Compare behavior

**Why:** This tests whether the new instructions and command change the shape of the response. The
review file provides evidence instead of asking learners to rely on intuition.

Run:

```
/plan-change Add a CSV export option to the service.
```

Then ask:

```
Write instruction-review.md summarizing which AGENTS.md rules and plan-change sections you followed.
Do not modify application code.
```

## Checkpoint

Ask OpenCode to verify the checkpoint:

```
Verify the Lab 2 checkpoint. Use file inspection tools to confirm that these files exist and are
readable:
- AGENTS.md
- .opencode/commands/plan-change.md
- instruction-review.md

For each file, report its path, whether it exists, and a one-sentence summary of its contents.
Also confirm that no application files under labs/lab-05-capstone/sample-project/ were modified.
Do not create or modify any files while verifying.
```

The lab is complete when OpenCode reports all three files as present and confirms that the sample
application was not changed during this lab.
