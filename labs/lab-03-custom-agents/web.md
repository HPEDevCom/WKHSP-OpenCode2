# Lab 03: Create Custom OpenCode Agents (Web UI)

This lab translates the custom-agent concept to OpenCode agent files and scoped workflows.

## Before you begin

OpenCode loads agent definitions when a session starts. Complete the file-creation steps, then quit
and restart OpenCode before trying to run the planner. Creating an agent file does not make it
available in the already-running session.

**Callability warning:** `planner` is a client-selectable custom agent, not necessarily a callable
internal subagent type. The primary agent may report that `planner` is unavailable through its task
tool even when `.opencode/agents/planner.md` is valid. That is expected: use the client agent
picker or `@planner` instead.

This tutorial is running inside an existing OpenCode Web session. Do not use CLI commands such as
`opencode run --agent planner`; the Web composer cannot launch a separate CLI process.

## 1. Create the planner agent

**Why:** Separating planning from implementation reduces accidental edits and makes the proposed
work reviewable. The planner is intentionally read-only.

Ask OpenCode:

```
Create .opencode/agents/planner.md for a read-only planning agent.
It must inspect the repository, identify impacted files, propose a small implementation plan,
list risks and tests, and never edit files. Give it a clear description and subagent mode.
```

## 2. Create the implementer agent

**Why:** The implementer has a different responsibility: execute an approved plan, test the
change, and report evidence. Keeping the roles separate makes the boundary explicit.

Ask:

```
Create .opencode/agents/implementer.md for an implementation agent.
It must read the approved plan, make the smallest safe code change, add or update tests, run the
focused test command, and summarize files changed. It must stop and ask if the plan is missing or
ambiguous.
```

## 3. Define the contract

**Why:** A written contract turns agent behavior into something the learner and an instructor can
check. It also prevents vague role descriptions from becoming unsafe or overlapping.

Ask:

```
Create agent-contract.md with a table showing planner and implementer responsibilities, allowed
actions, required inputs, outputs, and stop conditions.
```

Start a new session and ask:

**Why:** OpenCode loads agent definitions when a session starts. This invocation verifies that the
planner is discoverable and respects its read-only boundary.

Click **New session** or the **+** button now. Then select **planner** from the agent picker, or
type `@planner` in the composer, and
send:

```
Plan adding a CSV export option to the sample service. Inspect the repository and return a plan with
the objective, impacted files, implementation steps, risks, tests, and open questions. Do not edit
or create files.
```

**Why:** A custom subagent is invoked through the OpenCode client agent picker or `@planner`; a
plain request to the primary agent does not necessarily switch agent types. The planner's plan
should appear in the conversation, while its edit restriction prevents it from writing a file.

## Checkpoint

Ask the primary OpenCode agent to verify the checkpoint:

```
Verify the Lab 3 checkpoint using file inspection tools only. Confirm that these files exist and are
readable:
- .opencode/agents/planner.md
- .opencode/agents/implementer.md
- agent-contract.md

For each file, report its path and summarize its responsibility. Confirm that planner.md is
configured as read-only and that implementer.md requires an approved plan before editing. Also
confirm that no files under labs/lab-05-capstone/sample-project/ were modified by the planner.
Do not create or modify any files while verifying.
```

The checkpoint passes when the three files are present, the roles are distinct, and the planner
has returned a plan without changing the sample application. If `@planner` is unavailable after a
restart, stop and ask the instructor to check that the file is under `.opencode/agents/`, that the
session is using the HackShack workspace root, and that the agent picker is loading project agents.
Do not ask the primary agent to invoke `planner` through its internal task tool; that is a different
agent mechanism and may only expose built-in subagent types.
