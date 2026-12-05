# 01 · Skills: how I design them

**Criteria:** Operationalization · Refinement · Judgment

134 skills in the private harness, all written with the agent and reviewed by me. **[`catalog.md`](catalog.md)** lists every work skill and tool skill (anonymized), the MCP servers, APIs and CLIs they use, and the requests from a typical day that they answer.


| Group | Skills | What they cover |
|---|---:|---|
| Work (mobile test automation) | 47 (+3 below) | Run, schedule and diagnose test suites; tickets and docs; PR workflow; walking app flows on a device. Anonymized one-line catalog in [`catalog.md`](catalog.md); the skill files are not published |
| `hackathon-*` | 30 | From choosing an event to delivery: brief, architecture, plan, deploy, video, submission, retro |
| `personal-*` | 26 | One per personal tool console (see [`../03-consoles`](../03-consoles)) plus personal admin |
| `tool-*` | 25 | **One owner per tool**: git, gh, Chrome, Playwright, Maven, adb, Allure, Mongo, ffmpeg, Appium MCP, Copilot review… |
| others | 6 | knowledge wiki, `/learnings`, summarizing, writing requirements for an internal portal, two for a second mobile test framework |

## Design rules (all enforced or documented in the harness)

- **The `description` is the routing.** It loads in every session, so it says *what* and *when*, and names the neighbour skill that owns the adjacent request ("for X use Y"). The *how* goes in the body.
- **Progressive disclosure.** A skill that grows moves detail to `references/<topic>.md` and keeps only the pointer; what several skills share goes to `_shared/`. Nothing is loaded until it is needed.
- **One owner per tool.** Commands, flags and gotchas for a tool live in a single `tool-<name>` skill; domain skills link to it and keep only the decision (what to diagnose, what goes in the PR).
- **Gotchas at the end.** Every skill ends with a table of traps that actually happened, each with its rule. On a failure, that table is read before forming a new hypothesis.
- **Checked on commit.** The pre-commit hook regenerates a catalog page from the skills and blocks the commit when a skill reads a file no other skill writes, or has no plain-language summary.

## Sample

[`learnings-SKILL.md`](learnings-SKILL.md) is a full skill: it turns what happened in a session into proposed edits to rules, skills or scripts, and asks for my OK before applying any of them.

## Public skills

- [`datahub-incident-triage`](https://github.com/gmassello/hindsight/tree/main/.agents/skills/datahub-incident-triage), the method behind a winning hackathon entry. It is portable (`npx skills add gmassello/hindsight`) and was proposed upstream in [datahub-project/datahub-skills#110](https://github.com/datahub-project/datahub-skills/pull/110).
- [`recall/.claude/skills`](https://github.com/gmassello/recall/tree/main/.claude/skills): bootstrap AWS, deploy, record the demo video, and switch the LLM provider.
