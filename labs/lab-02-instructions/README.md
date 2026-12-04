# Lab 02: Configure OpenCode Instructions

## Objective

Create project instructions and reusable prompts that make a simple OpenCode model produce
consistent work for a small Python service.

## Introduction: why instructions matter

An AI coding assistant starts with general behavior. It does not automatically know your team's
coding conventions, testing expectations, or data-handling rules. If you repeat those rules in
every conversation, responses become inconsistent and the guidance is easy to forget.

In this lab, you will move those expectations into the project. `AGENTS.md` provides shared
instructions for OpenCode, while a reusable command packages a planning workflow that you can run
again without rewriting the prompt. The goal is not to make the model more powerful; it is to make
its work more predictable, reviewable, and aligned with the project.

You will use the simple free model already configured in HackShack. The same project instructions
can later guide custom agents in Labs 3–5.

**Time estimate:** 25 minutes

## Scenario

You are joining a team that wants every AI-assisted change to follow the same coding, testing,
documentation, and safety conventions. You will encode those conventions in the project rather
than repeating them in every chat.

This lab adapts the source concept of project instructions and reusable prompt files to OpenCode
configuration files and commands. See `labs/docs/source-attribution.md` for the mapping.

## What you will create

- `AGENTS.md` — project-wide instructions for OpenCode
- `.opencode/commands/plan-change.md` — a reusable planning prompt
- `instruction-review.md` — evidence that the instructions affected the response

## Important model note

This lab uses the default simple free model. It does not require GitHub Copilot models or an API
key. You can configure another provider after the tutorial.

## Next lab

Continue to Lab 3 to create focused custom agents that use these conventions.
