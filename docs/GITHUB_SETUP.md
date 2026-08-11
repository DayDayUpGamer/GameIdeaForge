# GitHub Repository Setup Checklist

These steps are repository settings and cannot be fully encoded in source files.

## Repository metadata

Suggested description:

> Standardize free-form game ideas into reviewable, source-faithful game-design records using a reusable AI Skill.

Suggested topics:

- `game-design`
- `game-development`
- `ai-skill`
- `agent-skills`
- `chatgpt`
- `ai-workflow`

Use `main` as the default branch unless the project has a different convention.

## Features

Recommended:

- Issues: enabled.
- Discussions: optional; useful if community design discussion becomes active.
- Wiki: optional; repository Markdown docs are sufficient for the current scope.

## Security

Recommended repository settings:

- enable private vulnerability reporting;
- enable Dependabot alerts/security updates when available;
- keep GitHub Actions enabled for the validation workflow;
- review third-party workflow changes carefully before merging.

`SECURITY.md` should be the public reporting policy. Sensitive exploit details should not be posted in public issues.

## Branch protection / ruleset

For `main`, consider requiring:

- pull requests before merge;
- the `Validate Skill` status check;
- resolution of review conversations;
- no force pushes;
- no branch deletion.

For a small maintainer-only repository, these can be relaxed initially and tightened once external contributions begin.

## Community profile

The repository includes README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT, and issue/PR templates.

GitHub may treat a code of conduct selected through its built-in template flow differently in the Community Profile checklist. If a Community Profile checkmark is important, review the repository's Community Standards page after publication and, if necessary, replace the project-specific `CODE_OF_CONDUCT.md` with a GitHub-provided template you are prepared to enforce.

## First release

1. Run repository validation.
2. Build `dist/game-idea-forge-skill_v1.4.zip`.
3. Tag the commit with the version in `VERSION` (for example `v1.4.0`).
4. Create a GitHub Release for that tag.
5. Attach `game-idea-forge-skill_v1.4.zip` as the preferred installation artifact.
6. Do not tell users to install GitHub's auto-generated Source code ZIP as the preferred Skill package.

## After publishing

Verify:

- the Actions validation job passes;
- issue forms render correctly;
- the license is detected correctly by GitHub;
- the Security tab exposes the intended vulnerability-reporting path;
- the release asset can be downloaded and uploaded as a Skill;
- repository examples contain no confidential or third-party proprietary content.
