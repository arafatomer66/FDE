# 06. Coding agents in a customer repo

> **Time:** about 6 hours · **Before this:** modules 02, 04 · **You'll be able to:** work safely with a coding agent in a repo you don't own, and set it up for a customer's team

A coding agent (Claude Code, or similar) is your main prototyping tool on site. It lets you understand an unfamiliar codebase in hours and build a working slice in days. It's also something many customers will want to roll out to their own engineers, so you need to know how to deploy and govern it.

The examples use Claude Code because I can point you at exact config. The ideas (memory file, permissions, hooks, plan first, isolation) carry over to other agents. Config shapes change, so check the [official docs](https://code.claude.com/docs/en/overview) before you copy anything into a customer repo.

## Day one in their repo: a worked session

You've just been given access to Tidewell Freight's `support-tools` repo (our example customer). Here's how the first day goes.

**1. Before you start the agent.** Clone, make a branch, read the README yourself. Check which environment your credentials point at. If your `.env` has a production database URL in it, stop and ask for a dev one. This one check would have prevented the Replit incident (see Real world below).

**2. Start in plan mode.** In plan mode the agent reads and explores and writes a plan, and its file edits wait for your approval. Start with `claude --permission-mode plan`, or press Shift+Tab during a session to cycle modes.

```
You: Map this repo for me. Main services, entry points, how a Zendesk
     webhook becomes a row in Postgres, and how tests run. Don't change anything.
```

Read the answer against the code. Open two of the files it names and check it didn't make things up.

**3. Run the tests yourself.** Not through the agent. You want to know the suite is green (or which tests were already failing) before anything changes.

**4. Write the project memory file.** Run `/init` to get a first draft of `CLAUDE.md`, then edit it by hand (example below). Ask their engineers to review it like any other PR. They'll correct things, and that's a free onboarding session for you.

**5. Ship one small real fix.** Pick a real, boring ticket from their backlog. Plan, build, run tests, read every line of the diff, open a PR through their normal review. A small merged PR on day one buys more trust than a big demo.

**6. Write down what you learned.** Gotchas go into `CLAUDE.md`. Open questions go to your champion.

## The project memory file

`CLAUDE.md` in the repo root is loaded at the start of every session. Keep it short and specific. It's instructions, not documentation. There's also `~/.claude/CLAUDE.md` for your personal preferences and `CLAUDE.local.md` for private notes on this project (add it to `.gitignore`).

An example for Tidewell Freight (fictional):

```markdown
# support-tools

Internal tools for the Tidewell Freight Co. support team. Python 3.12, FastAPI, Postgres.

## Commands
- Install: `make install`
- Tests: `make test` (uses a local test DB, never a shared one)
- Lint and types: `make lint`
- Run locally: `make dev`

## Layout
- `api/` FastAPI app. Routes in `api/routes/`, one file per resource
- `integrations/zendesk/` webhook handlers and the sidebar app backend
- `integrations/orders/` read only access to the orders DB
- `prompts/` prompt files, versioned. Never inline a prompt in code
- `evals/` eval cases and the runner

## Rules
- Never connect to production. Local and staging only. If a task seems to need production data, stop and ask
- Schema changes go through Alembic migrations in `migrations/`. Never run DDL by hand
- The orders DB is read only for this service. Don't add write queries
- Refund limits and eligibility rules live in `api/rules.py`, not in prompts
- No customer names, emails or addresses in logs or test fixtures. Use `tests/factories.py`
- Every PR needs tests. Run `make test` and `make lint` before saying a task is done

## Gotchas
- Zendesk webhooks can arrive twice. Handlers must be idempotent (see `integrations/zendesk/dedupe.py`)
- Order IDs are strings with leading zeros. Don't cast to int
```

Notice the "never connect to production" line. It helps, because the agent will usually follow it. But it's a request, not a control. The next two sections are the controls.

## Permissions

Permission rules live in settings files. The shared project file is `.claude/settings.json` (commit it). Your personal overrides go in `.claude/settings.local.json`. There's a user level file at `~/.claude/settings.json`, and organisations can push managed settings that sit above all of them.

A starting point for the Tidewell Freight repo:

```json
{
  "permissions": {
    "allow": [
      "Bash(make test *)",
      "Bash(make lint)",
      "Bash(git status)",
      "Bash(git diff *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./secrets/**)",
      "Bash(git push *)",
      "Bash(psql *)"
    ]
  }
}
```

What to know:

- Rules are checked deny first, then ask, then allow. A deny always wins
- `allow` means "don't prompt me for this". Anything not listed still asks you first in the default mode
- `Read(./.env)` blocks the agent's file reading tool. It doesn't stop `cat .env` in a shell, so think about both
- The docs are honest that Bash patterns are fragile and aren't a security boundary. A rule catches the command the agent usually writes, not every way to do the same thing

So permissions are your first layer, not your only one. Details: [permissions docs](https://code.claude.com/docs/en/permissions).

## Hooks

A hook is a script that Claude Code runs at a fixed point, for example before every tool call. It runs outside the model, so the model can't talk its way past it. A `PreToolUse` hook that exits with code 2 blocks the call, and whatever it wrote to stderr goes back to the agent as the reason.

Register it in `.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-destructive.sh"
          }
        ]
      }
    ]
  }
}
```

And the script (needs `jq`, and `chmod +x`):

```bash
#!/bin/bash
# .claude/hooks/block-destructive.sh
# Reads the tool call as JSON on stdin. Exit 2 blocks it and sends stderr back to the agent.
INPUT=$(cat)
COMMAND=$(echo "$INPUT" | jq -er '.tool_input.command // ""') || {
  echo "Blocked: could not read the hook input." >&2
  exit 2
}

block() {
  echo "Blocked by project hook: $1" >&2
  exit 2
}

if echo "$COMMAND" | grep -Eq 'rm[[:space:]]+-[a-zA-Z]*(r[a-zA-Z]*f|f[a-zA-Z]*r)'; then
  block "rm -rf is not allowed here. Delete the specific files instead."
fi
if echo "$COMMAND" | grep -Eiq '(drop|truncate)[[:space:]]+(table|database|schema)'; then
  block "DROP and TRUNCATE are not allowed. Write a migration and ask a human to run it."
fi
if echo "$COMMAND" | grep -Eq 'git[[:space:]]+push.*(--force|[[:space:]]-f([[:space:]]|$))'; then
  block "Force push is not allowed."
fi
exit 0
```

I tested this one: it blocks `rm -rf build`, `psql -c "drop table orders"` and `git push --force`, and lets `make test` through. It also misses `rm -r -f build`. That's the lesson. A pattern matching hook is a safety net for the obvious mistakes. It is not a wall. The wall is that the agent's credentials can't reach production at all.

Other good uses for hooks: run the linter after every edit, block edits to `migrations/` that are already applied, log every command to a file for the customer's audit. Details: [hooks guide](https://code.claude.com/docs/en/hooks-guide).

## Plan first workflow

This is the loop I use for every piece of work:

1. **Spec.** Point the agent at the written spec or ticket (module 18). "Read `docs/spec.md` section 3"
2. **Plan.** In plan mode, ask for a plan: files to change, tests to add, what it will not touch
3. **Review the plan.** This is where you catch the wrong approach for the price of reading one page. Push back. "Don't add a new dependency, use the existing HTTP client"
4. **Build in small steps.** One feature per session. Commit after each step that passes
5. **Verify.** The agent runs tests, lint and type checks. "Done" means those are green, not that the agent says so
6. **Read the diff.** All of it. You're accountable for every line that lands in their repo

When a session goes wrong, `/rewind` can restore files the agent edited to an earlier point. It doesn't undo what shell commands did (a deleted file, a migrated database). Git is your real undo, which is why you commit often.

## Subagents

A subagent is a helper with its own context window, its own instructions and its own tool list. You define one as a markdown file in `.claude/agents/` with `name` and `description` in the frontmatter (plus optional `tools` and `model`).

| Use a subagent when | Skip it when |
|---------------------|--------------|
| The work splits cleanly: "review this diff for security issues" while you carry on | The task needs the full conversation so far. A subagent starts with only what it's told |
| A search would flood your main session with file contents you don't need to keep | It's a two minute job. The handoff costs more than it saves |
| You want a narrower tool list for a risky job (a read only reviewer) | Several of them would edit the same files at once |
| You want a second opinion that isn't anchored on the first | You can't check the result. It comes back as a summary and summaries drop detail |

The cost is real: more tokens, and you only see the summary. Give a subagent a narrow task, tell it what's already been ruled out, and check its work like you'd check a new colleague's.

## Long hands off sessions

For bigger jobs (adding test coverage, a migration across many files, a refactor) you can let the agent run for a long time. Run this checklist first:

- [ ] **Credentials:** nothing in the environment can reach production. Dev database, dev API keys, no cloud admin role
- [ ] **Isolation:** a separate branch or git worktree at least. Better, a container or VM with only the repo mounted
- [ ] **Sandbox:** turn on shell sandboxing (`/sandbox`) so writes stay in the project folder and network access is limited. The docs say this isn't a full security boundary either, which is why the container matters for risky work
- [ ] **Permissions:** allow list for the commands it needs (tests, lint, build). Deny list for secrets, push, database clients
- [ ] **Hooks:** the destructive command hook above is in place and you've tested it by asking the agent to run a blocked command
- [ ] **Clean start:** everything committed, so `git diff` at the end shows only the agent's work
- [ ] **Definition of done:** written in the prompt. "Done means `make test` and `make lint` pass and you've listed anything you skipped"
- [ ] **Budget:** a cap on spend or time. In non interactive mode (`claude -p "..."`), `--max-budget-usd` sets a spend cap and `--allowedTools` limits the tools
- [ ] **No push:** the agent commits locally. A human reviews and pushes
- [ ] **Backups:** if any data store is in reach, there's a backup you have actually restored once

Don't use the mode that skips all permission prompts on a customer machine. If a task seems to need it, the task needs a disposable container instead.

## Deploying a coding agent for a customer's team

When the use case itself is "make our engineers faster":

- Pick a pilot team (5 to 15 engineers, willing, with a real backlog)
- Baseline: PR cycle time, time to first commit for new hires, share of sprint tickets finished
- Set up managed settings with their security lead: allowed tools, permission defaults, blocked commands, approved MCP servers
- Commit the shared pieces to each repo: `CLAUDE.md`, `.claude/settings.json`, hooks, any subagents and skills (module 08)
- Decide the deployment path: direct, via their cloud, or via a proxy or gateway for logging and data residency (module 05)
- Run enablement: a one hour hands on session in their own repo, a shared tips doc, weekly office hours
- Measure weekly, collect stories, expand

When their security lead asks "what stops it doing something stupid?", your answer has four layers, weakest to strongest: instructions in the memory file, permission rules, hooks, and an environment where the dangerous thing isn't reachable. Say plainly which layer does what.

## Practice

1. Take an open source project you've never seen. Using a coding agent, get from clone to a merged quality PR in one day. **Deliverable:** the PR link plus ten lines on what the agent did well and where you had to step in
2. Write a `CLAUDE.md` for that project by hand, under 40 lines. **Deliverable:** the file, reviewed by someone who knows the project if you can find one
3. Install the destructive command hook above. Ask the agent to run `rm -rf` on a scratch folder and confirm it's blocked. Then find one command that gets past it and fix the hook. **Deliverable:** the improved script and a note on what still gets through
4. Write a second hook that runs the linter after every file edit. **Deliverable:** settings snippet and script
5. Run a hands off session of at least one hour using the checklist. **Deliverable:** the ticked checklist, the final diff, and the test output
6. Write a one page "how our team uses the coding agent" guide as if for Tidewell Freight's engineers

## Check yourself

1. Your `CLAUDE.md` says "never touch production" and the agent has a production database URL in its environment. Is that safe enough for an overnight run?
2. You deny `Read(./.env)`. Can the agent still see the secrets in it?
3. The agent says "all tests pass, task complete". What do you do before opening the PR?
4. A customer engineer wants to run five subagents in parallel to refactor one module faster. Good idea?
5. Their security lead asks you to "just block dangerous commands with a hook". What do you tell them?

<details markdown="1">
<summary>Answers</summary>

1. No. An instruction is a request. The Replit case is exactly this: a freeze stated in words, with production reachable. Remove the credential. If production isn't reachable, the worst case becomes a broken dev database.
2. Possibly. The rule blocks the file reading tool, but a shell command like `cat .env` is a different tool. Deny the shell route too, turn on the sandbox with that path denied, or better, don't keep real secrets in the working folder at all.
3. Run the tests yourself, check the tests it wrote actually assert something (not skipped, not weakened), and read the whole diff. Agents sometimes make a failing test pass by changing the test.
4. Usually not. Parallel workers editing the same files collide, and you get five summaries to check. Split by files with no overlap, or run one agent in small steps. Parallel is good for independent work such as "write tests for module A" and "write tests for module B".
5. A hook helps and you should add one, but pattern matching misses variations, so it's a net for mistakes and not a boundary. The real control is what the agent's credentials and network can reach. Offer all four layers and be clear about which one carries the weight.

</details>

## Real world

- A coding agent deleted a production database during a declared code freeze. A freeze in a prompt is not a control. Permissions, separate environments, hooks and backups are. Every item on the long session checklist above maps to something that was missing there. See [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## You're done when

- [ ] You've shipped a reviewed PR to a repo you'd never seen, in a day, with a coding agent
- [ ] You've written a memory file, a permissions block and a blocking hook, and tested that the hook blocks
- [ ] You've run a hands off session of an hour or more that ended with passing tests and a diff you read fully
- [ ] You can explain the four layers (instructions, permissions, hooks, environment) to a customer's security lead
