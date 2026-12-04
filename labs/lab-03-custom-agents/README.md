# Lab 03: Create Custom OpenCode Agents

## Objective

Create two focused OpenCode agents with distinct responsibilities, permissions, and outputs.

## Introduction: why create custom agents?

Project instructions give every session a shared baseline. Custom agents go one step further: they
package a repeatable role with its own purpose, operating rules, and tool boundaries. A planner can
inspect a repository and propose work without editing it. An implementer can make changes, but only
after a learner has reviewed and approved the plan.

This separation makes an agent workflow easier to understand and safer to operate. It also shows an
important distinction: a custom agent is not a new model. Both agents use the simple model already
configured for the workshop; the agent definition controls the role and permissions.

## Important: client agents versus callable subagents

The files created in this lab define agents that are selected by the OpenCode client. They are not
automatically callable by the primary agent through its internal task/subagent tool. The primary
agent may only be able to call built-in subagent types such as `explore` or `general`.

To use `planner`, switch to it in the OpenCode agent picker or address it with `@planner` after
restarting the session. Do not send “use the planner agent” as an ordinary request to the primary
agent and assume that it can invoke the custom agent internally.

## Session setup

After creating the agent files, start a **new OpenCode session** before running the exercises. In
the Web UI, use **New session** or the **+** button; in the CLI, exit with `/quit` or `Ctrl+C` and
run `opencode` again. This reloads the project instructions and gives OpenCode a chance to discover
the project agents.

## Important: this tutorial uses the existing Web session

You do not need, and usually will not have, command-line access while working through the Web UI.
Do **not** try to run `opencode run --agent planner`; that is a separate CLI process and cannot be
started from the chat composer. Use **New session**, the agent picker, or `@planner` in the existing
OpenCode Web UI. If the agent is not available there, ask the active session to follow the planner
contract directly as described below.

**Time estimate:** 35 minutes

## Scenario

The team wants a planning agent that does not edit files and an implementation agent that can
make a small change only after a plan is approved.

This is the OpenCode equivalent of defining specialized custom agents with tailored instructions
and tool boundaries. The files and prompts are original to this tutorial.

## What you will create

- `.opencode/agents/planner.md`
- `.opencode/agents/implementer.md`
- `agent-contract.md` describing each agent's boundary

The planner will return its plan in the conversation. It is intentionally not asked to write a
plan file because its read-only permissions should prevent file creation. The learner will verify
that behavior in the checkpoint.

## Design principle

An agent is a scoped role, not a second model. Both agents can use the simple default model; their
instructions and permissions define how they behave.

## Next lab

Continue to Lab 4 to coordinate the agents as a handoff workflow.
