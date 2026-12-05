# 01 · A harness that learns from its own mistakes

**Criteria:** Interaction · Evaluation · Refinement · Operationalization

A coding agent starts every session from zero, so it repeats the same mistakes. My answer is a versioned harness: global rules, skills, hooks and scripts in a private dotfiles repo (285 commits since 2026-03-13) that every session loads. The files here are copies of the originals, translated to English: the originals are in Spanish, the language I work in. Code is unchanged except for comments and messages.

## Files

| File | What it shows |
|---|---|
| [`global-rules.md`](global-rules.md) | The global instructions every session loads (one line naming client skills removed). Plan first, state assumptions, **define verifiable success criteria before coding and use them as the completion gate**, verify the build before calling a task done, and a long list of rules that each came from a real failure |
| [`claude-learnings-guard`](claude-learnings-guard) | Hook (`UserPromptSubmit` + `SessionStart(compact)`): at 80% of the context window, and again after every compaction, it asks the agent to run the `/learnings` review so lessons are written down before the context is lost |
| [`edit-exact`](edit-exact) | Script born from a repeated failure: several exact text replacements left files half-edited when one was ambiguous. It checks that every replacement matches exactly once **before writing any file**. `python3 edit-exact --test` runs its self-test (CI runs it on every push) |

## How a mistake becomes a rule

`one-off note → rule in global-rules.md → gotcha table at the end of the skill → script`

- The `/learnings` skill ([`../04-skills/learnings-SKILL.md`](../04-skills/learnings-SKILL.md)) reviews the session and proposes where each lesson goes. Nothing is saved without my OK.
- A pre-commit hook regenerates the skill catalog and **blocks the commit** if a skill reads a file that no skill writes, or if a skill has no plain-language summary.
- Rules carry the *why*. Example: "a comparison that says *no changes* proves nothing until you see that it compared something" (see [`../03-false-outputs`](../03-false-outputs)).

## History (private repo, commit id and date)

| Piece | First commit | Commits |
|---|---|---|
| MCP registry (`mcp.json`) | `43f57f7` 2026-03-13 | 13 |
| False-output table (`RTK.md`) | `f09c93b` 2026-07-14 | 31 |
| `claude-learnings-guard` | `c72c787` 2026-09-21 | 2 |
| Catalog pre-commit (`build-catalog.py`) | `3c79f1d` 2026-09-27 | 6 |
| Flow pages pre-commit (`build-flujo.py`) | `44953f8` 2026-10-14 | 11 |
| `/learnings` skill | `721c63c` 2026-10-17 | 4 |
| `edit-exact` | `2b299d1` 2026-11-13 | 1 |

17 commits are dedicated "Learnings" commits; 30 add or fix gotchas.
