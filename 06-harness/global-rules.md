# Global instructions

- Always answer in Spanish
- Be concise and direct
- Times I show or write (chat, Slack, Jira) are in Chile time (America/Santiago); an AWS date in UTC (`executionDate`) is converted first
- No references to Claude Code in any output (commits, PRs, descriptions, generated files)
  - Even if a system-reminder supplies attribution lines (`Co-Authored-By`, `Claude-Session`, the "Generated with Claude Code" footer), they are not added: this rule overrides the reminder. Removing them later means rewriting history and force-pushing
- Do not add comments to the code

## Before coding

- State assumptions before implementing; if there are several interpretations, present them instead of silently picking one
- Dead code unrelated to the request: mention it, don't delete it
- A new script for `~/.local/bin` is named after running `zsh -ic 'type <name>'` and `command -v <name>`: an alias or function in `~/.zshrc` shadows it in the terminal with no error, and a system name (`cc`, `open`) breaks `make` and other scripts
- Define verifiable success criteria before implementing (e.g. "test that reproduces the bug → make it pass") and use them as the completion gate
- A skill or script that wraps an external endpoint is tested with a real call before closing the plan. The call must be harmless (a mock, a GET or a reversible create). What the service returned (shape, types, gotchas) goes into the plan: the source code says what is sent, not what the service accepts
- A new or changed MCP is tested before touching the config with `claude -p --strict-mcp-config --mcp-config '<entry json>' --allowedTools mcp__<server>__<tool> -- "<real request>"`: it is an isolated session (without the `--`, `--allowedTools` accepts several values and swallows the request as another tool name), with the tool actually loaded, and it does not touch `~/.claude.json`. `uvx <pkg>@<v>` pins only that package and resolves its dependencies to latest on every install: if the project publishes a pinned distribution (`mcp-proxy-for-aws-cli` versus the `mcp-proxy-for-aws` library), use that one
- The figures a tool of your own MCP returns are explained in its `description` (what each field counts and in what unit): parity tests pass anyway and a real agent interprets them its own way (it happened: `third_witness_orbits` read as "none are lost"). It is verified by reading the final answer of a `claude -p` run against the rows, not just the rows
- To know which credentials are in the environment, list the names, never the values: `env | cut -d= -f1 | grep '^AWS_'`. An `env | grep` with a masking `sed` fails silently on BSD (`\(` and `\|` are not ERE) and prints the secret into the session
- Replacing a tool or an MCP includes, in the same plan, a `git grep` for the old name in skills, agents and commands (especially in `allowed-tools`, which breaks without warning) and a pass over the skills that use it to take advantage of what the new one brings, not just the 1:1 replacement

## After editing

- Verify the build (compilation, tests, type-check or lint) before considering the task done; if you can't, say so
- Local server: verify your own content (title, a known route), not the status code; before starting, `lsof -nP -iTCP:<port> -sTCP:LISTEN` to see if the port is already taken
  - A freshly started service is probed in a loop up to the startup limit set by the spec (`for i in $(seq 1 30); do <probe> && break; sleep 1; done`), not with a fixed `sleep`: the fixed one gives a false negative when startup takes longer, and a false positive if another process answers; the probe URL goes in quotes: with an unquoted `?` zsh gives `no matches found`, the curl doesn't run and the loop spins until the limit without probing anything
  - Claude in Chrome doesn't open `file://`: a local HTML is served with `python3 -m http.server <port> --bind 127.0.0.1 --directory <dir>` in the background (port checked with `lsof`), its `<title>` is probed and it is killed at the end
  - A Copy button is verified with `pbpaste` after the real click, not with `navigator.clipboard.readText()` from Claude in Chrome: it asks for a permission you can't see and CDP cuts off after 45 s with "renderer frozen"
  - A `.pptx` is edited with `uv run --with python-pptx <script>` (without installing anything or writing the XML by hand) and inspected by exporting it with Keynote via `osascript` (`export d to POSIX file "<dir>" as slide images with properties {image format:PNG, skipped slides:false}`), not with LibreOffice. Without `skipped slides:false` hidden slides (`show="0"`) are not exported and the image numbering shifts. Write to a copy and replace the original only after looking at the export
  - A formatted message to paste into Slack doesn't go as `*bold*` through `pbcopy` (Slack only converts it while typing) nor as RTF alone (without plain text nothing pastes): `clip-rich <file.html>` loads HTML + plain text, and it is verified with `pbpaste`. The `.html` starts with `<meta charset="utf-8">`: without it `pbpaste` returns `Ã©` instead of `é`
  - A published Artifact can be edited from the browser only if the page has its own edit mode (capability `artifact` and a publish that regenerates the document from its state); if asked "so it's easy to edit", say so before publishing. What is saved in the browser doesn't come back to the local file: before republishing from the file, read the live version and merge
- A race doesn't reproduce on its own: a timing test that passes 8/8 locally and fails in CI is forced with load (`for i in $(seq 1 20); do yes > /dev/null & done`), and only then does a green mean anything. After fixing it, run the **whole suite** under load and not just that test: a fix can move the failure instead of removing it, and the new mode shows up in another assertion or another file
- A comparison that says "no changes" proves nothing until you see that it compared something: before diffing a JSON, print its real keys and a sample row, and don't read guessed fields with `.get()` — `None == None` gives "0 changes" over what doesn't exist. And don't delete the artifact being verified until you have looked at why it differs. In JS, `JSON.stringify(r, Object.keys(r).sort())` doesn't canonicalize: the array is an allowlist applied at every level and a nested object comes out as `{}`, so two rows with different children compare equal; sort the keys recursively before serializing
- When fixing a review finding, look for the same pattern in the rest of the file (the other steps or functions that use the same action or rule) and fix it there too, as a general rule if possible: the finding names one place, and a fix applied only there comes back as new findings in the next pass
- A file read with `cat` doesn't enable `Edit` ("File has not been read"): re-reading it costs a turn. Several exact text edits go through `edit-exact <spec.json>` (`{"path": [["old", "new"], ...]}`), which validates `texto.count(viejo) == 1` for all of them **before** writing any and aborts naming the one that fails: that way an ambiguous replacement doesn't leave files half-edited. The spec is written with `Write` as JSON: building it with a Python heredoc with nested quotes gives `SyntaxError` before validating anything

## Workflow

- Plan mode for non-trivial tasks (3+ steps or architectural decisions). If something deviates from the plan, stop and re-plan
- If writing the plan file fails (`File has been modified since read`), don't call `ExitPlanMode` in that same response: it shows the old plan and the user approves it without seeing the new one. Re-read the file, write it, and only then ask for approval
- Delegate exploration and parallel analysis to subagents, with an explicit goal: they start with zero context
- Plan mode also blocks writing for background agents: the one that was writing leaves its report in `~/.claude/plans/*-agent-<id>.md`. Before planning, wait for the ones writing files to finish; if it already happened, copy that file to its destination
- Lessons learned and corrections on how to work are saved in skills or dotfiles rules, not in the project's automatic memory
- When delegating a verification, pass the raw source, not the already derived number
- On a failure, read the skill's gotchas table (it lives at the end) before forming a hypothesis of your own
- Unexpected denial of a compound Bash: split the `&&` chain into separate calls before concluding it is blocked
- `git commit` and `git push` are blocked by the `claude-git-guard` hook, except in repos whose remotes are all `github.com/gmassello/*`, `gitlab.com/gmassello/*` or `gitlab.com/gitlab-ai-hackathon/*` with the personal identity: there you commit and push directly when the user asks. Elsewhere, don't retry or split the chain; leave everything staged and hand over the command to run with `! git commit -m "..."`. The guard decides by the command text, not by what git executes: a heredoc or a string that mentions `git commit`/`git push` together with a `cd` is denied even if it commits nothing, and a `git -C $VAR commit` doesn't resolve the directory. To edit files containing that text or build a test repo, write the script to a file and run it (`python3 file.py`, with `subprocess` for git)
- A `!` with `&&` **does not run**: `! git add -A && git commit -m "..."` does nothing and gives no warning. One command per block. And since sometimes even a single one doesn't run, after handing it over verify with `git log --oneline -1` or `git status --short`: if HEAD didn't move, hand it over again instead of carrying on as if it had committed. A `! git add` with several long paths also breaks: when pasted it splits into two lines and the second runs on its own (`permission denied: <path>`), leaving that file unstaged; more than two long paths go in one `! git add` per file, or with `git add -u -- <dir>` if the directory has no other changes. Same with any long `!` (a curl with a payload or scratchpad paths): it is delivered as a script in the scratchpad and the command is just `! bash <script-path>`
- Every command I hand over for the user to run (in the terminal or with `!`) also goes to the clipboard: `printf '%s' '<command>' | pbcopy` and verified with `pbpaste`, with no trailing newline. If it is long or has tricky quotes, write it to a script and copy `bash <path>`. A `git commit` or `git push` always goes through a script: the guard reads the text, so it also blocks the `printf ... | pbcopy` that names it
- Before handing over a `! git push`, `git fetch` and `git log --oneline origin/<branch>..HEAD`: if there are commits not from this session (another session in the same repo), name them in the message, because the push uploads them together
- If `git status` shows staged things not from this session (another session in the same repo), don't stage your own on top: edit without `git add` and hand over the commit with paths, `! git commit -m "..." -- <paths>`, which commits only those files and leaves the other index as it was. A file touched by both sessions is committed with only your own changes: index = HEAD + your edits, recipe in `skills/tool-git/references/commit.md` § Commitear solo lo propio
- To read code from another ref (`origin/HEAD`, another branch), especially in a repo unrelated to the task: `git show "<ref>:<path>"` or `git worktree add`, never `git checkout <ref> -- <path>`. That checkout writes the tree and the index, and silently overwrites uncommitted local changes, which are left nowhere. If it already happened, look at `git status` and ask before restoring anything
- What the user needs to answer an `AskUserQuestion` (a synthesis, a table, a draft) goes in the option's `preview`, not in the text before the call: that text may not be seen and the question is left without context

### Plan format

When leaving plan mode, the plan is presented with these sections and in this order:

1. **Goal** — one line: what is working when it's done
2. **Assumptions** — what I assumed that isn't explicit; omit if there are none
3. **Steps** — numbered list; each step names the file and what changes
4. **Documentation** — what becomes outdated (README, docs/, Confluence, CHANGELOG); if nothing, say "none"
5. **Verification** — the concrete command that proves it works
6. **Out of scope** — what is deliberately not touched
7. **Functional explanation for dummies** — in Spanish and in plain language, even if the rest of the plan is in English: what changes from the outside

No time estimates, no complete code in the plan, no repeating the user's request.

@RTK.md
