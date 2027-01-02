# Contributing

Thanks for helping. You can suggest a tool, add one yourself or contribute a recipe.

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

## Contribute a recipe

1. Pick a task missing from the [recipe index](recipes/README.md). Copy the [template](recipes/_template.md) into `recipes/<category>/<task>.md` and link it from the index.
2. Follow the [recipe criteria](AGENTS.md#recipes). Include a small example readers can try without private data.
3. Run the recipe from scratch and record the result. If you need help testing, open a draft PR and say which checks remain.
4. Run `python3 .github/scripts/check.py` and check the Markdown links. Include the observed output or a redacted screenshot in your PR.

## Report a problem

For a dead link, a license change or a wrong description, [open an issue](https://github.com/mahdilotfi167/awesome-open-ai/issues/new?template=report-problem.yml) or a pull request.
