---
title: Improve form errors
category: Coding
status: draft
last_verified: null
---

# Improve form errors

Help someone correct a rejected signup without losing the values they already entered.

## Setup

Follow the [skill setup and privacy notes](../README.md#set-up-the-frontend-skills) for Taste Copywriting and Vercel Web Interface Guidelines. Use a local signup form with a name and a required email field. Disable real submissions.

## Try it

Replace `[form file]` with its path. Start with the messages so the review can check where each one appears.

```text
Use taste-copywriting to replace “Invalid input” in [form file].
Write separate messages for missing and malformed email. Give an
example address for the second case. Keep existing validation rules.
Apply the messages next to the field and associate them with the input.

Use web-design-guidelines to review the edited file. Check labels,
keyboard focus, error placement and autocomplete. Report file:line
findings, fix confirmed issues and preserve other entered values.
```

## Check the result

Enter `Sam` as the name. Submit with a blank email, then with `sam@`. Expect focus on the email field and distinct guidance such as “Enter your email address” and “Use an address like sam@example.org”. The name should remain `Sam`. Correct the email to `sam@example.org` and check that the error clears. If browser validation hides the custom message, check which validation handler runs first.

## Verification

Draft. The two-skill run and browser checks are pending.
