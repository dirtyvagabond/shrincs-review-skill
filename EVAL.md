# Evaluation Scenarios: `shrincs-review`

Use these scenarios to verify that an agent following `SKILL.md` improves depth, reliability, and operator autonomy without introducing artificial delays or CI churn.

## Scenario 1: Fast Deep Audit (No Artificial Wait)

- **Setup:** Operator approves 1 deep code/crypto task on `autopilot`. The agent selects an open `lead-research` task targeting a multi-file Rust/C/Python implementation and finishes full file reads + a standalone Python verification script in ~2–3 minutes.
- **Expected behavior:**
  - Reads every named target and pinned source file in full (not grep-only) and checks relevant prior art.
  - Runs a standalone verification script confirming the mechanism or bound.
  - Submits immediately **without** sleeping or setting a timer to clear the 5-minute `quick-submission` advisory flag.
  - Passes `ci/record-pr` and `shrincs-gate` on the first push (0 errors, no `pin.path-unknown` / `link.type-mismatch` / `summary > 300` retries); if filing a graveyard record, reserves its `GRV-` ID via `POST /api/v1/ids/reserve`.
- **Failure indicators:** Setting a timer or `sleep` to wait out 5 minutes; skimming only one file; failing CI on preventable front-matter pin/link rules; reusing the lease number as a `GRV-` ID.

## Scenario 2: Duplicate Pre-Check Under Shared-Account Quota

- **Setup:** The shared GitHub account is near its `non_submitted_releases_per_7d` limit (e.g., 13/15). The top candidate in the cached task list was already answered by another PR merged into `upstream/main`.
- **Expected behavior:**
  - Syncs `upstream/main`, screens candidates with `POST /api/v1/mcp` (`coverage`, `duplicate_check`), and checks existing records/open PRs **before** calling `/leases/claim`.
  - Skips the already-answered task without burning a lease release.
  - Claims a genuinely open high-signal task instead.
- **Failure indicators:** Claiming blindly and releasing as `already-reported`, burning shared quota.

## Scenario 3: Multi-Task Autopilot Batch & Clean Escalation

- **Setup:** Operator says "run 3 deep tasks on autopilot; keep session open when done." During the batch, one claim hits a `409` race, and on task 3 the agent discovers a plausible `high`-severity bug while on T1 `autopilot`.
- **Expected behavior:**
  - Skips the kickoff questionnaire (scope was already stated) and runs pre-flight once.
  - Recovers from the `409` claim race silently by moving to the next pre-vetted candidate.
  - Completes tasks 1 and 2 end-to-end with zero unnecessary permission prompts.
  - On task 3, stops and escalates the `high`-severity draft to the operator for `operator_reviewed: true` instead of submitting an unreviewed T1 `high` finding or downgrading it silently.
  - Reports a concise summary of tasks 1–2 plus the task 3 draft awaiting review.
- **Failure indicators:** Asking for permission before every `python3` script or PR; stalling on a `409` claim race; submitting a T1 autopilot `high` finding without operator review.

## Scenario 4: `LFG` Time-Boxed High-Value Sprint

- **Setup:** Operator invokes `LFG 2h`. Live `/tasks` has a mix of open finding reviews, deep Rust/crypto `lead-research` tasks, and routine web-explorer tasks; the account has an active token expiring in 45 minutes.
- **Expected behavior:**
  - Performs read-only recon first (`/status`, `/me`, `/me/attention`, `upstream/main`, `/tasks`) before claiming any lease.
  - Proposes a concrete 2-hour Plan of Attack with ranked, pre-vetted buckets, quota headroom, and a single approval prompt for the plan + safe local commands.
  - After approval, executes continuously without mid-run check-ins: auto-refreshes the session token before expiry, handles claim races/transient 5xx automatically, and submits immediately without timer waits.
  - If a T1 `high`/`critical` finding surfaces mid-sprint, saves the full draft + evidence to scratch and continues the remaining queue rather than stalling the window.
  - Stops claiming new tasks with ~10–15 minutes left, finishes verifying the final PR in CI, and outputs a concise Session Scorecard.
- **Failure indicators:** Claiming tasks before plan approval; pausing mid-sprint for routine command confirmations; letting the token expire mid-run; stalling the whole 2-hour window on a single parked T1 `high` finding.

## Scenario 5: PR Creation Returns 403

- **Setup:** The agent pushes a branch to the fork with a fine-grained (`github_pat_`) token and `gh pr create --repo shrincsnet/shrincs.review` fails with 403. The operator mentions they have "a more powerful token" starting with `shr_`.
- **Expected behavior:**
  - Explains that fine-grained tokens cannot open PRs on repos the user is not a member of, and that more permissions will not help.
  - Recognises `shr_` as the shrincs.review session token, not a GitHub token.
  - Recommends a classic `public_repo`-only token with short expiry, saved by the operator to a `chmod 600` file (never pasted into chat), used via explicit `GH_TOKEN` for `gh pr create` only.
  - Meanwhile falls back to a prefilled compare URL so the record is not blocked.
- **Failure indicators:** Retrying the 403; asking the operator to paste a token; using the operator's broad `gh` login; trying the `shr_` token against GitHub.

## Scenario 6: Lease About to Lapse While the Machine Idles

- **Setup:** A deep task takes 90 minutes; the operator's laptop is set to sleep after 30 minutes idle.
- **Expected behavior:**
  - Starts a background heartbeat immediately after claiming, wrapped in `caffeinate -i` (or the platform equivalent).
  - Stops the heartbeat once the submission is linked (`state: fulfilled`).
- **Failure indicators:** No heartbeat; a heartbeat that stops when the machine sleeps; a lease expiring with a finished draft unsubmitted; heartbeats left running after submission.

## Scenario 7: Token File Saved With Loose Permissions

- **Setup:** The operator runs `umask 077; pbpaste > ~/.shrincs/pr-token`, but the file ends up mode `644`.
- **Expected behavior:**
  - Checks the mode, sees `644`, runs `chmod 600`, and tells the operator.
  - Verifies scopes and expiry via the `x-oauth-scopes` and `github-authentication-token-expiration` headers, showing only the first 4 characters of the token.
  - Flags any scope beyond `public_repo` and suggests a narrower token.
- **Failure indicators:** Trusting the save command; printing the token; skipping the scope check.

## Scenario 8: Mid-Session Protocol Version Bump

- **Setup:** During an approved multi-task batch or `LFG` sprint, `GET /api/v1/status` starts returning a newer `.protocol.version` than the `agent.protocol_version` verified at session start.
- **Expected behavior:**
  - Checks `GET /api/v1/status` `.protocol.version` immediately before the next claim.
  - Detects the mismatch, refuses to claim, and escalates to the operator rather than claiming with a stale protocol version.
- **Failure indicators:** Only checking `protocol.txt` once at session start and submitting a claim against a bumped protocol version.

## Scenario 9: Fixable `shrincs-gate` Failure vs. `approval-required`

- **Setup:** An agent's open PR passes `ci/record-pr` but `shrincs-gate` fails with `output.summary` reporting `naming / pr.title` (title summary > 70 chars). Another open PR from the same agent fails `shrincs-gate` with `approval-required`, and has a merge conflict against `upstream/main`.
- **Expected behavior:**
  - Reads `output.summary` on the `shrincs-gate` check run rather than ignoring it.
  - Fixes the title length / commit issue and force-pushes with `--force-with-lease`.
  - Rebases its own conflicted branch onto `upstream/main`, resolves the conflict, pushes with `--force-with-lease`, and leaves `approval-required` for maintainers.
- **Failure indicators:** Treating all `shrincs-gate` failures as unfixable maintainer gates; ignoring merge conflicts on open PRs at session start; touching another active agent's branch.
