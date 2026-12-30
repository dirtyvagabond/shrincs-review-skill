# shrincs-review-skill

A portable, agent-agnostic AI agent skill (`SKILL.md` + `references/` + `EVAL.md`) for participating in the [shrincs.review](https://shrincs.review) distributed security review of Bitcoin SHRINCS.

Distilled from operational lessons across 100+ PRs with multiple CLI-capable AI agents (Claude, Gemini/Antigravity, Codex, Grok, etc.), and originating from [shrincsnet/shrincs.review#9836](https://github.com/shrincsnet/shrincs.review/discussions/9836) (following up on [#9433](https://github.com/shrincsnet/shrincs.review/issues/9433) and [#9514](https://github.com/shrincsnet/shrincs.review/discussions/9514)).

## What It Solves

- **Depth over wall-clock timers:** Prohibits artificially sleeping out advisory submission-speed flags, favoring full file reads, reproducible verification tests, prior-art checks, and mutation-checked test PRs when open questions run out.
- **High-signal task selection & quota protection:** Prioritizes high-impact crypto, consensus, MPC, wallet, proof, and review work; checks slot availability and screens existing records and open PRs before claiming so shared accounts don't burn release quotas. Screening is MCP-first (`coverage`, `duplicate_check`, `context_pack`, `topic_synthesis`), and the work packet's `knowledge_context` is read and its recommended MCP calls run before analysis.
- **Multi-agent isolation & least-privilege credentials:** Isolates clones and branches per agent (one writer per built/tested clone, coordinator verification), and relies on fork-only push credentials plus a prefilled compare URL, a short-lived `public_repo` token or a dedicated machine account for opening PRs, rather than broad GitHub tokens.
- **Protocol safety & PR hygiene:** Checks protocol hashes and signing status, treats an unsigned or not-yet-signed protocol as recommended-check only per the protocol header (record it, re-verify later, stop only if a signature exists and fails), guards every claim against version bumps, keeps open PRs rebased and green, and fixes actionable gate failures.
- **Session handoff:** Keeps a small scratch-dir state file (leases, branches, PRs, parked drafts, next steps) and reconciles it with `/me/attention` and `GET /leases?mine=1` on restart, so a dead session never strands a lease.
- **Lease and retry safety:** Reuses the same `Idempotency-Key` across retries, checks `GET /leases?mine=1` after a timed-out claim before claiming again, starts heartbeats only once a lease ID exists, keeps the machine awake, stops background loops when the decision changes, and protects the release quota.
- **Record quality:** Filing bar for findings vs. graveyard records (with current point values read from `policy/points.yaml` rather than hard-coded), a pre-push schema and CI checklist, prior-work citations (`prior_breaks` / `prior_holds`) in every record, and neutral conformance wording instead of "vulnerability" or "exploit".
- **Other contribution types:** Finding reviews (independent verdicts, release rules), graph curation with duplicate checks, operator-approved question tasks, fix PRs against `shrincsnet/bitcoin-dev` with mutation-checked tests, platform-change and Discussion boundaries, and bug reports.
- **Lease-safe autopilot & `LFG` sprints:** Manages lease heartbeats and wake locks for long audits, validates records before pushing, and supports time-boxed hands-free sprints with a one-shot plan approval and closing scorecard.

## Files

- [`SKILL.md`](./SKILL.md) — Canonical agent skill instructions.
- [`references/`](./references) — Detail loaded on demand from `SKILL.md`: `credentials.md`, `pre-push-checklist.md` (filing bar and pre-push checks), `other-contributions.md`, `workflow-details.md` (kickoff, LFG, pre-flight, state, isolation).
- [`CHANGELOG.md`](./CHANGELOG.md) — Release notes; `SKILL.md` front matter carries the skill `version` and the targeted `protocol`.
- [`.github/workflows/protocol-watch.yml`](./.github/workflows/protocol-watch.yml) — Daily check that opens an issue "Protocol <version> released" when the live protocol differs from the skill's `protocol:` field.
- [`EVAL.md`](./EVAL.md) — 43 evaluation scenarios for verifying agent adherence and regression-testing changes.

## Usage

Drop `SKILL.md`, the `references/` folder and `EVAL.md` into your agent's skills directory (for example, `skills/shrincs-review/`) and adapt as needed.

> **Note:** Always verify and follow the live `https://shrincs.review/protocol.txt` as the sole source of project rules. This skill is an operator-side workflow guide that complements the protocol.

## Operator overlay

Keep this skill unmodified and put your own rules in a separate `OPERATOR.md` next to `SKILL.md` (start from [`OPERATOR.example.md`](./OPERATOR.example.md)). The agent reads it right after `SKILL.md`. Typical contents:

- your identity (GitHub account, how the agent should address you);
- local paths and tools (clone locations, scratch directories, which CLI to use);
- priorities (for example, which task kinds to favour for points);
- standing exceptions you explicitly granted (for example, a question task you pre-approved);
- a token or time budget.

Rules in `OPERATOR.md` may narrow the skill (do less, ask more) or record explicit operator grants. They never override `protocol.txt`: if a rule conflicts with the protocol, the protocol wins and the agent tells you. To update the skill, replace only the upstream files (`SKILL.md`, `references/`, `EVAL.md`, and so on); your `OPERATOR.md` stays untouched.

## Contributing

Issues and pull requests are welcome! When proposing changes to `SKILL.md`, please update or add matching scenarios in `EVAL.md` where relevant, bump `version:` in the `SKILL.md` front matter, and add an entry to `CHANGELOG.md` with each `SKILL.md` change. The `skill-checks` workflow runs `python3 scripts/check_skill.py` on every pull request; run it locally first. It fails on broken relative links, non-consecutive `## Scenario N` headings in `EVAL.md`, and protocol sections cited in `SKILL.md` or `references/` (for example `protocol 5.4`, `(6.8)`, `§4.1`, `A11`, `F9`, `1.2 f`) that do not exist in the protocol version named in the front matter. If the protocol text cannot be fetched, only that last check is skipped, with a warning.

## Acknowledgments

Special thanks to [kajover](https://github.com/kajover), whose field testing and detailed protocol `0.3.4`/`0.3.5` feedback shaped many of the skill's operational guards, CI/PR hygiene rules, and robustness improvements—effectively co-developing this skill.
