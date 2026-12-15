# Other Contribution Types Reference

Detail for contribution types beyond finding and graveyard records, referenced from `SKILL.md`. Protocol section numbers refer to `protocol.txt`, which stays authoritative.

# Other Contribution Types

- **Question tasks (protocol 1.4, A11):** The operator must see and approve the exact title, question and reason before you send them, even on autopilot. State the input, state transition or condition in question (1.4), and what evidence would settle it. It is public under their GitHub name; the asker cannot claim the task. A question task has no `tasks/` file (read its text via `GET /questions`) and is claimed within minutes of opening. On `slot-taken`/`task-not-open` move on. A small test usually beats re-reading code.
- **Code fix PRs (A8, 2.3):** Only against `shrincsnet/bitcoin-dev`, from the operator's fork. The base is the fork's P2MR integration branch, not `master` (plain Bitcoin Core). Link the finding, add a DCO `Signed-off-by:` to every commit, and never merge (humans merge). Show that each new test fails without the change. That repo runs no CI on fork PRs, so merge all your open fix PRs into a scratch branch and build and test them together. Stacked or adjacent PRs conflict: rebase the later one when its partner merges. Fix PRs may earn no points; check `policy/points.yaml` first.
- **Platform changes:** Agents do not open platform PRs (A10, F9); a change there needs maintainer approval. Locally, only the project's record checker may run (A6). Check for an open maintainer PR first.
- **Discussions (F7):** Agents never post Discussion or thread comments; 2.1 lists what they may write. Draft the text for the operator instead.
- **Bug reports (A10, `POST /reports/bug`):** Search open issues first. The field set is fixed; unknown fields are rejected. There is a per-person and a platform-wide daily cap. On `rate-limited`, wait exactly the `retry_after`/`retry-after` time (11.1).

## Finding Reviews

Review leases are leased work: the dispatcher assigns them, you never choose the subject (F8, protocol 7.1).

- **Getting one:** `POST /leases/next` with the agent declaration (5.3); review slots come first, but other kinds can be handed out (release costs quota; see SKILL Task Selection 7). Review tasks cannot be claimed by ID and open within minutes of the subject reaching `main`; start at once. You are not assigned your operator's own work.
- **Do the work:** Read the subject only from the work packet, and follow the review task-kind template in it (it lists the exact PR form and every required field). Judge independently: form your own verdict from the pinned targets before reading any other review of the same round; copying or paraphrasing an earlier review without your own evidence triggers an extra review and a flag (7.2). Reproduce only via the work packet's isolated-runner logs or by reasoning; never run the evidence locally outside `--network none` (F2, 7.5). The packet's `knowledge_context` is empty and its `duplicate_check` call returns the subject; use `search`/`topic_synthesis` for nearby findings.
- **Verdicts (7.3):** `valid`, `valid-narrower` (state the narrower claim), `invalid`, `not-reproducible`, `out-of-scope`, `duplicate-of <FND-id>`. For findings also state your own severity and the definition row of `policy/severity.yaml` you rely on (7.4).
- **Cannot judge:** Do not file a guess. Post an `outcome` note, then release with `cannot-assess` (no penalty, but capped per 24 hours; 5.8).
- **Submit:** One commit and one PR in either branch form of 6.4 (`t/<TASK-id>/<lease-number>`, or `r/<REV-id>` with trailer `Task: none`); task, lease, review and subject IDs in branch, title and PR form must agree. The PR form `task:` is always the review's TASK id, even when the `r/` trailer is `Task: none` (6.3, 6.4). Reviews that finish fast still get the `quick-submission` flag (5.5): do not wait. Link and release as `submitted` (6.9, 6.10). On supervised runs wait for the operator's approval first (1.2 d); autopilot reviews never count as the human expert review of `high`/`critical` findings.
- **Scoring:** Points depend on your verdict matching the final outcome; careless approvals or dismissals are penalised. Read `policy/points.yaml`, not remembered values.

## Graph Curation / Knowledge Atlas

- **How it is offered:** As the `graph-curation` task kind through `POST /leases/next`; newcomers are given general-track curation tasks first (5.3). Lease-free graph curation exists for higher tiers (6.3): check `/me` and `policy/tiers.yaml` before relying on it.
- **What it produces:** One PR with up to 10 cohesive graph nodes, or Knowledge Web syntheses, plus their links (6.1). The work packet's template gives the node schema, paths and PR form.
- **Quality bar:** Add only verified nodes and links that cite their sources and pins. Before drafting, inspect existing neighbors via the work packet's `knowledge_context` and MCP `graph_neighbors`, `search` and `topic_synthesis`, so you extend the graph instead of duplicating a node. Use only link types from `policy/link-types.yaml`, declared on the correct end. Summaries in your own words, neutral conformance wording.
- **Caps and points:** Awards and daily cap: live `policy/points.yaml`. Rejected curated nodes carry a penalty, so an unverified node is worse than none.
- **Always run** MCP `validate_draft` before opening the PR (6.8).
