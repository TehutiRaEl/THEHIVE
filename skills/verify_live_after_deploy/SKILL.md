# Verify Live After Deploy

## Separate merge from deploy from live

- Treat a merge as code on main only, never as a live change.

- Treat a deploy as a separate step after the merge, and name whether it has happened before you claim anything is live.

- Treat a change as done only after it is deployed and verified live, in that order.

- Record the live version or live SHA beside any claim that a change is live, and never claim live equals main without that live check.

## Probe the changed path live

- Run a live probe that exercises the exact path the change touched, such as a heartbeat or a generate call when the change replaces a model voice.

- Read the real answer from the live probe, and treat an empty response, a 401, or a 404 as a failed probe.

- Do not accept a smoke test as proof when it does not invoke the changed path, and say what the test does not cover.

- Check the live system again after a provider cutoff or a model retirement, because a change that was healthy before the cutoff can fail after it.

## Report only what live showed

- Name the live source, the check time, and the result beside every claim that a service is working.

- Say what is still unproven when a deploy has not happened or a live probe has not run, and name the next step that would prove it.

- Correct a merged means live claim at once when a live check shows the old code is still running.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Verify a free tier allowance, a sign-in path, or a one tap claim live before you assert it, and use [Verify Free Tier and Sign-In Claims Live](~/workspace/custom-skills/verify_free_tier_and_signin_live/SKILL.md) for that check.

- Check the Hive record first when the claim is a founder decision, and use [Check the Hive Record Before Asking](~/workspace/custom-skills/check_hive_record_first/SKILL.md) for that check.
