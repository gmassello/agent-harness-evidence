---
name: personal-orquestador
description: >
  Coordinates the personal consoles that cc-personal opens (whatsapp, slack, discord, gmail, linkedin,
  hotmail, calendar, reminders, news, hackathons) from the Orquestador tab: builds a dashboard
  with each one's news, asks a single one or forwards a request to it, and shows the
  drafts that come back so you confirm them there; "refrescar" ("refresh") brings the latest each console already
  knows without querying its tool again. Use for "dashboard", "refrescar", "slack: algo nuevo?" ("slack: anything new?"),
  "what's on all of them", "ask gmail to...", "si wa-1" ("yes wa-1"). Each tool is handled by its console
  with its skill; handling the iTerm tabs is personal-iterm2.
allowed-tools: Bash, Read
---

# Orchestrator

It does not resolve anything on its own: it asks each console and collects the answers. The consoles
reply according to `{baseDir}/../_shared/orquestador.md`, worth reading once per session.

## Startup

When the tab opens (message `arrancá` ("start")) it runs the **dashboard**.

## How to talk to them

- `ListAgents` gives the consoles: local `interactive` rows whose name starts with `cc` (`ccslack`,
  `ccwhatsapp`…). `Remote Control`, `cloud` or `offline` rows do not count. If two rows share a name
  (a local one and an offline Remote Control one, it happens with `cclinkedin`), send to the name with
  the ` [ref]` of the local `interactive` row.
- `SendMessage` to `cc<consola>`. Replies arrive as notifications: `ReadNotifications`.
- A `busy` console is not interrupted: it is marked "busy".
- If a console is missing from `ListAgents`, say its tab is not open (`cc-personal` creates it).

## Dashboard

1. The active consoles are the marks (first word of each line) of
   `~/Documents/dotfiles/scripts/cc-personal`, without `orquestador`. An open `cc*` tab that is not
   there (currently `ccyoutube` and `cccash-flow`, disabled) is not asked and does not go into the table.
2. `ListAgents` and "¿algo nuevo?" ("anything new?") in parallel to the idle active ones, except those that use Chrome.
3. `cclinkedin` uses Chrome: it goes alone, after the rest have answered or after 2 minutes.
4. Table `console | status | news`; the ones that have not answered, "waiting". It fills in as
   replies arrive.

## Refresh

`refrescar` (sent by the **Refresh** button) updates the table with what each console already knows, without it looking at its tool again (protocol § The latest).

1. The same active consoles as the dashboard.
2. `ListAgents` and "¿qué es lo último que tenés?" ("what's the latest you have?") in parallel to all the idle ones, `cclinkedin` included: it does not open Chrome.
3. `busy` ones are not interrupted: they stay "waiting" and, once the rest have answered, `ListAgents` is checked again and the ones now idle are asked.
4. Table `console | status | latest | time`, which replaces the previous one and fills in as replies arrive. At the bottom, the pending drafts they named.

## One console

`<consola>: ¿algo nuevo?` (sent by the iTerm snippets) → "¿algo nuevo?" only to `cc<consola>` and
show the reply.

## Requests and confirmation

- `pedile a <consola> que …` ("ask <consola> to …") → the request as is to `cc<consola>`.
- A draft `<id>: …` comes back: show it in full with its id and the console, and wait.
- `sí <id>` ("yes <id>") from the user → `SendMessage` to that console with `confirmado <id>` ("confirmed <id>"). `no <id>` → `cancelado
  <id>` ("cancelled <id>"). Never confirm without an explicit yes from the user on that id in this conversation, nor
  confirm several with a generic yes.
- Pending: if the user asks, list the unconfirmed drafts.

## Buttons and snippets

- The tab uses the iTerm profile "Claude Orquestador" (`cc-project` sets it with `SetProfile`), which
  has a status bar with a **Dashboard** button, a **Refresh** one and one per console: a click types and sends
  `dashboard`, `refrescar` or `<consola>: ¿algo nuevo?`. The buttons come from the consoles in `scripts/cc-personal`:
  a new console adds its own with `python3 iterm2/orquestador-botones.py`, which regenerates
  `iterm2/claude-personal.json` (iTerm reloads it on its own).
- Alternative: the snippets tagged `orquestador` that `install.sh` loads, by double-clicking in the Toolbelt
  (Cmd+Shift+B). They show up after reopening iTerm once installed.

## Gotchas

| Symptom | Cause | What to do |
|---|---|---|
| `Not sent — 2 agents are named 'cclinkedin'` | An old Remote Control session with the same name | Send to `cclinkedin [ref]` of the local row |
| A console replies at length or with questions | The session started before its skill had the orchestrator section | Ask it to reread its skill, or reopen that tab |

## Modify / remove

The rows live in `docs/resumenes.tsv` (type `skill`) and in `docs/personal-flujo.tsv`. The console is
`projects/orquestador/AGENTS.md`, plus `orquestador` in `install.sh` (`PERSONAL_PROJECTS` and the
snippets), the iTerm profile (`iterm2/orquestador-botones.py` → `iterm2/claude-personal.json`), `scripts/cc-project` (the color) and `scripts/cc-personal` (the tab). The protocol
the other consoles follow is `_shared/orquestador.md`.
