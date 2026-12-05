# 09 · Second Witness: a real problem, with real users

**Criteria:** Interaction · Evaluation · Refinement · Judgment · Operationalization

[gmassello/second-witness](https://github.com/gmassello/second-witness) · live at [gmassello.github.io/second-witness](https://gmassello.github.io/second-witness/) · entry for the Relate by Neo4j Hackathon (deadline 2026-12-11).

**The problem.** The Global Meteor Network has about 1,400 volunteer cameras. A meteor's orbit needs at least two cameras that saw it, but nobody sees the network *as a network*. When a camera goes dark, the operator whose orbits depended on it is not told. And a camera that records every night but shares no meteor with anyone looks healthy on its own status page. Second Witness turns GMN's public trajectory files into a graph of which stations confirm each other.

## What it shows, and where

| Criterion | Evidence |
|---|---|
| **Interaction with real users** | [`docs/outreach.md`](https://github.com/gmassello/second-witness/blob/main/docs/outreach.md): a topic I posted on GMN's public mailing list (#16511, 2026-11-23), with figures from the data and five open questions, including "is this already done?". Operators and a coordinator replied (#16512–#16514) |
| **Refinement driven by those requests** | An operator asked whether turning his camera north was worth it. That became the "Who could turn" feature ([`docs/USE-CASES.md`](https://github.com/gmassello/second-witness/blob/main/docs/USE-CASES.md), F6). Earlier list threads (#16152 unmatched detections, #16294/#16295 a lone camera asking for partners, #12017/#14763 coverage tools) are traced to requirements in [`docs/BRIEF.md`](https://github.com/gmassello/second-witness/blob/main/docs/BRIEF.md) |
| **Evaluation** | Every figure in the README can be recomputed with a command (`check: prints 899`). [`docs/agent-run.md`](https://github.com/gmassello/second-witness/blob/main/docs/agent-run.md) records an isolated MCP agent with only the seven tools, a real question, and its answer checked against the store; the fixture's SHA-256 is the same before and after |
| **Refinement of the harness** | In an agent run, a field named `third_witness_orbits` was read as "not lost", the opposite of its meaning. That became a global rule: every MCP tool description explains what each number counts ([`../02-mcp`](../02-mcp)) |
| **Judgment** | Seven ADRs ([`docs/adr/`](https://github.com/gmassello/second-witness/tree/main/docs/adr)). A "What the graph cannot know" section: clouds and a broken lens look the same, and "could pair" is marked as an estimate. Nothing personal is stored (stations by code only). Every pair links to the meteor map GMN volunteers already use, so the number can be checked outside the tool |
| **Operationalization** | A read-only MCP server with seven named tools, a static page per station and per country, daily partial data published, and closed months as release assets (ADR 0006, 0007) |
