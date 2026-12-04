# Lab 05: Capstone — Plan, Build, Review, Test

## Objective

Use project instructions and custom agents to deliver a small, tested feature in a controlled
multi-step workflow.

## Introduction: putting the pattern together

The earlier labs introduced the pieces separately: project instructions establish shared defaults,
custom agent files describe focused roles, and handoffs make approval visible. In this capstone,
you will use those ideas to deliver a small feature without giving an agent an open-ended request.

The exercise is deliberately designed for the simple free model. The learning goal is the
workflow: inspect, plan, review, approve, implement, test, and independently review. The model
does not need GitHub Copilot or a premium provider.

There is one important runtime detail: project agent files may not be registered as callable types
in the current OpenCode session. The lab therefore tells the active agent to follow the planner,
implementer, and reviewer contracts. If an agent is available in the client picker, you may select
it, but the lab remains valid when the primary session performs the role explicitly.

## Session setup

Start a **new OpenCode session before Exercise 1**. In the Web UI, click **New session** or **+**;
in the CLI, exit with `/quit` or `Ctrl+C` and run `opencode` again. This reloads the project
instructions, agent contracts, and artifacts from the earlier labs.

The HackShack tutorial is operated from the existing OpenCode Web session. Do not try to run
`opencode run --agent planner` or `opencode run --agent implementer`; those commands require a
separate terminal process. Use the active session, the agent picker if available, or the explicit
role prompts in the Web instructions.

**Time estimate:** 45 minutes

## Scenario

You are responsible for adding a CSV export option to a small Python service while preserving its
existing behavior and documenting the change.

This capstone is an original Python exercise that applies the same broad progression as the
source module: configure guidance, define specialized agents, coordinate their work, and verify
the result.

## Learner artifact

- code and tests in `sample-project/`
- `capstone-plan.md` (the handoff plan)
- `capstone-review.md`

The plan and review files are created in the workspace root. In the container, `/root/labs` is
already the workspace root, so use `lab-05-capstone/sample-project/` rather than adding another
`labs/` prefix.

## Pass conditions

- The planner identifies the correct files and tests.
- The plan is read and checked before approval.
- The learner approves the plan before implementation.
- The implementer makes a minimal change.
- Existing tests pass and the new behavior is tested. Use the standard-library test command below;
  pytest is not required in the learner container.
- The review reports evidence, assumptions, and any remaining risk.

## Verification command

From the sample project directory, run:

```bash
python3 -m unittest discover -s . -p 'test_*.py'
```

## Completion

After the capstone, learners can configure a different model/provider in OpenCode if their own
work requires it. That configuration is outside this tutorial.
