---
title: Write a useful empty state
category: Coding
status: draft
last_verified: null
---

# Write a useful empty state

Give first-time visitors to a saved articles page a way to find their first article.

## Setup

Follow the [skill setup and privacy notes](../README.md#set-up-the-frontend-skills) for Taste Copywriting and Anthropic Frontend Design. Use a local project with a saved list and an article browsing page. Find the real browse route before starting.

## Try it

```text
Use taste-copywriting for the saved articles page. Readers save articles
with a button labeled “Save”. Replace “No data” with a short heading,
one sentence explaining Save and a link label for [browse route].
Give me two options and wait for my choice.
```

Pick the option that matches the actual control label. Pass it to the implementation step:

```text
Use frontend-design to implement my chosen copy in [saved list file].
Reuse existing typography and link styles. Show it only after a successful
load with zero saved articles and no active filters. Keep loading, failed
requests and filtered results separate. Preserve the chosen words.
```

## Check the result

Start with an empty list. Expect something like “No saved articles yet. Select Save on an article to read it here.” Follow “Browse articles”, save one and return. The article should replace the message. Filter it out: the first-use prompt should stay hidden. If it returns, check whether the component counts only visible rows.

## Verification

Draft. The copy handoff and transitions between list states still need testing.
