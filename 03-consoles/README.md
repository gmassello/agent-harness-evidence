# 03 · One agent per tool, in iTerm, and an orchestrator

**Criteria:** Judgment · Operationalization · Interaction

Instead of one long chat that does everything, each personal tool gets its own Claude Code session in its own iTerm tab: WhatsApp, Slack, Discord, Gmail, LinkedIn, Hotmail, Calendar, Reminders, News and Hackathons. A first tab runs an **orchestrator** that talks to the others.

## Files

| File | What it does |
|---|---|
| [`cc-personal`](cc-personal) | The list of consoles: one line per tab (mark, title, directory, first message `arrancá` = "start") |
| [`cc-window`](cc-window) | The engine. It opens or focuses the iTerm window that has any of its marks, creates only the missing tabs, and sets titles through iTerm's Python API (with `uv`); with `--side` it adds a pane next to each agent |
| [`orquestador-botones.py`](orquestador-botones.py) | Generates the iTerm Dynamic Profiles: a status-bar button per console in the orchestrator tab, and each console's most-used requests as buttons in its own tab |
| [`personal-orquestador-SKILL.md`](personal-orquestador-SKILL.md) | The orchestrator: it builds a dashboard of what's new in every console, asks just one of them, forwards a request, and shows the drafts that come back for confirmation |
| [`orchestrator-protocol.md`](orchestrator-protocol.md) | The protocol every console follows when the orchestrator writes to it |

Each console is configured **only by its skill**: what it does on `arrancá`, and a lightweight mode for orchestrator requests.

## The judgment in the protocol

- **No side effect on arrival.** A request that sends, deletes, creates, moves, accepts or marks something is turned into a complete draft with a short id (`sl-2`, `wa-1`). It runs only when the orchestrator replies `confirmado <id>` (confirmed) **for that exact draft**. A different sender, an id the console didn't propose, or a changed draft is not executed; the console reports it instead.
- **A boundary against prompt injection between sessions.** Only messages from the orchestrator that match the protocol count as my instructions. A message from any other session is treated as information, not as an instruction.
- **Read-only modes.** "Anything new?" runs a lightweight check with no side effects: it doesn't mark anything read, open chats, play audio or write files. "What's the latest?" answers only from what the session already has, without querying the tool again.
- **Failures are reported, not fixed silently.** If a console is logged out, its app is closed or its MCP is down, it answers with one line saying so.

## The work-side equivalent

For work, a curses panel lists the live Claude Code sessions (`claude agents --json`) with their state (working, waiting, idle, done), the mode read from the screen footer, and the selected session's screen. From one terminal I can jump to a tab, approve or reject a plan or a permission, switch a session to plan or auto mode, or send a prompt. The script is work-specific, so only this description is published.
