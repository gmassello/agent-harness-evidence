# Skills catalog: work, functional and tool skills (anonymized)

This is every skill I use for client work (mobile test automation for a digital-bank client), plus the tool skills and the systems they reach. Names are anonymized: the client prefix is dropped, and skills named after an internal system get a generic name. Descriptions are rewritten in one line. The skill files themselves are not published.

All of them run in Claude Code through the corporate LLM gateway. Anything that changes something outside (a ticket, a PR comment, a Slack message, a database write) asks for an OK first.

## A day with the agent

These are typical requests from one working day, taken from the deck I presented to the team. Every request is in natural language.

| Time | Request | What comes back | Skills |
|---|---|---|---|
| 08:30 | "How is regression X going?" | Status and result per suite | `query-suite-results` |
| 09:00 | "Analyze all the failed ones" | Report grouped by cause: reschedule, environment, or worth a diagnosis | `analyze-regression-failures` |
| 09:30 | "Why did suite X fail?" | Diagnosis from Allure, MongoDB, CloudWatch and Grafana | `analyze-remote-execution`, `analyze-backend-error`, `tool-allure`, `tool-grafana`, `manage-aws` |
| 10:00 | "Create the defect" | Defect in Jira in the team's format, after an OK | `create-defect`, `manage-atlassian` |
| 11:00 | "Build the test for story X" | Screen, Service and Test classes, suite XML, draft PR | `manage-screen`, `manage-screen-service`, `manage-test`, `manage-xml`, `pull-request-create` |
| 12:00 | "Add the locator for button Z" | Locator read from the real device | `inspect-device`, `manage-screen`, `tool-appium-mcp` |
| 14:00 | "Review a teammate's PR" | Findings anchored to lines, published after an OK | `pull-request-review-filter`, `pull-request-findings-publish`, `pull-request-comment-verify-fix`, `pull-request-comment-close` |
| 15:00 | "Recover the account and send a payment request" | The flow done on a real phone | `flow-recover-account`, `flow-send-payment-request`, `tool-appium-mcp` |
| 16:00 | "What changed in Remote Config?" | Differences between environments | `tool-firebase` |
| 17:00 | "Post it on Slack" | Message drafted, sent after an OK | the Slack skill from my personal set |

## Work skills (50)

### Tests and suites (12)

| Skill | What it does |
|---|---|
| `manage-test` | Create or change test classes (regression and smoke) that orchestrate screens, services, asserts and navigation |
| `manage-screen` | Page Objects: create a screen, add or rename elements, and resolve real locators against the device |
| `manage-screen-service` | UI service layer: action, query and flow methods over a screen |
| `manage-assert` | Assert layer: interfaces that verify a screen's state |
| `manage-navigation` | Navigation layer: take the app from point A to point B before a test asserts |
| `manage-dao` | Data-access layer: read or prepare a test user's data in MongoDB from the tests |
| `manage-xml` | TestNG suite XML: create a suite, add a test block, mirror it to iOS |
| `manage-suite` | Suite catalog in MongoDB: active or deprecated, last result, reliability, the scheduling queue (writes need an OK) |
| `find-suites-by-feature` | Find the suites that cover a feature and build a scoped regression with a spreadsheet and a Slack draft |
| `inspect-device` | Read the connected device's view hierarchy without Appium Inspector |
| `maestro-create-flow` | Second framework: create a Maestro YAML flow from a user story, plus suite, config, branch and PR |
| `maestro-debug-framework` | Second framework: run and debug Maestro flows locator by locator against the device |

### Regression and results (8)

| Skill | What it does |
|---|---|
| `schedule-suite` | Enqueue suites in AWS Device Farm after a preflight (repo access, workflow scope, AWS credentials, suite XML, branch, app binary), and follow or wait for the run |
| `query-suite-results` | Results of the suites scheduled against a ticket: per suite, computed result or override, cause, action, Allure links |
| `analyze-regression-failures` | Batch analysis of every failed suite in a regression: first failed test, grouping by failure signature, common signals |
| `measure-regression-time` | How long a release's regression took, compared with earlier releases using the same measuring rule |
| `query-release-changes` | What entered the release: app PRs on the release branch, hotfixes, backend services merged between freezes |
| `download-app` | Download the Android or iOS app binary from S3 |
| `run-browserstack` | Run suites on BrowserStack App Automate and triage failures |
| `analyze-local-execution` | Run a suite locally with Maven + Appium + a connected device, and triage the log |

### Investigating failures (5)

| Skill | What it does |
|---|---|
| `analyze-remote-execution` | Diagnose a failed Device Farm run: Allure report from S3, MongoDB result, written diagnosis |
| `analyze-backend-error` | From a pasted HTTP error: owner service, origin service, PRs merged in the freeze window, a draft answer |
| `analyze-crashlytics` | New or regressed fatal crashes and ANRs for a release, matched to failed suites and to production, with a verdict |
| `query-service-catalog` | Query the internal service catalog (by MCP or a clone): who calls whom, endpoints with their auth, end-to-end flows |
| `manage-user-state` | Diagnose and repair a test user's state for a feature (cards, buy-now-pay-later, account recovery or creation); writes need an OK |

### Testing on a phone: functional skills (6)

| Skill | What it does |
|---|---|
| `flow-recover-account` | Recover a test user's account on a local Android or iPhone and leave the app logged in |
| `flow-create-account` | Walk account sign-up on a local device and read in logcat what each step returned, to confirm an onboarding fix |
| `flow-send-payment-request` | Send a peer-to-peer payment request to a contact, screen by screen, timing each load |
| `flow-transfer-third-party` | Transfer to a new or saved recipient, in-app or to another bank, through to the receipt |
| `create-payment-qr` | Generate a payment QR in the payment-provider mock to pay from the app |
| `manage-contacts-app` | Helper app that loads contacts on the device before tests, locally and in Device Farm |

Rules the functional skills share:

- The agent shows each screen (screenshot + page source, described in one line) and **waits for an OK before every tap**.
- It warns before anything that moves real money. Database writes (for example, approving an identity check in the test environment) need explicit permission.
- Load times are measured through direct WebDriver HTTP on the same session, so MCP latency doesn't distort them.
- Logcat is recorded from before launch and searched for the endpoints' responses.

### Code and PRs (10)

| Skill | What it does |
|---|---|
| `pull-request-create` | Open the current branch's PR as a draft, assigned to me, with the repo's template; never commits or pushes |
| `pull-request-description` | Write and publish a PR's description: functional summary, ticket, evidence, checklist |
| `pull-request-evidence` | Decide which device runs a PR needs, and which Allure links are valid evidence |
| `pull-request-review-filter` | Run a code review on a teammate's PR, verify each finding, keep at most the 8 most serious |
| `pull-request-findings-publish` | Explain each finding in plain language, as a suggestion, and publish it on the line after an OK |
| `pull-request-comment-verify-fix` | Check whether the author fixed each finding, with a verdict per finding; touches no code |
| `pull-request-comment-close` | Close a verified thread: react, reply, resolve; hide the review when nothing is left open |
| `pull-request-review-received` | Fix locally the findings of a review on my own PR |
| `changelog` | Release documentation (CHANGELOG and version file) from a PR |
| `software-architecture` | Design and review: trade-offs, ADRs, implementation plans |

### Tickets and docs (5)

| Skill | What it does |
|---|---|
| `manage-atlassian` | Read, create and change Jira issues (REST v3) and Confluence pages (REST v2): comments, links, transitions, attachments |
| `create-defect` | Draft a defect in the team's format, or create it through the API after an OK |
| `create-task` | Create a sprint task that records what a session did (review, rework, analysis, new suite), and close it when asked |
| `jira-description` | Write and publish a ticket's description when the work lives in a PR |
| `portal-create-requirement` | Write a numbered requirement for the internal QA results portal: context, decisions, backend, frontend, docs, out of scope |

### Platform and environments (4)

| Skill | What it does |
|---|---|
| `manage-aws` | AWS recipes for the test environment: SQS queues, CloudWatch Logs, S3 reports, the Device Farm CLI, device logs |
| `manage-mocks` | Add or change a scenario in the third-party provider simulator, and take it to deploy and test it live |
| `manage-ephemeral-env` | What the disposable full-stack environments are, and how QA would use them |
| `run-app-local` | Bring up, use and tear down the ephemeral environment on a Mac |

## Tool skills (25)

Each tool gets a single skill that owns its commands, flags and gotchas. Domain skills point to it instead of copying.

| Skill | Tool | Covers |
|---|---|---|
| `tool-adb` | adb, Appium/WebDriverAgent, xcrun | Physical devices: install, launch, logcat, crash buffer; the iOS signing and xcodebuild traps |
| `tool-allure` | Allure | Report layout in S3, which link works, downloading it whole or in parts, what each attachment holds |
| `tool-android-emulator` | Android SDK / AVD | Emulator without Android Studio: install, boot, wait, shut down |
| `tool-appium-mcp` | Appium MCP | Sessions (embedded or attached to Maven), reading screens, tapping, typing, app and device control |
| `tool-appium-server` | Appium server | Shared local server and sessions that outlive the console that created them |
| `tool-chrome` | Chrome / CDP | Verify a UI, measure, scrape with a session, fill forms, print to PDF, screenshots |
| `tool-claude-session` | Claude Code | Move a session to another directory, list open sessions, message them |
| `tool-copilot-review` | GitHub Copilot review | Which instruction files it reads, its limits, and how to measure rule coverage with seeded errors |
| `tool-devpost` | Devpost | Which page holds each fact, reading without a 403, gallery and form handling |
| `tool-drawio` | draw.io | Export, read and edit diagrams by script without touching the original |
| `tool-ffmpeg` | ffmpeg / ffprobe | Builds with drawtext and libass, frames, scenes, subtitles, loudness, filtergraphs that survive zsh |
| `tool-firebase` | Firebase / gcloud CLIs | CLI login without a browser, Crashlytics by API, Remote Config |
| `tool-gh` | GitHub CLI | Multiple accounts, PRs, the full diff, anchored comments, review threads, REST/GraphQL, Actions |
| `tool-gh-agentic-workflows` | gh aw | Agentic workflows: engine auth, compile, safe outputs, test on a branch, measure credits and USD per run |
| `tool-git` | git | Read another ref without touching the tree, full diffs, history, staging when the guard blocks a commit |
| `tool-grafana` | Grafana / Loki | Service-account token from the Keychain, Loki over curl and logcli |
| `tool-jev` | Jev on Vercel AI Gateway | Typed evaluation questions, thresholds, cost and gateway errors |
| `tool-maven` | Maven / surefire / JDK | Pick the JDK per run, required `-D`s and profiles, the real verdict behind `BUILD SUCCESS` |
| `tool-mongo` | MongoDB MCP | Two connections, reconnecting, reading without truncation, guarded writes |
| `tool-playwright` | Playwright | Failure rate with `--repeat-each`, re-run failures, quarantine lanes, locators and waits that don't lie |
| `tool-rundeck` | Rundeck (through Chrome) | Staging jobs: bring a microservice down or up, publish SNS messages |
| `tool-ugreen-nas` | UGREEN AI NAS | Write and validate skills for its assistant, without the device |
| `tool-worktree` | git worktree | Create and clean up worktrees from a ticket, a topic or a PR |
| `tool-xcode-signing` | Xcode signing | Renew the 7-day WebDriverAgent signature from the terminal |
| `tool-youtube` | YouTube / yt-dlp | Search, transcripts, downloads, channel activity, Studio edits |

## Integrations: MCP, API, CLI

Every row is backed by at least one skill above. Internal hostnames and project names are left out.

### MCP

| Server | Used for | Skills | Writes |
|---|---|---|---|
| MongoDB: test-environment databases | User and feature state | `manage-user-state`, `manage-dao`, `flow-recover-account`, `tool-mongo` | with an OK, plus a `find` to verify |
| MongoDB: results database | Suite results, catalog, scheduling queue | `query-suite-results`, `manage-suite`, `analyze-regression-failures`, `measure-regression-time` | with an OK |
| Appium (`appium-mcp`, UiAutomator2 + XCUITest) | Drive a real phone or emulator | `tool-appium-mcp`, the four `flow-*` skills, `inspect-device` | taps only after an OK |
| AWS API | Scripts against AWS, documentation | `manage-aws`, `measure-regression-time`, `analyze-crashlytics` | read |
| Service catalog | Map a path or service to its owner, endpoints and dependencies | `analyze-backend-error`, `query-service-catalog` | read |
| Grafana | Logs and dashboards | `tool-grafana` | read |
| Kubernetes (through an MCP hub, in the plugin design) | Cluster context for backend failures | plugin design; no skill of mine calls it yet | read |
| Ephemeral environment | Activate groups, sessions, users | `run-app-local` | in a disposable environment |
| Claude in Chrome | Web tools that have no API | `tool-chrome`, `tool-rundeck`, `tool-devpost`, `tool-youtube` | form submits after an OK |

### API

| API | Used for | Skills |
|---|---|---|
| Jira REST v3, Confluence REST v2 | Issues, defects, tasks, pages, transitions | `manage-atlassian`, `create-defect`, `create-task`, `jira-description` |
| Firebase Crashlytics, Remote Config | Crashes per version, config differences | `tool-firebase`, `analyze-crashlytics` |
| Slack (desktop app through its debugging port; a webhook as fallback) | Read, draft and send (after an OK) | the Slack skill from my personal set |
| GitHub REST / GraphQL | PRs, comments, threads, files, Actions | `tool-gh` and every `pull-request-*` skill |
| BrowserStack App Automate | Cloud runs outside Device Farm | `run-browserstack` |
| Grafana / Loki HTTP | Log queries | `tool-grafana` |
| Payment-provider mock | Payment QR generation | `create-payment-qr` |
| Vercel AI Gateway (Jev) | Typed second opinions | `tool-jev` |

### CLI

| CLI | Used for | Skills |
|---|---|---|
| `gh`, `gh aw` | PRs, Actions, agentic workflows | `tool-gh`, `tool-gh-agentic-workflows`, `schedule-suite` |
| `git` | History, diffs, worktrees | `tool-git`, `tool-worktree` |
| `aws` | Device Farm, S3, SQS, CloudWatch Logs | `manage-aws`, `download-app`, `manage-contacts-app` |
| `adb`, `xcrun`/`devicectl`, `xcodebuild` | Devices and iOS signing | `tool-adb`, `tool-xcode-signing`, `manage-contacts-app` |
| `appium` | Local server | `tool-appium-server` |
| `mvn` + sdkman | Build and run suites | `tool-maven`, `analyze-local-execution` |
| `emulator`, `avdmanager` | Android emulator | `tool-android-emulator` |
| `firebase`, `gcloud` | Firebase access | `tool-firebase` |
| `logcli` | Loki queries | `tool-grafana` |
| `maestro` | Second framework | `maestro-debug-framework` |
| Docker Compose on Colima | Ephemeral environment | `run-app-local` |
| `copilot` | Check which skills load for Copilot review | `tool-copilot-review` |
| `npx playwright`, `ffmpeg`, `yt-dlp`, `drawio` | Personal projects | `tool-playwright`, `tool-ffmpeg`, `tool-youtube`, `tool-drawio` |
