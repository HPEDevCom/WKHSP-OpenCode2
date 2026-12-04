# Lab 04: Chain Agents with Handoffs

## Objective

Use a planner-to-implementer handoff pattern to turn a request into a reviewed, tested change.

## Introduction: why use a handoff?

An agent handoff is a controlled transition between roles. One role studies the request and
produces a bounded plan. A learner reviews that plan and explicitly approves it. A second role then
implements only the approved work and reports test evidence.

This separation matters because planning and editing have different risks. A planner can explore
the repository without changing it. An implementer can make useful changes, but it should not
quietly expand the scope or invent a missing decision. The approval step keeps the learner in
control and makes the workflow visible enough to review afterward.

In this lab, you will practice the pattern with a simple CSV export request. The exercise does not
depend on a premium model or on custom agents being callable through OpenCode's internal task tool.
The active session can follow the planner and implementer contracts directly, while the artifacts
make each handoff stage observable.

**Time estimate:** 35 minutes

## Scenario

A small delivery team separates design from implementation. The planner produces a bounded plan;
the implementer receives that plan and executes only after the learner approves it.

The workflow adapts the source module's agent-handoff idea into an explicit, inspectable approval
gate suitable for a simple model and a shared training environment.

## What you will create

- `handoff-plan.md`
- `handoff-review.md`

## Handoff contract

The planner role must provide: objective, files, steps, risks, tests, and open questions. The
learner reviews this output. The implementer role must not proceed until the plan is explicitly
approved.

## Runtime note

This lab demonstrates the handoff pattern even when custom agent files are not registered as
callable agent types in the current OpenCode session. The prompts below ask the active OpenCode
agent to **act as the planner** or **act as the implementer** using the contracts created in Lab 3.
This is intentional: it keeps the lab runnable with the simple model and does not assume that the
primary agent can invoke `planner` or `implementer` through its internal task tool. If those agents
appear in the client agent picker, you may select them, but do not treat a plain request to the
primary agent as an agent invocation.

## Session setup

Start a **new OpenCode session before beginning Exercise 1**. In the Web UI, click **New session**
or **+**; in the CLI, exit with `/quit` or `Ctrl+C` and run `opencode` again. This reloads the
project instructions and role contracts from the earlier labs.

For the Web tutorial, remain in the OpenCode client. Do not try to run `opencode run --agent
planner` or `opencode run --agent implementer`; those commands require a separate terminal process,
which is not available from the chat composer. Use the active session and the role-contract prompts
below.

## Next lab

Use the same workflow in the Lab 5 capstone.
