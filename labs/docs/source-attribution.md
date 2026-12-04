# Source and adaptation note

This HackShack tutorial is an original OpenCode adaptation inspired by Microsoft Learn's module:

**Configure GitHub Copilot instructions and create custom agents**  
<https://learn.microsoft.com/en-us/training/modules/configure-customize-github-copilot-visual-studio-code/>

The source module covers instruction files, prompt files, custom agents, agent handoffs, and a
multi-step coding exercise. This tutorial does not reproduce Microsoft's text, UI instructions,
assessment, or code. It rewrites those concepts for OpenCode, the HackShack split-screen
environment, and simple free models.

## Concept mapping

| Source concept | OpenCode/HackShack adaptation |
|---|---|
| Copilot instructions | Project `AGENTS.md` instructions |
| Prompt files | `.opencode/commands/*.md` reusable commands |
| Custom Copilot agents | `.opencode/agents/*.md` scoped agents |
| Agent handoffs | Explicit planner → learner approval → implementer workflow |
| C# exercise | Small Python service with deterministic tests |
| Copilot model configuration | Default simple free model; provider configuration is optional after the lab |

## Content boundary

Use the Microsoft page as a public conceptual reference and attribution source. Keep the lab
narrative, prompts, sample project, and acceptance checks original to HackShack.
