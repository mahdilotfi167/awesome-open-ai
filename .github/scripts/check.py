"""Check the README format; with --repos, also check that listed repositories are still alive."""
import datetime
import json
import pathlib
import re
import subprocess
import sys

readme = pathlib.Path("README.md").read_text()
entry = re.compile(r"- \[(.+?)\]\(https://github\.com/([\w.-]+/[\w.-]+)\) - (.+\.) `[^`]+`( \(source-available\))?")
errors, repos = [], []

body = readme.split("\n## Contents\n")[1].split("\n## Contributing\n")[0]
contents, *sections = body.split("\n## ")
titles = []
for section in sections:
    title, *lines = section.strip().split("\n")
    titles.append(title)
    names = []
    for line in filter(None, lines):
        match = entry.fullmatch(line)
        if not match:
            errors.append(f"Bad entry format: {line}")
            continue
        names.append(match[1].lower())
        repos.append(match[2])
        if len(match[3].split()) > 25:
            errors.append(f"Description over 25 words: {match[1]}")
    if names != sorted(names):
        errors.append(f"Not in alphabetical order: {title}")

if re.findall(r"- \[(.+?)\]\(#", contents) != titles:
    errors.append("Contents doesn't match the sections")
for repo in {r for r in repos if repos.count(r) > 1}:
    errors.append(f"Listed twice: {repo}")

if "--repos" in sys.argv:
    fields = "nameWithOwner isArchived pushedAt"
    query = "".join(
        'r{}: repository(owner: "{}", name: "{}") {{ {} }}'.format(i, *repo.split("/"), fields)
        for i, repo in enumerate(repos)
    )
    result = subprocess.run(["gh", "api", "graphql", "-f", f"query={{{query}}}"], capture_output=True, text=True)
    data = json.loads(result.stdout)["data"]
    cutoff = (datetime.date.today() - datetime.timedelta(days=365)).isoformat()
    for i, repo in enumerate(repos):
        info = data[f"r{i}"]
        if not info:
            errors.append(f"Not found: {repo}")
        elif info["isArchived"]:
            errors.append(f"Archived: {repo}")
        elif info["nameWithOwner"].lower() != repo.lower():
            errors.append(f"Moved: {repo} -> {info['nameWithOwner']}")
        elif info["pushedAt"] < cutoff:
            errors.append(f"No push in 12 months: {repo}")

print("\n".join(errors) or f"{len(repos)} entries OK")
sys.exit(bool(errors))
