# 02 · MCP: how I add, test and build them

**Criteria:** Evaluation · Operationalization · Judgment

## Managing the ones I use

- **Declarative.** The MCP servers live in one versioned file. `install.sh` registers them in two Claude Code profiles (personal account and work account), and changing the file plus re-running it is the only way they change. Seven servers today: two MongoDB connections, Appium, AWS, a service catalog, Google Maps and a design tool. Servers added by hand outside the file are removed by hand.
- **Tested in isolation before the config is touched.** Rule from [`../06-harness/global-rules.md`](../06-harness/global-rules.md):
  `claude -p --strict-mcp-config --mcp-config '<entry json>' --allowedTools mcp__<server>__<tool> -- "<real request>"`
  This is a throwaway session where only that tool is loaded, and `~/.claude.json` is untouched. The `--` matters: without it, `--allowedTools` swallows the request as one more tool name.
- **Pinned distributions.** `uvx <pkg>@<v>` pins that package only and resolves its dependencies to the latest on every install, so when a project publishes a pinned distribution (a `-cli` package alongside the library), I use that one.
- **Fast startup.** Servers that `npx` downloaded on every start went over the 30 s startup timeout. They are installed globally instead.
- **Figures explained in the tool description.** A parity test passed, but a real agent read a field called `third_witness_orbits` as "these orbits are not lost", which was the opposite of its meaning. Since then, the `description` of every tool I write says what each number counts and in what unit, and it is checked by reading an isolated `claude -p` run's final answer against the rows, not only the rows.

## MCP servers I built (public)

| Project | MCP | What it shows |
|---|---|---|
| [second-witness](https://github.com/gmassello/second-witness) | `mcp/server.py`: stdio, **read-only**, seven named tools (`take_down`, `lonely_cameras`, `country_report`, `who_could_turn`, `talk_to`, `witness_chain`, `station_history`) | [ADR 0003](https://github.com/gmassello/second-witness/blob/main/docs/adr/0003-own-mcp-server-with-named-tools.md) explains why it uses named tools instead of free queries; [`tests/test_mcp.py`](https://github.com/gmassello/second-witness/blob/main/tests/test_mcp.py); [`docs/agent-run.md`](https://github.com/gmassello/second-witness/blob/main/docs/agent-run.md) records an isolated agent with only those tools, and the store's SHA-256 is the same before and after |
| [hindsight](https://github.com/gmassello/hindsight) | Consumes DataHub's MCP server: 13 tools, 8 read and 5 write, with a GraphQL fallback per write | **Per-phase toolsets**: investigation phases only see read tools, so the model cannot write while it should be reading. `hindsight verify` re-reads every write through GraphQL, a second channel |
| [afterimage](https://github.com/gmassello/afterimage) | Exposes an MCP server with five perception tools (OpenCV 5), also over stdio; its own agent loop drives them through an in-process MCP session, on one arm64 Lambda | The loop enforces which tool may come next and rejects a result that contradicts the last policy verdict |
| [sundae-metrics](https://github.com/gmassello/sundae-metrics) | WebMCP: 6 tools exposed by a web dashboard | Gives the agent exact numbers, plus a tool that changes what the user is looking at, instead of a picture of a chart |

Consumed as well: CockroachDB's managed MCP server in [recall](https://github.com/gmassello/recall), which falls back to `psycopg` and tags each answer `via: mcp | fallback`; and a telephony provider's MCP in [ringdown](https://github.com/gmassello/ringdown), used to verify over a second channel a call placed over REST.
