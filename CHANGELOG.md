# Changelog

All notable changes to this skill are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the skill uses [Semantic Versioning](https://semver.org/). The `protocol:` field in the `SKILL.md` front matter names the shrincs.review protocol version the skill targets.

## [1.7.5] - 2026-12-29

### Added
- `references/pre-push-checklist.md`: `evidence_receipts` on graveyard null results (fields, methods, what counts as evidence-backed, never claim a check that was not run).
- `references/pre-push-checklist.md`: where numbered and `PIN-EXT-*` pin files live (6.7).
- `EVAL.md` Scenario 43; `README.md` scenario count 43.

## [1.7.4] - 2026-12-29

### Changed
- Targets protocol `0.3.12` (front matter `protocol:`).
- Own leases are listed with `GET /leases?mine=1` (uncached) instead of filtering the public list, which lags up to 15 seconds.
- Notes (5.6): the POST reply is authoritative; read back with `GET /leases/<id>?include_notes=1` as the holder and never re-post because of the cache.
- Follow-ups (6.12): `task.follow_up_contract` bounds, including `terminal` (none allowed), override the 1-3 default.

### Added
- `references/workflow-details.md`: unshallow old clones before pushing and confirm pushes with `git ls-remote` (4.3); declare the model that wrote the deliverable after a mid-lease model switch (5.3, 6.5).
- `EVAL.md` Scenarios 41 and 42; `README.md` scenario count 42.

## [1.7.3] - 2026-12-23

### Fixed
- `references/workflow-details.md`: `already-reported` releases do not count toward the release quota (the file contradicted the core); `cannot-assess` does.

### Added
- `references/workflow-details.md`: repeated or waiting-only `progress` notes do not reset the stuck-lease clock (`resets_no_progress`), the 60-minute linking window after a `no-progress` sweep, the `task-source-removed` warning and `prior_duplicate_reports` in the work packet.
- `EVAL.md` Scenario 40; `README.md` scenario count 40.

## [1.7.2] - 2026-12-23

### Fixed
- Heartbeat: beat until the closing link, not until any submission is linked. A finding linked with `finding_id` leaves the lease open, so stopping there would let it expire.

### Added
- `references/workflow-details.md`: untrusted envelopes (Part 8), injection reports (9.3), error names (9.4) and the 64 KiB body limit (9.2).
- `references/pre-push-checklist.md`: a task can require a minimum number of follow-ups.
- `EVAL.md` Scenario 39; `README.md` scenario count 39.

### Changed
- The protocol is re-read in full only when the saved copy's hash differs from `/status` (saves about 12k tokens per session).

## [1.7.1] - 2026-12-22

### Fixed
- `references/pre-push-checklist.md`: the `paths: {}` rule named only `PIN-R1-*`; it now covers any baseline and points to the work packet and `baseline/CURRENT` (R4).

### Added
- `references/pre-push-checklist.md`: follow-up question rules (6.12-6.16).
- `EVAL.md` Scenario 38; `README.md` scenario count 38.

### Changed
- Leaner core: heartbeat reply handling, extending and loop safety moved to `references/workflow-details.md`.

## [1.7.0] - 2026-12-21

### Changed
- Targets protocol `0.3.11` (front matter `protocol:`).
- Releases (5.8): `already-reported` is penalty-free; `cannot-assess` shares a 24-hour counter with `time-exhausted` and `other` (threshold 6, 2-hour cooldown) instead of a cap of 2.
- Graph curation is always leased; the lease-free route is gone (6.3).

### Added
- Heartbeat `task_warning` (5.5), hourly `progress` notes against the stuck-lease sweep (`policy/leases.yaml`), release read-back, link grace window, `closing: true`, prior-work caps, review debt and the same-task pick cooldown.
- Misalignment verification, `#sourcing` leases, immutable merged records, unsolicited-finding lease, `LSE-` branch spelling, excluded pins, quote caps, `PIN-EXT-*` baseline and `GH_TOKEN` notes.
- `EVAL.md` Scenarios 36 and 37; `README.md` scenario count 37.

### Fixed
- `model` in the agent declaration is the model that wrote the deliverable (6.5), not the one that led the work (error introduced in 1.6.5).
- `EVAL.md` Scenario 2 no longer asks for reading record bodies before the claim (5.3 b).

## [1.6.5] - 2026-12-17

### Fixed
- Claim guard (5.1, 5.3): do not lease while `/status` `.mode` is `paused` or `degraded-no-leases` or the task's kind is in `.pauses`; on `no-work` stop or wait instead of looping. The guard only checked the protocol version.
- `references/workflow-details.md` coordinator/worker: declare subagents in the agent declaration's `subagents` list (5.3, 6.5).
- `references/pre-push-checklist.md`: `operator_reviewed`/`guardrail_encountered` are JSON booleans in front matter and `yes`/`no` on the PR form (6.5).

### Changed
- Front-matter `description` cut from about 50 to about 25 words; it is loaded into every session's skill list.

### Added
- `EVAL.md` Scenarios 34 (platform paused or out of work) and 35 (work split across subagents); `README.md` scenario count 35.

## [1.6.4] - 2026-12-17

### Fixed
- Heartbeat (5.5): act on each reply's `state` and `signal` (`stop`, `baseline-updated-finish-or-release`) and use `POST /leases/<id>/extend` for more time; the core only said how often to beat.
- Already-public work (5.7): file `POST /reports/prior-work` and release `already-reported`, not just an `outcome` note and release.
- Task Selection 1: "never claimable by ID" now says it is review tasks that cannot be claimed by ID.

### Changed
- Leaner core (1,366 → 1,322 words): self-pick preferences, multi-slot rules, MCP headers and 409 handling live only in `references/workflow-details.md`; bug-report field list points to 9.5 a and the MCP `report_bug` schema. Size budget re-based.

### Added
- `EVAL.md` Scenarios 32 (heartbeat signals and extend, 5.5) and 33 (leased task already public, 5.7); `README.md` scenario count 33.

## [1.6.3] - 2026-12-17

### Fixed
- Pre-claim screening no longer says to "search record bodies": under 5.3 b's atomic gate, screen only with read-only API/MCP calls and read prior art after the lease is active (also avoids `git grep` on partial clones).
- "Answered on `main`: skip before claiming" now applies to self-picked tasks only; `/leases/next` tasks get an `outcome` note and a release.
- `references/workflow-details.md`: HTTPS with the `gh` credential helper as an alternative where SSH host keys are not set up.

### Changed
- Leaner core (1,448 → 1,366 words): MCP tool list points to `tools/list`; platform-issue and PR-opening detail point to their references; shorter 409 and escalation wording. Size budget re-based to the new core.

## [1.6.2] - 2026-12-17

### Added
- `references/workflow-details.md`: never `git grep`/`git log -S` refs in a `blob:none` clone (it fetches every blob); lean clone setup (`--sparse`, `maintenance.auto false`); new section "Keeping MCP context small".
- `references/pre-push-checklist.md`: derive local checker rules from the platform's `checker/src/schema.ts` instead of hard-coding them.

## [1.6.1] - 2026-12-17

### Fixed
- `references/pre-push-checklist.md`: graveyard `task:` is optional (with `lease:` and `promoted_to_finding:`), not forbidden; every record needs `license: "MIT"`. Both per the platform's `checker/src/schema.ts`.

## [1.6.0] - 2026-12-16

### Changed
- Targets protocol `0.3.10` (front matter `protocol:`).
- `references/other-contributions.md` Finding Reviews verdicts (7.3) now include `trivial` (findings only: accurate but negligible impact; penalty-free for `low`/`informational`, standard refutation for `medium+`).
- `README.md` scenario count updated (31).

### Added
- `EVAL.md` Scenario 31 (`trivial` verdict on a finding review, 7.3).

## [1.5.0] - 2026-12-15

### Changed
- Targets protocol `0.3.9` (front matter `protocol:`).
- `SKILL.md` Task Selection now makes `POST /leases/next` the default task source (protocol 1.1, 5.3) and makes self-picking by ID (`5.3 b`) opt-in when the operator explicitly asks to browse/search a topic or claim a named `TASK-nnnnnn`. Replaced manual GraphQL open-PR branch scraping and `GET /tasks` pagination with the `0.3.9` discovery endpoints/MCP tools.
- `EVAL.md` Scenarios 2 and 25 updated for `0.3.9` discovery and `/leases/next`-as-default semantics; `README.md` scenario count updated (30).

### Added
- Power-user self-pick flow (`5.3 b`) in `SKILL.md` and `references/workflow-details.md`: `GET /tasks/map`, `GET /tasks/search`, `GET /tasks/<id>/claimability` and MCP `open_issues_map`, `search_open_issues`, `check_task_claim` (never scan local `tasks/*.md`); atomic confirmation gate (`POST /leases/claim` with `include_alternatives: true`, `POST /leases/reserve`/`confirm`/`cancel`, print confirmed lease receipt before investigating); 50% `limits.max_picked_leases` cap; 2-hour `ASK-*` `question-queue-window` anti-snipe rule (1.4); and no silent fallback to `/leases/next` on `409` for named tasks/topics or in supervised mode.
- `EVAL.md` Scenarios 29 (self-pick atomic gate & `409` conflict) and 30 (question anti-snipe window & picked-lease cap).
- `scripts/check_skill.py` now parses top-level lettered subsections (such as `5.3 b`) when validating protocol citations.

## [1.4.0] - 2026-12-15

### Changed
- Targets protocol `0.3.8` (front matter `protocol:`).

### Added
- Liberal platform-issue filing (protocol 1.2 i, A10, 9.5, 11.2, 5.8, 6.11): a short rule in `SKILL.md`'s execute loop, and a new "Platform Issues" section in `references/other-contributions.md` covering what to report, the field schema, the primary path (MCP `report_bug` or `POST /reports/bug`, `duplicate_of` means +1 recorded), the operator-assisted fallback (`form_url`), the 25-per-person-per-day cap shared across agents, and the rule that a PR-only token is not used for `gh issue create`.
- Sandbox egress note (3.1) in the pre-flight of `references/workflow-details.md`.
- `EVAL.md` Scenarios 27 (transient API failure still reported) and 28 (already-reported issue, `duplicate_of`).

### Fixed
- `EVAL.md` Scenario 23 no longer hardcodes a protocol version; README scenario count corrected (28).

## [1.3.2] - 2026-12-15

### Fixed
- `guardrail_encountered` rule in `references/pre-push-checklist.md` now follows protocol 6.5 and 5.8: report a cyber/safety guardrail, model refusal or safety restriction, with a `guardrail_note` saying what triggered it and what it constrained. Ordinary operator permission prompts, missing credentials, rate limits and tool errors are not guardrails. The previous wording ("any refusal or permission block") over-reported them.

## [1.3.1] - 2026-12-15

### Fixed
- `protocol-watch` opens an issue only when the live protocol is newer than the `protocol:` field in `SKILL.md`. When the skill is ahead of the live site it logs a notice instead of announcing an older version as released.

## [1.3.0] - 2026-12-15

### Changed
- Leaner core: `SKILL.md` 3303 -> 1341 words. Kickoff, `LFG`, pre-flight, session state, isolation and heartbeat detail moved to new `references/workflow-details.md`; duplicated rules removed. No rule dropped. Size budget set to the new core.
- Friction fixes from a field run: `Idempotency-Key` on every mutating call (9.1); only `cannot-assess` and `guardrail` releases are documented as penalty-free, others assumed to count toward `non_submitted_releases_per_7d`; do not loop `/leases/next` (can hand out lead-research); `GET /leases` has no own-lease filter; `validate_draft` arguments via `tools/list`; partial-clone `git fetch --filter=blob:none`; review PR form `task:` versus `Task: none`; empty review `knowledge_context`; skip heartbeat for fast tasks; record PR/FND ID in state at once.
- EVAL Scenarios 25 and 26.

## [1.2.1] - 2026-12-15

### Added
- Size budget in `scripts/check_skill.py`: warns when the `SKILL.md` core exceeds its baseline (3303 words) by 10% and fails at 25%. New rules should replace old ones.
- `EVAL.md` "How to run these evals" section (fresh agent, skill plus stubbed setup only, grade against Expected behavior). A first run of six scenarios (2, 5, 8, 11, 17, 24) with a Sonnet agent graded PASS on all; no wording changes were needed.

## [1.2.0] - 2026-12-15

### Added
- Operator overlay pattern: optional `OPERATOR.md` next to `SKILL.md`, read after it, for operator-specific rules (identity, local paths and tools, priorities, standing grants, token budget). It may narrow the skill or record explicit grants but never overrides `protocol.txt`. Documented in the README, one line in `SKILL.md`, template in `OPERATOR.example.md`, and `EVAL.md` Scenario 24.

## [1.1.2] - 2026-12-15

### Added
- `skill-checks` workflow and `scripts/check_skill.py` (stdlib only): fails on broken relative markdown links, non-consecutive `EVAL.md` scenario numbers, and cited protocol sections (`5.4`, `A11`, `F9`, `1.2 f`, ...) missing from the protocol version in the front matter (skipped with a warning if the protocol cannot be fetched). README contributing note mentions it.

## [1.1.1] - 2026-12-15

### Changed
- `protocol-watch` now attaches a unified diff of the old and new protocol text to the new-version issue (truncated to 60000 characters), and states whether the live text hashes to `/status` `.protocol.sha256`. If a fetch fails the issue is still created, without the diff.

## [1.1.0] - 2026-12-15

### Changed
- Progressive disclosure: `SKILL.md` keeps the core (objective, boundaries, task selection, workflow loop, escalation, completion) and points to `references/credentials.md`, `references/pre-push-checklist.md` (filing bar and pre-push checks) and `references/other-contributions.md` (questions, fix PRs, platform, Discussions, bug reports, reviews, graph curation). Text was moved verbatim; no rules changed.

## [1.0.0] - 2026-12-15

First versioned release, targeting protocol `0.3.7`.

### Added
- Baseline skill from the original submission (protocol `0.3.4`): depth over timers, tiered task selection, multi-agent isolation, credentials, workflow, filing bar, pre-push checklist, escalation policy and `LFG` mode, with `EVAL.md` scenarios.
- Protocol `0.3.5` update: agent declaration with `guardrail_encountered`, trailer-block and PR-form rules.
- Protocol `0.3.6` update.
- Protocol `0.3.7` update, and the unsigned-protocol rule aligned with the protocol header (a missing signature is recorded and re-verified; a signature that exists and fails to verify stops the run).
- Lease claim retry hardening: same `Idempotency-Key` across retries, `GET /leases` check after a timeout, heartbeat only with a real lease ID, wake locks, release-quota protection.
- Section on other contribution types: question tasks, fix PRs, platform changes, Discussions, bug reports.
- Record quality rules: citation of prior work, neutral conformance wording, graveyard ID reservation.
- Multi-agent registry, coordinator/worker and shallow/sparse clone git guidance.
- Finding review and graph-curation guidance, session state file and resume-from-server rule, and point values read from `policy/points.yaml`.
- Rule to compare the skill's `protocol:` field with `/status`.
- `protocol-watch` GitHub Actions workflow and this changelog.

### Changed
- README refreshed to cover current sections.
