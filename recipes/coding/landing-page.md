---
title: Build a responsive landing page
category: Coding
status: draft
last_verified: null
---

# Build a responsive landing page

Turn a short event brief into a page where visitors can find the next repair session and decide what to bring.

## Setup

Follow the [skill setup and privacy notes](../README.md#set-up-the-frontend-skills) for Taste Skill, Anthropic Frontend Design and Vercel Web Interface Guidelines. Start in a project you can already preview locally. Identify its home page file and preview command.

## Try it

Send these prompts in order in the same conversation. Pause after the first to approve the direction. Both design skills can choose a visual style, so give the second one a settled brief.

**1. Choose a direction with Taste Skill.**

```text
Use design-taste-frontend to propose a layout for Fix Night, a free
bicycle repair session for first-time riders. Thursday, 6–8 pm,
Oak Library courtyard. Bring your bike and a spare tube. Tools provided.
The main action is “What to bring”, linking to the checklist on this page.
Describe the first phone screen, type hierarchy and one visual detail
drawn from bike repair. Use local assets only. Stop for approval.
```

**2. Hand the approved direction to Anthropic Frontend Design.**

```text
Use frontend-design to implement the approved direction on the home
page using the existing stack. Keep the approved facts and labels.
Use a real anchor for the checklist. If an idea conflicts with the
project's design system, keep the existing component and explain why.
Preview locally and report the changed file paths.
```

**3. Give Vercel's reviewer those paths.**

```text
Use web-design-guidelines on the changed files you just listed.
Report file:line findings. Fix confirmed issues, preserving the approved
direction. Recheck the affected files and list anything still unresolved.
```

## Check the result

At 375 and 1280 pixels wide, check that the time and location are readable without horizontal scrolling. Tab to “What to bring” and press Enter. The checklist should be visible below any sticky header and distinguish what riders bring from what the organizers supply. If the heading is obscured, adjust the anchor scroll offset and repeat.

## Verification

Draft. The three-skill handoff, rendered layouts and keyboard navigation still need testing.
