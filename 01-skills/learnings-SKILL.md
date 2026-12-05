---
name: learnings
description: "Reviews what was learned in this session and proposes where to save it in dotfiles, and which new piece is worth creating (skill, agent, command, hook, script, MCP) based on what repeats across sessions. Use when closing a long session, before a compaction, or with \"what did we learn\", \"save it for next time\", \"which skill are we missing\". A loose fact that only applies on this machine goes straight into automatic memory, without this skill."
argument-hint: "[topic to narrow down]"
---

Harvests what was learned in this session into `~/Documents/dotfiles`, so the next session starts
already knowing it, and proposes the missing pieces.

If `$ARGUMENTS` has a topic, narrow the analysis to it. If it is empty, look at the whole session.

## Step 0: Read the session

The source is the transcript on disk, not just the context: after a compaction, the old part only
lives there.

```bash
python3 {baseDir}/scripts/senales.py                # most recent session of the cwd
python3 {baseDir}/scripts/senales.py <ruta.jsonl>   # another session
```

It lists the user's requests, their answers to questions, the calls they denied (with what they said),
tool errors, and whether the session was compacted. Every candidate comes from there with evidence, not
from memory.

Without a transcript (Antigravity, or the script says "sin transcript" ("no transcript")), work from the
context and say so in one line; do not fill in what is not there.

## Step 1: What counts as a learning

**In:**

- Something that was hard to discover and was not written down: a gotcha, a false negative, a tool that
  returns a false answer without warning, a step order that avoids a dead end. In the report, a tool
  error followed by a different retry.
- A user correction that changes how to work from now on, not just in this task. In the report, a
  denied call with a comment or an "Other" answer.
- A skill that existed and did not trigger when it should have, or that triggered too often.

**Out:** anything that does not change a future decision: what is already written in the repo (proven
in Step 2, not from memory), what is unrepeatable about this session (a PR, a path, a branch), what the
code or `git log` already tell, what you get for free by opening the file, and tone or format
preferences.

The normal outcome of this filter is **zero or one**. A list of five is almost always an inflated list.
New pieces do not go through this filter: they have their own in Step 3.

## Step 2: Check against the repo

For each candidate, search before proposing it, across the whole repo and not only in the `.md` files:

```bash
git -C ~/Documents/dotfiles grep -n -i "<termino>" -- ':!*.html'
```

One that is already documented is discarded, and you say it was discarded and where it was: that proves
the filter actually ran.

Special case: if the knowledge **was already in a skill but the skill did not trigger**, the fix is not
adding content but touching the `description`, which is the only thing loaded in every session. Propose
the missing trigger phrase, not a new section.

## Step 3: New pieces

Always runs, whether or not there are learnings. Look at repetition across sessions of the same project:

```bash
python3 {baseDir}/scripts/senales.py --ultimas 10
```

It counts Bash commands (first two words), invoked and chained skills, and typed `/x` commands, with
how many sessions each one appears in. Cross it with the requests from Step 0:

| Signal | Piece |
|---|---|
| A 3+ step flow rebuilt from scratch that will come back (another suite, another PR, another repo) | skill |
| The same tool handled with home-grown recipes in two skills, or in none | `tool-<herramienta>` |
| A long delegated analysis that comes back with a verdict, or that clutters the context with reads | agent |
| The user asked for the same thing in different words, or chained the same skills by hand | command |
| A rule that was broken even though it was written down, or a step that only works if it always runs | hook |
| A shell one-liner copied or rewritten several times | script |
| Access to an external system done by hand with curl or the CLI over and over | MCP |
| An artifact that one skill writes and none reads (the "Lo lee" ("Read by") column of `<grupo>.html` says *nadie* ("nobody")) | none: it is a **disconnected** piece, and the fix is adding that file to the `lee` column of the skill that should consume it. A final deliverable (`README.md`, `ci.yml`, the record) is a legitimate orphan |

A piece is proposed when its signal shows up in **2+ sessions or 3+ times in one**. Generic commands
(`sed -n`, `git add`, `python3 -`) are not a signal: look at what that command was doing, not its name.
The piece passes the Step 2 grep (it may exist under another name) and what is lost by not creating it
must be concrete: what will be rebuilt next time.

When in doubt between a new skill and a section in an existing one, the existing one wins: one more
skill competes to trigger against all the ones already there.

## Step 4: Choose the destination

| What was learned | Where it goes |
|---|---|
| Domain know-how, with repeatable steps and clear triggers | new skill: `claude-code/skills/<prefijo>-<verbo>-<objeto>/SKILL.md` |
| A case an existing skill did not cover | row in its `## Gotchas`, or a new section if it is a flow step |
| Gotcha of a specific tool (git, gh, Chrome, Maven, adb…) | `## Gotchas` of `tool-<herramienta>` |
| Detail that would bloat the SKILL.md | `references/<tema>.md` of the skill + pointer `{baseDir}/references/<tema>.md` |
| The same thing two or more skills already repeat | `skills/_shared/<tema>.md`, referenced with `{baseDir}/../_shared/<tema>.md` |
| Judgment criteria delegated whole that come back with a verdict | agent in `claude-code/agents/` |
| Rule about how to work, cross-cutting to every project | `claude-code/CLAUDE.md` |
| Tool that lies, or proxy gotcha | `claude-code/RTK.md` |
| Applies to one repo only | `projects/<nombre>/CLAUDE.md` |
| Applies only on this machine or this directory | a dotfiles skill or rule; in the work repo, always a `work-automation-*` skill. The project's automatic memory is not used |
| Flow worth invoking with a slash | `claude-code/commands/` |
| Something that must always happen, without relying on the model remembering (block, warn, rewrite) | hook: script in `scripts/` + registration in `claude-code/settings.json` |
| Shell command assembled by hand more than once | script in `scripts/` (linked to `~/.local/bin/`) |
| Access to an external system done by hand with curl or the CLI over and over | MCP in `claude-code/mcp.json` |

Skill prefixes in use: `work-automation-*` (work), `personal-*` (own projects), `hackathon-*`
(deadline deliveries), `portal-*` and `tool-*` (handling a tool). A new skill goes into one of those or
justifies why it opens a new one.

## Step 5: Propose and wait

Each candidate, learning or new piece, is first explained **in plain words**: two or three sentences in
plain Spanish, no jargon, saying what happened, what changes next time and what is gained. A technical
term that cannot be avoided comes with its explanation in parentheses. Then, the technical lines:

1. **In plain words:** the two or three sentences.
2. **Where it goes:** the concrete file.
3. **Why it was missing:** the Step 2 grep and its result; for a new piece, also the Step 3 counts.
4. **Proposed text:** the lines to add, not the whole file. For a new piece, the type, the `name`, the
   `description` (with the "For X use Y" against its neighbor) and its section titles.

Ordered by value, most useful first. The choice goes through `AskUserQuestion` with `multiSelect`:
`label` and `description` of each option in plain words, and the four lines in the `preview`, not in
the text before the call (that text may not be seen).

Up to here, not a single file has been written.

## Step 6: Apply what was approved

The repo conventions are in `~/Documents/dotfiles/CLAUDE.md` § Convenciones: read them before writing.
The ones not listed there:

- The frontmatter `name` is identical to the directory name. Skills without accents; agents and
  commands with accents and voseo.
- The tools key is called `allowed-tools` in skills and `tools` in agents.
- The usual ending of a SKILL.md is `## Verificar` → `## Gotchas` (table `| Trampa | Regla |`) →
  `## Modificar / eliminar`.

A new piece adds its row to `docs/resumenes.tsv` and, if it is a skill of a group with a flow page, to
`docs/<grupo>-flujo.tsv` (§ Convenciones). A hook is registered in `claude-code/settings.json`; an MCP
is registered by running `install.sh`.

If the change touches `README.md`, `CLAUDE.md` or adds a new file to the repo, also update
`docs/CHANGELOG.md` in the same step.

## Verify

- The generated pages: `python3 .githooks/build-catalog.py` and `python3 .githooks/build-flujo.py
  --root <copia>` without errors (or the pre-commit when committing), with the new piece on its page.
- A skill with a script: its self-check (`--self-test` or the `__main__` with asserts).

## Gotchas

| Trap | Rule |
|---|---|
| `grep -r` over several files goes through rtk and returns "N matches in M files": it looks undocumented | `git grep -n` or `rtk proxy grep`, never a "it is not there" without seeing the lines |
| The most recent transcript of the cwd belongs to another session open in the same directory | Check that the report's requests are this conversation's; if not, pass the `.jsonl` path |
| The report shows an error and its fix as two separate things | The learning is the pair: what failed and what unblocked it |
| A new piece proposed only because a generic command (`sed`, `git`) repeats | The signal is the repeated task, not the tool |

## Rules

- If there is nothing worthwhile, say so in one line and stop. That is the expected outcome of most
  sessions and not a failure of the skill.
- No "this was not covered" is claimed from memory: each one comes with the grep that backs it.
- Do not rewrite or reorder what is already in the destination file; only add the new content where it
  belongs.

## Modify / remove

The `scripts/claude-learnings-guard` hook offers `/learnings` near compaction: renaming the skill
requires changing its text. The row lives in `docs/resumenes.tsv` (type `skill`) and in
`docs/personal-flujo.tsv`.
