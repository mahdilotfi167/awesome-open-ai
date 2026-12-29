# Recipes

Choose a task, try the sample input, then substitute your own. [Browse all tools](../README.md#contents) for other options.

## Coding

These drafts have been checked against the skill instructions. They still need an end-to-end run.

- [Build a responsive landing page](coding/landing-page.md) — take a brief through art direction, implementation and review.
- [Improve form errors](coding/form-errors.md) — pair actionable messages with keyboard and focus checks.
- [Write a useful empty state](coding/empty-state.md) — turn a blank screen into a first step and check when it disappears.

## Set up the frontend skills

Use a coding agent that can load local skills, a disposable project branch and a browser. Each recipe names the folders it needs:

- [Taste Skill](https://github.com/Leonxlnx/taste-skill/tree/main/skills/taste-skill) (`design-taste-frontend`, MIT) and [Taste Copywriting](https://github.com/Leonxlnx/taste-skill/tree/main/skills/taste-copywriting) (`taste-copywriting`, MIT).
- [Anthropic Frontend Design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) (`frontend-design`, Apache-2.0).
- [Vercel Web Interface Guidelines](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) (`web-design-guidelines`, [MIT](https://github.com/vercel-labs/agent-skills#license)).

Download the linked repositories and review the selected folders, including scripts and hooks. Copy each complete skill folder into your agent's project skills directory, naming it after the identifier in parentheses. Keep nested files: Vercel's reviewer reads `references/command.md`. Taste's browser check also needs Node.js and the [upstream setup](https://github.com/Leonxlnx/taste-skill#install). Restart the agent and confirm it can locate each requested skill by name.

Hosted agents may charge for model use and receive prompts, source files or screenshots. Use fictional data, keep secrets out of the workspace and decline optional external asset generation for these examples.

[Contribute a recipe](../CONTRIBUTING.md#contribute-a-recipe) · [Copy the template](_template.md)
