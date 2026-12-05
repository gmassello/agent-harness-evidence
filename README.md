# Agent harness evidence

Evidence of how I work with AI, built so it can be **audited independently**. It covers a personal harness that learns from its mistakes, skills, MCP servers, multi-agent consoles, subagents, two hackathon wins, and a current project with real users.

**Page:** [gmassello.github.io/agent-harness-evidence](https://gmassello.github.io/agent-harness-evidence/)

The idea that runs through it: **the model proposes, code decides, a person approves what changes outside, and nothing counts until a second channel confirms it.**

## Start here

| # | Folder | What it proves | Key figure |
|---|---|---|---|
| 01 | [Skills](01-skills) | How skills are designed; an anonymized catalog of 50 work skills and 25 tool skills, with their MCP / API / CLI integrations and a day of real requests; one skill proposed upstream | 134 skills |
| 02 | [MCP](02-mcp) | How MCP servers are added, tested in isolation, and built | 3 exposed, 3 consumed |
| 03 | [Consoles](03-consoles) | One agent per tool in iTerm, plus an orchestrator that can't trigger a side effect without a confirmed draft | 10 consoles |
| 04 | [Subagents](04-agents) | Narrow roles, minimal tools, and what each one must not do | 4 |
| 05 | [Stack and integrations](05-stack-and-integrations) | LLMs wired to real systems, with fallbacks and provider swaps | 16 repos |
| 06 | [Harness](06-harness) | Mistake → rule → skill → script; hooks that force the lessons to be written down | 285 commits, 134 skills |
| 07 | [Governance](07-governance) | A hook that lets the agent push only to personal repos with the personal identity | hardened 3 days after the first version |
| 08 | [False outputs](08-false-outputs) | Tools that answered wrong without failing, each caught by a second source | 15 cases |
| 09 | [Second Witness](09-second-witness) | A real problem, real users on a public mailing list, and features driven by their requests | ~1,400-camera network; 115 cameras running with no partner |
| 10 | [Hackathons](10-hackathons) | Two wins: **Globant AI Quest** and **Hindsight** (DataHub, *Challenge Winners*) | 9 entries, each with what it shows |

## Criteria map

| Criterion | Strongest evidence |
|---|---|
| **Interaction:** structured, iterative collaboration | Plan mode with success criteria defined first ([06](06-harness)); questions to real users, and their answers turned into features ([09](09-second-witness)) |
| **Evaluation:** explicit validation of outputs | Writes re-read through a second channel ([10](10-hackathons)); figures recomputable by command, and an isolated agent run checked against the data ([09](09-second-witness)); false-output table ([08](08-false-outputs)) |
| **Refinement:** meaningful improvement over AI output | AI reviewer suggestions tracked one by one ([10](10-hackathons)); a misread tool field became a global rule ([02](02-mcp)); mistake → rule → script ([06](06-harness)) |
| **Operationalization:** AI in repeatable workflows | Hooks and pre-commit checks ([06](06-harness)); skills with one owner per tool ([01](01-skills)); consoles and orchestrator ([03](03-consoles)) |
| **Judgment:** tradeoffs and governance | Git guard ([07](07-governance)); confirmed-draft protocol ([03](03-consoles)); "the model proposes, code decides" across seven projects ([05](05-stack-and-integrations)) |

## What is public and what is not

- **Public and linked:** every personal project repo, the Devpost winner badge, the upstream skill PR, and the mailing-list thread.
- **Copied here from my private harness repo:** the scripts, rules and skills under 01, 03, 04 and 06–08. They are translated to English from the Spanish originals. Code is unchanged except for comments and messages; one email address is redacted and work-specific names are removed. The commit ids and dates refer to that private repo.
- **Client work is not here.** It is evidenced separately and privately.

## Claims this repo does not make

- No productivity percentage: there is no clean baseline to compare against.
- Only two of the hackathon entries won. The Globant AI Quest result was announced internally, so it is reported, not linked.

## Check

`FORBIDDEN_TERMS='<regex>' bash scripts/check.sh` runs the `edit-exact` self-test and a data gate: no client identifiers, no personal email addresses, no local paths, nothing shaped like a ticket key. CI runs it on every push. The list of terms is a repository secret, so the gate doesn't reveal what it hides.

MIT licensed.
