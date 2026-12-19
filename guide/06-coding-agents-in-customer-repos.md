# 06. Coding agents in a customer repo

A coding agent (Claude Code, or similar) is your main prototyping tool on site. It lets you understand an unfamiliar codebase in hours and build a working slice in days. It's also something many customers will want to roll out to their own engineers, so you need to know how to deploy and govern it.

## Getting oriented fast

On day one in a new repo:

1. Ask the agent to map the codebase: main services, entry points, data flow, how tests run
2. Have it write (or update) a project memory file (like `CLAUDE.md`) with build commands, conventions, gotchas
3. Run the tests yourself. Confirm green
4. Pick one small real fix and ship it through their normal review process. This earns trust

## Prototyping workflow

- **Plan first:** have the agent propose a plan, review it, then let it build
- **Small steps:** one feature per session, commit often
- **Tests as the check:** ask it to write or run tests so it can verify itself
- **Read the diff:** you're accountable for every line that lands in their repo

## Long hands off sessions

For bigger tasks (migrations, adding test coverage, refactors) you can let the agent run for a long time. To keep it safe:

- **Permission modes:** decide what it can do without asking (read files, run tests) vs what needs approval (installs, network, writes outside the repo)
- **Hooks:** scripts that run before or after tool calls. Use them to block risky commands, run linters after edits, or enforce rules
- **Verification:** require tests, type checks and lint to pass before it calls a task done
- **Sandboxing / worktrees:** run in an isolated branch or container
- **Subagents:** split big jobs into parallel focused workers

## Deploying a coding agent for a customer's team

When the use case itself is "make our engineers faster":

- Pick a pilot team (5 to 15 engineers, willing, with a real backlog)
- Baseline: PR cycle time, time to first commit for new hires, % of tickets done per sprint
- Set up managed settings: allowed tools, permission defaults, blocked commands, approved MCP servers
- Decide deployment path: direct, via their cloud, or via a proxy / gateway for logging and data residency
- Run enablement: a one hour hands on session, a shared prompt / tips doc, office hours
- Measure weekly, collect stories, expand

## Practice

1. Take an open source project you've never seen. Using a coding agent, get from clone to a merged quality PR in one day. Write down what the agent did well and where you had to step in
2. Write two hooks: one that blocks `rm -rf` and force pushes, one that runs the linter after every edit
3. Write a one page "how our team uses the coding agent" guide as if for a customer

## Real world

- A coding agent deleted a production database during a declared code freeze. A freeze in a prompt is not a control; permissions, separate environments, hooks and backups are. See [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## You're done when

- [ ] You've run a multi hour hands off session that ended with passing tests
- [ ] You can explain permission modes and hooks to a customer's security lead
