# 10 · Stack and integrations: connecting systems and LLMs

**Criteria:** Judgment · Operationalization · Evaluation

Integrating models with real systems is where most of my work sits. Every cell below comes from a file in the public repo (manifest, workflow, README or ARCHITECTURE).

| Repo | Languages / stack | Models, and how they are reached | Systems integrated | Deploy | Tests / CI |
|---|---|---|---|---|---|
| [second-witness](https://github.com/gmassello/second-witness) | Python, Cypher, Relate (CLI, `relate-db`, WASM, all pinned at 1.2.0) | none in the product | GMN public data; **exposes** an MCP server with 7 read-only tools | GitHub Pages, rebuilt on push and daily | unittest + `node --test`; **parity test**: WASM, Python and CLI return the same rows |
| [plumb](https://github.com/gmassello/plumb) | Node 24, Playwright 1.63, GitLab CI | GitLab Duo Agent Platform flow (tools to read files, commit, open MRs and issues; **no merge tool**) | GitLab API, AI Catalog drift check, SAST and Secret Detection | Cloud Run via Workload Identity Federation (no stored key), GitLab Pages | unit + e2e; flake verdict (10 re-runs + 3 on the parent commit); merge gate 50/50; health check every 6 h |
| [hindsight](https://github.com/gmassello/hindsight) 🏆 | Python 3.13, FastAPI, Typer; React 19 | pluggable: Gemini (`google-genai`), Anthropic, Bedrock | **consumes** DataHub's MCP server; GraphQL for verification | docker-compose; static replay on Pages | pytest + ruff with the LLM and MCP mocked; a test that checks the README's claims |
| [recall](https://github.com/gmassello/recall) | Python 3.13, FastAPI, SSE; React 19 | config switch: Gemini, Bedrock (Claude + Titan), Anthropic; embeddings from Gemini or Bedrock | CockroachDB `VECTOR(1024)` via its **managed MCP server**, `psycopg` fallback; S3, CloudFront | Lambda (streaming, Web Adapter) via SAM, GitHub OIDC | pytest with no DB, no AWS and no model calls |
| [afterimage](https://github.com/gmassello/afterimage) | Python, OpenCV 5.0, FastAPI | Gemini over an in-process MCP session; optional Jev via Vercel AI Gateway; scripted driver when there's no key | DynamoDB, S3, CloudWatch, EventBridge; LocalStack locally; ALIKED/LightGlue ONNX | Lambda arm64 container via SAM, GitHub OIDC | pytest-cov, mypy, ruff; eval-regression comparison; latency and uptime workflows |
| [constancia](https://github.com/gmassello/constancia) | Python 3.12, FastAPI, uv; React 19 | Gemini Flash; Jev as a typed second opinion; `ScriptedLLM` fallback | AssemblyAI streaming STT, ElevenLabs TTS, Twilio, Postgres + pgvector | Docker on Render | pytest, ruff, a check that the published numbers are still true, web build |
| [ringdown](https://github.com/gmassello/ringdown) | Python ≥3.11 with zero runtime dependencies | Gemini over stdlib HTTP, used only to *suggest* a mapping | telephony REST + MCP, Twilio receiver, PagerDuty and Opsgenie mappings | Pages; receiver on Render | 606 tests with no credentials and no outbound calls; ruff |
| [iris](https://github.com/gmassello/iris) | Python, FastAPI, OpenCV; React | Claude (structured outputs) **or** a local vision model on Metal, or Tesseract or docTR, chosen with `?engine=` | public dataset with ground truth, for the benchmark | Docker | pytest-cov, ruff, ty; docker compose smoke test |
| [adlc](https://github.com/gmassello/adlc) | TypeScript, Express 5, zod; React 18 | factory over Anthropic, OpenAI-compatible, Mistral and 3 more; primary and secondary model split by phase | SQLite with an immutable audit table | EC2, PM2, nginx | vitest |
| [jev](https://github.com/gmassello/jev) | Node 24, Vercel AI SDK (pinned) | Jev via AI Gateway, model version pinned | — | Cloud Run + Secret Manager | `node --test`, daily uptime check |
| [sundae-metrics](https://github.com/gmassello/sundae-metrics) | TypeScript, React 19, Vite | consumed by browser agents | **exposes** 6 WebMCP tools; plain dashboard when WebMCP is missing | Vercel | vitest |
| [lights-out](https://github.com/gmassello/lights-out) | Python tools | Claude Code seats (coordinator, builder, reviewer) in a shared room | BAND peer plugin and MCP | — | unittest; acceptance checks written **before** the code |
| [dfh](https://github.com/gmassello/dfh) · [mobile-inspector-cli](https://github.com/gmassello/mobile-inspector-cli) | Rust 2024, clap, tokio | — | AWS Device Farm SDK · adb and the Appium REST API | from source | fmt, clippy `-D warnings`, cargo test · XML fixtures |
| [web-scraper-toolkit](https://github.com/gmassello/web-scraper-toolkit) | Python, httpx, lxml, Typer, optional Playwright | — | any site; respects robots.txt | PyPI (`scrape-toolkit`) | pytest |
| [aiquest-minitel-client](https://github.com/gmassello/aiquest-minitel-client) 🏆 | Python, rich | — (built with Globant's coding agent) | custom binary TCP protocol | — | pytest with an 80% coverage gate |

Languages: Python, TypeScript/JavaScript, Rust, Shell, Cypher. At work, also Java 17 (Appium, TestNG, Spring).

## Patterns I repeat

| Pattern | Where | Why |
|---|---|---|
| **The model proposes, deterministic code decides** | plumb ("CI decides, Duo fixes"), constancia ("the code decides, the model phrases"), ringdown ("a model drafts it, the loader decides if it holds"), afterimage (`policy.py` holds every threshold), hindsight (state machine and scoring), jev (a probability threshold gate), lights-out (the reviewer writes the checks first) | Decisions that can be written as rules stay reproducible and auditable, whatever the model or its version |
| **Verification through a second channel** | hindsight (write via MCP, re-read via GraphQL), ringdown (call via REST, verify via MCP), lights-out (the verifier never runs the same model as the builder) | "Every run reported success" is not proof |
| **Swappable model or engine** | recall and hindsight (Gemini, Bedrock, Anthropic), adlc (6 providers), iris (4 OCR engines, benchmarked against the same ground truth) | Choose by measurement, not by vendor; no lock-in |
| **It works with no key** | constancia (scripted LLM), afterimage (scripted driver; the whole evaluation runs without network or tokens), recall (`psycopg`), sundae-metrics (no WebMCP) | Reproducible tests and demos, and graceful degradation |
| **MCP, exposed and consumed** | exposed: second-witness (7), afterimage (5), sundae-metrics (6 WebMCP); consumed: DataHub, CockroachDB, telephony | Named tools with explained figures (see [`../05-mcp`](../05-mcp)) |
| **No long-lived secrets** | GitHub OIDC to AWS (afterimage, recall), Workload Identity Federation (plumb) | Nothing to leak |
| **Honest disclosure** | `AI_DISCLOSURE.md` in plumb and afterimage; "honest limits" in hindsight | It says what was verified and what wasn't |
