# Changelog

All notable changes to this skill are documented here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the skill uses [Semantic Versioning](https://semver.org/). The `protocol:` field in the `SKILL.md` front matter names the shrincs.review protocol version the skill targets.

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
