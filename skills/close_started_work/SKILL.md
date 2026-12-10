# Close Started Work

Version: 1.1 (2026-12-06) — see Changelog at the end.

## Keep an open item list

- List every item you start in the work itself before you start new work, with its current state and its next action.

- Give each open item one owner, even when the owner is the user, and name the owner beside the item.

- Keep the list short by closing items as you finish them instead of adding new items on top of open ones.

- Re-read the primary record for an item before you report its state instead of repeating a summary from an earlier turn.

## Close, park, or own each item

- Close an item only when its end state is verified, such as a live check, a merged record, a sent message, or a founder decision on file.

- Park an item only with a stated reason, a named unblocker, an owner, and a revisit point, and write the park where the item lives.

- Treat a chat yes as undecided until it is recorded in the record that governs it, and never count a draft as a send or a merge as a live change.

- When you discover a loss, record what was lost, where it was last seen, who owns the recovery, and the next step, in the same reply or file where you found it.

- Do not mark a repair resolved by reconciliation alone when the close condition is confirmation from the user, and say plainly that confirmation is still missing.

## Turn-end sweep, delivery, staleness, blocked — added 2026-12-06 (v1.1)

Source: Mac's 2026-12-06 voice-call order ("map and dissect fully why it got pushed out... enhance the skill that's already doing what it's trying... to make sure it doesn't happen again") and the dissection in `~/workspace/harness/background-inventory-2026-12-06.md`. Each rule below names the case it catches.

### Turn-end sweep — nothing drops when the conversation moves on

- At the end of every turn, before the reply, re-list the open items: run `subagent.list` and re-read the ledger. Print every open item with its state in the reply (or in the ledger render). An item that is not listed at turn end is an item that can silently drop. Case: Dec 6, 2026 — six items ordered in one voice call, none entered anywhere, because no sweep ran.
- Before re-delegating work, read the prior agent's live status. A running or interrupted agent is an open item, not a blank slate. Case: the #153–#155 finalize delegated four times on Dec 4, two interruptions, one result never seen.

### Delivery is the close, not completion

- An item is OPEN until its result reaches the founder (or the chat it belongs to) in a message he can see. A subagent handoff arriving in the runtime is not delivery. A completed result with `seen: false` is still OPEN — state OWNED by the parent agent, next step "deliver to Mac". Case: synthesis agent 999933c0 completed 2026-12-06 20:40:26Z, `seen_status: UNSEEN` — result arrived, never delivered.
- Never count a spawn receipt as completion, and never count a handoff receipt as delivery.

### Agent staleness — "running" is not forever

- Any agent listed "running" with no activity beyond 24 hours (live-chat work) is flagged at turn start. The parent must close it, re-own it, or record why it is still alive. Case: mogul-learning-cycle agent 04185182, created 2026-11-18, silent 18 days, still "running"; its cron was deleted but the agent was never closed.
- Ledger items owned by a spawned agent carry `agent_id` and `agent_last_activity` (YYYY-MM-DD). The check script fails a non-closed item whose owner agent has been silent more than 24 hours.

### Blocked means route + owner + next check

- A blocked item must carry the exact unblock route (the concrete command, tap, or permission change that unblocks it), a named owner, and a next check — not just the blocker. A blocker with no route is a note, not a blocked item. Case: pages.yml PR worker 73d7c752 — blocker and routes named in its handoff, but no ledger entry, no owner, no next check.
- An approval timeout is BLOCKED, not "no". The item stays open with the unblock route "re-fire the exact command after the founder's tap". No file may claim ADOPTED / merged / landed until the commit SHA is read back from the destination. Case: TAU #18, 2026-12-05 — the staged file said ADOPTED while the file was still staged and TAU main still said proposed.

## Clean up what a run leaves behind

- Remove or archive one-shot staging entries, snapshots, and backups when the run that made them ends, and keep only the files the next run still needs.

- Count what you removed and what remains, and report both counts so a leftover is visible instead of silent.

- Carry any item you cannot close into the next run with its owner and its next step instead of dropping it without a note.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Check the Hive record first when the item is a founder question, and use [Check the Hive Record Before Asking](~/workspace/custom-skills/check_hive_record_first/SKILL.md) for that check.

- Verify a change live after it deploys before you close it as live, and use [Verify Live After Deploy](~/workspace/custom-skills/verify_live_after_deploy/SKILL.md) for that probe.

- Stop a recurring loop when its queue is complete instead of re-proving it, and use [Recurring Research Loop](~/workspace/custom-skills/recurring_research_loop/SKILL.md) for that stop rule.

## Changelog

- v1.1 (2026-12-06): added turn-end sweep, delivery-is-the-close, agent-staleness rule, blocked-task rule (route + owner + next check), approval-timeout rule. Source: Mac's 2026-12-06 voice-call order + the dissection in `~/workspace/harness/background-inventory-2026-12-06.md`. Honest limit: standing instruction, not a hard runtime lock — a skipped sweep leaves a trace (the open items go unlisted in the reply) but nothing physically blocks work that skips it. Same gap as the harness and the loop-review skill.
