# RTK - Rust Token Killer

Proxy that rewrites every Bash call via a hook (`git status` → `rtk git status`) and filters the output to save tokens. Escape hatch: `rtk proxy <cmd>` runs the raw command.

## Proxy gotchas

`grep -h` over several files returns the proxy's help, and `find ... -not -path` fails silently.

In auto mode, a Bash call rewritten by rtk in the same response as another tool makes the other one fail with `gave no verdict ... changed by a hook`. It is not a denial: repeat that call alone in the next response, unchanged. Anything that needs the classifier (an MCP, a write) does not go in parallel with a Bash call.

The following return a **false answer without warning**, which is worse than failing:

| Command | Returns wrong | How to read it |
|---|---|---|
| `aws ...` | the data schema (`{ arn: string, ... }`) instead of the values | `rtk proxy aws ...` |
| `grep` with parentheses in the pattern | 0 matches even though the line exists | pattern without parentheses, or `rtk proxy grep` |
| `grep` over several files | `N matches in M files` instead of the lines | `rtk proxy grep ...` or python |
| `grep` over one file | the line mangled (key or value eaten) with the correct line number | `rtk proxy sed -n 'Np'` |
| `gh pr diff` / `git diff` | truncated without a marker: what is missing looks like it doesn't exist | `rtk proxy gh pr diff`; cross-check: files in the diff == `changedFiles` from `gh pr view` |
| `git diff > x.patch` | rtk's summary (`1 file changed`, `--- Changes ---`) instead of the patch, and `git apply` afterwards has nothing to apply | `rtk proxy git diff > x.patch`; the first line must be `diff --git` |
| `make` / `pytest` / `python3 -m unittest` | truncated; the `... (N lines truncated)` marker ends up inside the `.log` if redirected, and from unittest the final `Ran N tests` / `OK` / `FAILED` is lost | `rtk proxy make test`; `rtk proxy python3 -m unittest ... > log 2>&1; echo $?` and `grep -E "^Ran \|^OK\|^FAILED\|^ERROR:\|^FAIL:" log` |
| `mvn` | holds the output until it finishes (a `> log` stays at 0 bytes while it runs) and then truncates it inside the file: the `Test ... PASSED/FAILED` lines are lost | `rtk proxy mvn ...`; if already lost, the verdict is in `target/**/testng-results.xml` and in `/tmp/allure-results` |
| `ls -l` | without mode, owner or date (`path 624B`) | `rtk proxy ls -l` |
| `diff` | `[ok] Files are identical` even though the files differ (seen with two briefs that changed one line) | `rtk proxy diff` |
| `curl` / `git show` / `git log` in a pipe | altered bytes (a false `shasum` on an identical PDF) or clipped output (`grep -c` counted 9 commits out of 42) | `rtk proxy <cmd>`, or `git hash-object <file>` against `git rev-parse <ref>:<path>` |
| `<cli> ls` (e.g. `it2 ls` inside `$(...)`) | `Error: 2 unexpected arguments: 'rtk', 'ls'`: it rewrites the subcommand as `rtk ls` | the long subcommand (`it2 session list`) or `rtk proxy` |
| `npm run lint` / `npm test` | `ESLint output (JSON parse failed: EOF ...)` instead of the `node --check` output, and the `tail` of `npm test` empty; the exit code is the real one | `rtk proxy npm run lint > log; echo $?` and `grep -E "^. (pass\|fail)"` over the log of `rtk proxy npm test` |

