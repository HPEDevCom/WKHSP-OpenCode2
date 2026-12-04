# Lab 02: Configure OpenCode Instructions (CLI)

## Introduction: why instructions matter

OpenCode can perform many tasks, but a general-purpose model does not automatically know a
project's coding conventions, testing expectations, or data-handling rules. In this lab, you will
put those expectations in `AGENTS.md` and package a repeatable planning workflow as an OpenCode
command. This makes later agent behavior more predictable and reviewable.

From the workspace root:

These setup commands establish the same project context used by the Web path. The directory holds
the reusable command, while the workspace instructions apply to every later agent.

```bash
ls labs/lab-05-capstone/sample-project
mkdir -p .opencode/commands
```

Create `AGENTS.md` with project rules for Python version, type hints, tests, data safety,
assumptions, and focused verification. Create `.opencode/commands/plan-change.md` with a reusable
planning prompt that forbids edits and requires risks and tests.

**Why:** Project instructions prevent drift between sessions, and the command packages a repeatable
read-only planning step instead of relying on a long prompt copied by hand.

Start a new session:

```bash
opencode
```

Run:

```text
/plan-change Add a CSV export option to the service.
```

Then ask OpenCode to write `instruction-review.md` describing which rules it followed without
changing application code.

Checkpoint:

```bash
test -f AGENTS.md
test -f .opencode/commands/plan-change.md
test -f instruction-review.md
```

Then ask OpenCode to verify the checkpoint rather than relying on the shell commands alone:

```text
Verify the Lab 2 checkpoint without changing files. Inspect and report whether these files exist
and are readable: AGENTS.md, .opencode/commands/plan-change.md, and instruction-review.md.
Summarize each file in one sentence and confirm that no files under
labs/lab-05-capstone/sample-project/ were modified during this lab.
```

The checkpoint passes when OpenCode reports all three files and confirms that the sample application
was not modified.
