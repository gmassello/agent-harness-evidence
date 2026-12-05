# 04 · Subagents

**Criteria:** Judgment · Operationalization

A subagent starts with no context. It gets a narrow role, a short list of tools, and what it must **not** do. Each one below is a file in the harness.

| Subagent | Role | Tools allowed | Explicitly does not |
|---|---|---|---|
| [`personal-competitor-reviewer`](personal-competitor-reviewer.md) (full file) | Reads a hackathon competitor's GitHub repo, judges how strong the entry is, and writes a report plus a list of improvements for my own project. Called by the hackathon skills for competitor review and retro | Read, Grep, Glob, Bash, Agent, Write | Edit either project (read-only), or let three READMEs settle the comfortable conclusion that "no one reaches ours" |
| Work PR reviewer | Exhaustive code review of a PR in any language; writes a findings report ordered by severity | Read, Grep, Glob, Bash, Agent, Write, Edit, read-only MongoDB `find` | Commit, push, or comment, review or merge on the PR: it is read-only by default, and publishing the findings is a separate, confirmed step |
| Work architecture reviewer | Assesses the **architectural** impact of a diff or a branch before merge | Read, Grep, Glob, Bash: **read-only** | Fix anything, or review style, naming or test coverage |
| Work implementation planner | Turns an **already approved** design into a plan of tasks | Read, Grep, Glob, Bash, Write, Skill, TodoWrite | Decide the architecture (that belongs to a separate skill), or review diffs |

The three work subagents are described here but not published.

## How I delegate (from [`../06-harness/global-rules.md`](../06-harness/global-rules.md))

- Every delegation states an explicit goal, because the subagent starts with zero context.
- A verification is delegated with the **raw source**, not the number I already derived, so the subagent doesn't just confirm my reading.
- Background agents that write files are waited for before planning.
