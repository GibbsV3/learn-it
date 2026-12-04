# Conventional Commits

Learn-it uses Conventional Commits to make the purpose of each commit clear in the Git history. A type at the start of the message identifies the kind of change, which also helps tools generate changelogs and determine version bumps. [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/)

## Message format

```text
type[(scope)][!]: summary

Optional body

Optional footers
```

Start with a lowercase type and add a scope if it helps identify the affected area, such as `lesson-engine`. Follow the prefix with a colon, a space, and a short summary. Leave a blank line before the body and before the footer block. Use the body for context or rationale and footers for details such as `Refs: #42`.

## Commit types

| Type | Use it for | Example |
| --- | --- | --- |
| `feat` | New functionality | `feat(lesson-engine): generate lesson plans` |
| `fix` | Bug fixes | `fix(lesson-engine): handle an empty request` |
| `docs` | Documentation changes | `docs: document commit message conventions` |
| `test` | Test changes | `test(lesson-engine): cover proficiency levels` |
| `refactor` | Internal restructuring that preserves behavior | `refactor(lesson-engine): extract request validation` |
| `perf` | Performance improvements | `perf(lesson-engine): reuse the API client` |
| `style` | Code formatting | `style: format Python imports` |
| `build` | Build system or dependency changes | `build: update Python dependencies` |
| `ci` | CI workflow changes | `ci: validate documentation links` |
| `chore` | Repository housekeeping | `chore: ignore local coverage data` |

For a one-line commit message, use `git commit -m "docs: document commit message conventions"`.

## Breaking changes

For any commit type, mark a breaking change with `!` immediately before the colon, an uppercase `BREAKING CHANGE:` footer, or both. Describe what callers need to update.

```text
feat(lesson-engine)!: require a target proficiency level

Use the target level to choose appropriate learning goals.

BREAKING CHANGE: Callers must include target_proficiency in each lesson request.
Refs: #42
```

## Maintainer overrides

Maintainers can add standing rules to the table below, such as requiring a scope for a service or defining an additional type. They can also record a one-off override in the relevant pull request or issue. Follow the approved override for the commits it covers and use the defaults in this guide for everything else.

| Applies to | Override | Example |
| --- | --- | --- |
