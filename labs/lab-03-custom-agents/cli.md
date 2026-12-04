# Lab 03: Create Custom OpenCode Agents (CLI)

## Introduction: why create custom agents?

Project instructions provide shared defaults. Custom agents define focused roles with their own
instructions and permissions. In this lab, the planner proposes work without editing, while the
implementer performs only an approved plan. This separation makes the workflow safer and easier to
review, even though both agents use the same simple free model.

**Important:** These are client-selectable agents. They are not guaranteed to be callable by the
primary agent's internal task/subagent tool. Use the agent picker or `@planner` after restarting;
do not ask the primary agent to invoke `planner` as if it were a built-in subagent type.

From the workspace root:

This creates the project-level location where OpenCode discovers the two custom agents.

```bash
mkdir -p .opencode/agents
```

Create `planner.md` as a read-only planning agent and `implementer.md` as an agent that requires
an approved plan, makes minimal edits, updates tests, and reports verification.

**Why:** The two files model a controlled separation of duties: one agent proposes work and the
other performs only approved work.

Create `agent-contract.md` documenting responsibilities, inputs, outputs, allowed actions, and
stop conditions. Quit and restart OpenCode so it loads the new agent files:

```bash
opencode
```

Select the `planner` agent in the client, or invoke it with `@planner`, then send:

```text
Plan adding a CSV export option to the sample service. Inspect the repository and return a plan with
the objective, impacted files, implementation steps, risks, tests, and open questions. Do not edit
or create files.
```

The plan should appear in the conversation. The planner is deliberately not asked to save a plan
file because its read-only permissions should prevent file creation.

If the primary agent says `planner` is not a valid subagent type, that does not prove the agent file
is invalid. It means the request used the internal task/subagent mechanism. Switch the active client
agent instead. If `planner` is missing from the picker after a restart, ask the instructor to check
the workspace root and project-agent loading.

Then ask the primary agent to verify the checkpoint:

```text
Verify the Lab 3 checkpoint using file inspection tools only. Confirm that .opencode/agents/planner.md,
.opencode/agents/implementer.md, and agent-contract.md exist and are readable. Summarize each file,
confirm the planner is read-only, confirm the implementer requires an approved plan, and confirm
that labs/lab-05-capstone/sample-project/ was not modified. Do not create or modify files.
```
