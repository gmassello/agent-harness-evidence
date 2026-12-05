# 10 · Hackathons

**Criteria:** all five, each one under a deadline and judged by outsiders.

## Won

### Globant AI Quest: MiniTel-Lite (internal Globant contest, September 2025)

[gmassello/aiquest-minitel-client](https://github.com/gmassello/aiquest-minitel-client). The task was a 24-hour TCP client for a binary protocol: authenticate, run `DUMP` twice (the first one always fails, by design), and recover from a server that drops connections on purpose. The rules required Globant's internal coding-agent tooling (CODA) and a small budget of GEAI credits.

- **Evaluation.** Tests per module, and a coverage gate of 80% pinned in `pyproject.toml` (`--cov-fail-under=80`), so a run that drops below it **fails** instead of warning. 26 tests cover the validation surface: injection and bounds.
- **Refinement over AI output.** [`docs/NEO.md`](https://github.com/gmassello/aiquest-minitel-client/blob/main/docs/NEO.md) lists every suggestion made by the AI code reviewer (Neo), with its status (implemented or not) and the code before and after.
- **Operationalization.** Every session is recorded to JSON, and a replay TUI reproduces it step by step.
- **Result.** Winner (reported by me; the winners were announced on an internal Globant channel, so there is no public link).

### Hindsight: Build with DataHub, The Agent Hackathon (Devpost, ~764 registrants)

[gmassello/hindsight](https://github.com/gmassello/hindsight) · **Winner, Challenge Winners**: the badge is on [its Devpost page](https://devpost.com/software/hindsight-cpxymj).

An on-call agent for data incidents. It walks DataHub lineage to rank blast radius and root cause, writes the postmortem back into the catalog, and the next incident starts where this one ended.

- All math and writes are code; the model reports facts. Per-phase toolsets mean the model can't write while it should be reading. Every hypothesis must cite an entity a tool actually returned, and a human gate is on by default.
- `hindsight verify` re-reads every write through GraphQL instead of the MCP tools that made it. It caught a real defect that every run had reported as success (`verified 5/6`), and the failing output ships as it came out.
- Measured and honest: 20 tool calls cold vs. 15 warm. The README says that memory bought speed at the cost of coverage (6 consumers vs. 29), and lists ten "honest limits". A negative control that failed four times was cut rather than faked.
- The method was extracted as a portable skill and proposed upstream ([datahub-skills#110](https://github.com/datahub-project/datahub-skills/pull/110)).

## Did not win (each one still shows something)

| Project | Event | What it shows |
|---|---|---|
| [plumb](https://github.com/gmassello/plumb) | GitLab Transcend (785 entries) | GitLab Duo writes the fix, but **CI decides whether it merges**: the changed test must pass 50 of 50 runs, a test already fixed twice is quarantined instead of handed to the model again (a constant in code, "not the model's call"), and `flow-drift` fails if the published flow differs from the reviewed file |
| [afterimage](https://github.com/gmassello/afterimage) | OpenCV AI Competition 2026 (result not published yet) | An [AI use disclosure](https://github.com/gmassello/afterimage/blob/main/docs/AI_DISCLOSURE.md): the model "cannot move a threshold" or misreport one. Every OpenCV 5 API was checked against a running 5.0.0 build, and a test fails CI if a published number goes stale |
| [recall](https://github.com/gmassello/recall) | CockroachDB × AWS agentic memory | An on-call copilot with semantic incident memory in CockroachDB (vector search and a managed MCP server), on Lambda; skill to switch the LLM provider |
| [ringdown](https://github.com/gmassello/ringdown) | CALL-E (452 entries) | An escalation agent that phones the on-call person and **proves** the acknowledgement happened |
| [constancia](https://github.com/gmassello/constancia) | AssemblyAI voice agents (501 entries) | A weekly call to a patient that remembers the last call. Both judges highlighted that the decision is made in code and the transcript is treated as data |
| [sundae-metrics](https://github.com/gmassello/sundae-metrics) | WebMCP challenge (~2,473 entries) | A dashboard that gives agents 6 WebMCP tools instead of a picture of a chart |
| [second-witness](https://github.com/gmassello/second-witness) | Relate by Neo4j (deadline 2026-12-11, in progress) | Real users, real requests; see [`../09-second-witness`](../09-second-witness) |

After each event I ran a retro that compares my entry with the winners. Its lessons went back into the harness as rules and skills ([`../06-harness`](../06-harness)).
