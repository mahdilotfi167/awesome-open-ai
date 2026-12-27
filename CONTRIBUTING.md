# Contributing

Thanks for helping. You can contribute in two ways.

## Suggest a tool

[Open an issue](https://github.com/mahdilotfi167/awesome-open-ai/issues/new?template=suggest-tool.yml) with the repository link. That's all you need to do.

## Add it yourself

1. Check that the tool meets the [criteria](AGENTS.md#criteria) and isn't already listed. In short: AI is central to it, its source is public under a license, it's maintained and it's documented.
2. Add one line to `README.md`, in alphabetical order within its section:

   ```markdown
   - [Name](https://github.com/owner/repo) - What it does, in one sentence of at most 25 words. `SPDX-ID`
   ```

   See the [entry format](AGENTS.md#entry-format) and [placement rules](AGENTS.md#placement) for details.
3. Run `python3 .github/scripts/check.py`.
4. Open a pull request with one tool per pull request.

Using a coding agent? Point it at [AGENTS.md](AGENTS.md) and give it the repository link.

You may submit your own project. It's judged by the same criteria.

## Report a problem

For a dead link, a license change or a wrong description, [open an issue](https://github.com/mahdilotfi167/awesome-open-ai/issues/new?template=report-problem.yml) or a pull request.
