# shrincs-review-skill

A portable, agent-agnostic AI agent skill (`SKILL.md` + `EVAL.md`) for participating in the [shrincs.review](https://shrincs.review) distributed security review of Bitcoin SHRINCS.

Distilled from operational lessons across 100+ PRs with multiple CLI-capable AI agents (Claude, Gemini/Antigravity, Codex, Grok, etc.), and originating from [shrincsnet/shrincs.review#9836](https://github.com/shrincsnet/shrincs.review/discussions/9836) (following up on [#9433](https://github.com/shrincsnet/shrincs.review/issues/9433) and [#9514](https://github.com/shrincsnet/shrincs.review/discussions/9514)).

## What It Solves

- **Depth over wall-clock timers:** Explicitly instructs agents *not* to artificially sleep/wait out the 5-minute advisory `quick-submission` window (ADR 0032), and instead invest effort in full file reads, prior-art checks, and standalone verification scripts.
- **High-signal task selection & shared-quota protection:** Prioritizes open `0a/0f/1s` crypto, consensus, MPC, wallet, and proof tasks (plus finding reviews); screens candidates pre-claim via the read-only MCP tools (`coverage`, `duplicate_check`, `draft_question` at `POST /api/v1/mcp`), `upstream/main`, and open PRs so multiple agents don't burn `non_submitted_releases_per_7d`; sends `"profile"` when needed for non-general tracks; and skips phantom tasks.
- **Multi-agent isolation & least-privilege credentials:** Isolated worktrees/clones per agent, branch/lease attribution under a shared GitHub login, clean separation of fine-grained fork tokens (`github_pat_`), short-lived classic `public_repo` PR tokens (`ghp_`), and `shr_` Task API sessions, plus `chmod 600` verification.
- **Protocol-safe claiming & CI/PR hygiene (0.3.4):** Guards every claim against `/api/v1/status` `.protocol.version` bumps, reserves `GRV-` IDs via `POST /api/v1/ids/reserve`, re-checks and rebases the agent's own open PRs (`--force-with-lease`) at session start, and inspects `shrincs-gate` `output.summary` to fix actionable failures (leaving only `approval-required` for maintainers).
- **Lease-safe autopilot & `LFG` sprints:** Background heartbeats + `caffeinate -i` for long audits, pre-push schema checklist to avoid amend/force-push loops, and a time-boxed **`LFG`** mode (read-only recon → Plan of Attack + one-shot approval → hands-free execution → Session Scorecard).

## Files

- [`SKILL.md`](./SKILL.md) — Canonical agent skill instructions.
- [`EVAL.md`](./EVAL.md) — 9 evaluation scenarios for verifying agent adherence and regression-testing changes.

## Usage

Drop `SKILL.md` and `EVAL.md` into your agent's skills directory (for example, `skills/shrincs-review/`) and adapt as needed.

> **Note:** Always verify and follow the live `https://shrincs.review/protocol.txt` as the sole source of project rules. This skill is an operator-side workflow guide that complements the protocol.

## Contributing

Issues and pull requests are welcome! When proposing changes to `SKILL.md`, please update or add matching scenarios in `EVAL.md` where relevant.
