# 02 · Governance by design: what the agent may publish

**Criteria:** Judgment · Evaluation · Refinement · Operationalization

**Risk.** An agent with shell access can commit and push under the wrong identity, or to a client's repository.

**Decision.** Deny by default. [`claude-git-guard`](claude-git-guard) is a `PreToolUse` hook on every Bash call. It allows `git commit` and `git push` only when **every** remote of the repo is in an allow-list of personal namespaces **and** the commit email is the personal one (redacted here as `<personal-email>`). Anywhere else the agent stages the change and hands me the exact command to run myself.

**Tradeoff, accepted on purpose.** One manual command on client repositories, in exchange for zero commits or pushes by the agent under the wrong identity.

## Evaluated, then hardened

The first version (`dc1e014`, 2026-09-26) was probed for bypasses. Three days later (`cde5d7f`, 2026-09-29) it:

- validates every segment of a compound command, each with its own `-C`;
- resolves git aliases;
- denies a push to a raw URL, `-c user.*`, `GIT_AUTHOR_*` / `GIT_COMMITTER_*`, a foreign `--author`, and `git config` / `git remote add` in the same command.

Six commits so far. The guard decides from the command text, and the rules in [`../01-harness/global-rules.md`](../01-harness/global-rules.md) document how to work with it rather than around it.

## Related rules (same file)

- Credentials are inspected by **name** only (`env | cut -d= -f1`), never by value. A masking `sed` was rejected after noticing that it fails silently on BSD and prints the secret.
- A skill or script that wraps an external endpoint is tested with a real but **harmless** call (a mock, a GET, or a reversible create) before the plan is closed.
- A new or changed MCP server is tried in an isolated session before the config is touched (see [`../05-mcp`](../05-mcp)).
