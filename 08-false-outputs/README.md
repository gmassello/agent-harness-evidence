# 08 · Tools that answer wrong without failing

**Criteria:** Evaluation · Refinement · Operationalization

I run a token-saving proxy that rewrites shell commands and filters their output. In some cases it returned a **plausible but false** answer instead of an error, which is worse than failing: the agent believes it.

Each case was caught by checking against a second source, and then written into [`false-outputs-table.md`](false-outputs-table.md), the table that every session loads, translated to English. It has 15 rows, and each one gives the symptom and the reliable way to read the real value. Examples:

| Command | What it returned | Caught by |
|---|---|---|
| `diff` | "Files are identical" for files that differed | the same command run without the proxy |
| `grep` with parentheses | 0 matches for a line that exists | reading the known line with `sed -n 'Np'` |
| `git log` in a pipe | 9 commits counted out of 42 | the same command run without the proxy |
| `git diff > x.patch` | a summary instead of the patch | the first line must be `diff --git` |
| `aws ...` | the data's schema instead of its values | the same command run without the proxy |

## The general rule it produced

> A comparison that says "no changes" proves nothing until you see that it compared something.

Before diffing two JSON files, print their real keys and one sample row: reading guessed fields gives `None == None`, which reports zero differences over fields that don't exist. The same rule caught a JavaScript canonicalization bug: `JSON.stringify(r, Object.keys(r).sort())` empties nested objects, so different rows compare equal.

I applied it while building this repo. A Jira query first returned 0 issues in every category. Instead of reporting "0", I checked authentication, found a 401, fixed it, and got 760.
