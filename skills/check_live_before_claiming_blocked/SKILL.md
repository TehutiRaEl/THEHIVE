# Check Live Before Claiming Blocked

## Try the live route first

- Run a live check before you state that a task is blocked or impossible.

- Try the route that could prove the block wrong, such as a signed in browser for a page or a shell command for a system fact, before you report the block.

- Treat a failure in one route as a failure of that route only, and try the next route before you generalize.

- Do not state a count of zero or a claim of no way until the live routes that could produce a result have been tried.

## Name what you tried

- Name the exact check you ran and what it returned beside every block claim you make.

- Say which route failed and how it failed, and say which route you have not tried yet.

- Keep the block claim narrow to the route that failed, and do not extend it to the whole task.

- Correct the claim at once when a live check succeeds after a block claim, and name the check that proved it wrong.

## Widen the search at a wall

- Widen the search for another free route when the first route fails instead of stopping at the wall.

- Try a different tool, a different sign in state, or a different source before you report that nothing exists.

- Ask the user for one specific input only when no live route can answer the question, and name the routes you already tried in that question.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Use [Answer Directly and Execute](~/workspace/custom-skills/answer_directly_execute/SKILL.md) when the question needs a direct answer and immediate action.

- Use [Verify Free Tier and Sign-In Claims Live](~/workspace/custom-skills/verify_free_tier_and_signin_live/SKILL.md) when the claim is about a provider plan or a sign in path.

- Use [Verify Live After Deploy](~/workspace/custom-skills/verify_live_after_deploy/SKILL.md) when the claim is that a merged change is live.
