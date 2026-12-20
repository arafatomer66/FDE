# 08. Packaging what works

> **Time:** about 5 hours · **Before this:** modules 04, 06, 07 · **You'll be able to:** package prompts, skills, tools and runbooks so the customer's team can run and change them without you

You will leave. What you built has to keep working, and the customer's team has to be able to change it. Packaging is how you make that happen. The test is simple: could their engineer fix a bad reply on a Tuesday when you're unreachable?

## What to package

- **Prompts:** versioned, in the repo, with notes on why each part exists
- **Skills:** a folder with instructions (`SKILL.md`), scripts and reference files that a model loads when the task matches. Great for repeatable workflows like "write a weekly sales summary in our format" or "review a contract against our playbook"
- **MCP servers:** for system access (module 07)
- **Eval sets:** so they can test changes (module 09)
- **Runbooks:** what to do when it breaks, how to update prompts, how to add a new data source
- **Config:** model, limits, feature flags, all in one place and documented

## Skills

A skill is a folder. The only required file is `SKILL.md`: a short block of YAML frontmatter, then instructions in markdown. The model sees just the name and description of every installed skill up front, and loads the full instructions only when a task matches. That's why the description matters so much, and why detail belongs in separate files that load on demand.

The format is an open one ([Agent Skills specification](https://agentskills.io/specification)), and Anthropic publishes examples at [github.com/anthropics/skills](https://github.com/anthropics/skills). In Claude Code a project skill lives at `.claude/skills/<skill-name>/SKILL.md` and can also be run by hand as `/skill-name` ([docs](https://code.claude.com/docs/en/skills)).

### Skeleton

```markdown
---
name: skill-name
description: What it does and when to use it. Write the words a user would actually say.
---

# Title

## When to use
One or two lines. Also say when NOT to use it.

## Steps
1. ...
2. ...

## Rules
- Hard limits the output must respect

## Output format
Exactly what to produce.

## Reference files
- [policy-summary.md](references/policy-summary.md): read this when ...
- `scripts/check.py`: run this to ...
```

Rules from the spec that trip people up:

- `name` is lowercase letters, numbers and hyphens, at most 64 characters, and must match the folder name
- `description` is required, at most 1,024 characters. Say what it does and when to use it
- Keep `SKILL.md` under about 500 lines. Move detail into `references/`, deterministic work into `scripts/`, templates into `assets/`
- Link reference files with relative paths, one level deep

### Worked example: draft a damaged item reply

For Tidewell Freight (our fictional customer), agents on Team B answer damaged item tickets all day. The folder:

```
.claude/skills/damaged-item-reply/
├── SKILL.md
├── references/
│   ├── damage-policy.md        (summary of the current policy, with the Confluence page ID and date)
│   └── tone-examples.md        (five real replies the support lead marked as good)
└── scripts/
    └── claim_window.py         (given delivery date and today, returns "inside" or "outside" the claim window)
```

And `SKILL.md`:

```markdown
---
name: damaged-item-reply
description: Drafts a reply to a customer whose parcel arrived damaged, following Tidewell Freight's damage policy. Use when a support ticket reports a damaged, broken, crushed or wet item and the agent asks for a draft reply.
---

# Damaged item reply

## When to use
A ticket where the customer says the item or parcel arrived damaged.
Not for lost parcels or late deliveries (those are WISMO tickets).

## Steps
1. Get the order with the `get_order` tool. If there's no order number in the ticket, draft a reply that asks for it and stop
2. Run `scripts/claim_window.py <delivery_date>` to check the claim window. Never work out dates yourself
3. Read [damage-policy.md](references/damage-policy.md) and pick the outcome that applies
4. Draft the reply using the format below. Match the tone in [tone-examples.md](references/tone-examples.md)

## Rules
- Never promise a refund or a replacement. Say what the policy allows and that the claim will be reviewed
- Never state an amount of money
- If the claim is outside the window, say so plainly and kindly, and offer the escalation route from the policy
- If photos are needed and none are attached, ask for them
- If anything is unclear, add a line at the top starting "AGENT NOTE:" so the human knows what to check

## Output format
- Greeting with the customer's first name
- One sentence of apology that mentions the actual item
- What happens next, in at most three short sentences
- What we need from them, if anything
- Sign off with the agent's name placeholder: {agent_name}
- Below the draft, a line "Policy used: <section title>"
```

What makes this a good skill:

- **Clear trigger.** The description uses the words in real tickets (damaged, broken, crushed, wet)
- **Short main file.** The policy and the examples are in reference files, loaded only when needed
- **A script for the deterministic part.** Date maths is done by code, not by the model
- **Rules in the skill match rules in code.** "Never promise a refund" is also enforced by the tools: there is no refund tool (module 07)
- **An honest escape hatch.** The AGENT NOTE line tells the human where the model wasn't sure
- **Tested.** Run it on 10 real past tickets with the support lead before handing over. Those 10 become eval cases

## Prompt versioning

A prompt is code. It lives in the repo, changes through review, and every output records which version made it.

```
prompts/
├── damaged_item_reply/
│   ├── v3.md            (current)
│   ├── v2.md
│   └── CHANGELOG.md
└── wismo_reply/
    └── v5.md
```

A changelog that's useful six months later (example):

```markdown
## v3
- Added: "never state an amount of money". Reason: two drafts in the week 3 review quoted a refund amount
- Changed: apology must mention the item. Reason: support lead feedback, replies felt generic
- Evals: 150 cases, pass rate 91% (v2: 86%). No case that passed in v2 fails in v3

## v2
- Added the claim window rule
```

Three habits:

1. **One change, one eval run.** Record the score next to the change. If you can't say what a line is for, you can't safely remove it later
2. **Log the version with every output.** `prompt_version: damaged_item_reply/v3` and the model ID go in the same log row as the draft. When someone reports a bad reply you can tell which prompt wrote it
3. **Roll out like code.** New version to a few agents behind a flag, watch, then everyone. Rollback is changing one config value

## Runbooks

A runbook is for someone stressed, at a bad time, who didn't build the thing. Short, numbered, copy and paste. One entry (example):

```markdown
## Agents report drafts citing an old policy

**Likely cause:** the policy page changed in Confluence and the index wasn't refreshed.

1. Check the index date: `make index-status`. Compare with the page's "last updated" in Confluence
2. If the index is older, refresh it: `make index-refresh` (takes a few minutes)
3. Draft a reply for test ticket T-DAMAGED-01 in staging and check the cited section
4. Run the retrieval evals: `make evals SET=retrieval`. Must pass before you close this
5. If drafts are still wrong, turn drafting off: set `DRAFTS_ENABLED=false` in the config and tell the support lead
6. Add the bad case to `evals/cases/` so it's caught next time

**Escalate to:** the technical owner named in the handoff doc. Then vendor support.
```

Write one entry per failure you actually saw during the pilot, plus the standard ones: errors spike, slow responses, quality drop, cost spike, a source system changed. The [handoff template](../templates/handoff.md) has the table.

## What a good handover package looks like

Everything in their repo, nothing only on your laptop:

```
support-drafting/
├── README.md              what it does, what it doesn't, how to run it locally
├── CLAUDE.md              project memory for coding agents (module 06)
├── docs/
│   ├── spec.md            the solution spec, kept current (module 18)
│   ├── architecture.md    one diagram, one data flow table
│   ├── decision-log.md    what was decided, when, why
│   ├── runbook.md
│   └── handoff.md         owners, support model, sign off
├── prompts/               versioned, with changelogs
├── .claude/skills/        packaged workflows
├── mcp/                   the orders server, pinned dependencies
├── evals/
│   ├── cases/             real cases with expected results
│   └── README.md          how to run, what the release bar is
├── config/                model, limits, feature flags, per environment
└── tests/
```

Then prove it works without you. In the last two weeks their engineer makes a real change alone: edits a prompt, runs the evals, opens the PR, deploys, and rolls it back once for practice. You watch and say nothing. Whatever they had to ask you goes into the docs.

## Handoff checklist

- [ ] Code in their repo, through their review process
- [ ] Their engineers have made at least one change themselves while you watched
- [ ] Runbook written and walked through, kill switch tested
- [ ] Eval set and how to run it documented, with the release bar
- [ ] Owner named on their side, and a backup
- [ ] Escalation path to your company documented
- [ ] Your own access removed or reduced on an agreed date

See [templates/handoff.md](../templates/handoff.md).

## Practice

1. Write a skill for one of your own repeat tasks (a weekly status note, a PR description in your team's format). Use the skeleton. **Deliverable:** the skill folder, used for real for a week
2. Build the `damaged-item-reply` skill above with a real `claim_window.py` and three made up policy outcomes. Write 10 sample damaged item tickets yourself (some outside the claim window, some with no order number) and run it on them. **Deliverable:** the 10 drafts with your pass or fail mark and the reason for each fail
3. Take a prompt from an earlier lab, make one change, and write the changelog entry with before and after eval scores from [lab 05](../labs/05_eval_harness.py). **Deliverable:** `v2.md` and `CHANGELOG.md`
4. Write three runbook entries for a project of yours in the format above. Hand them to someone who didn't build it and watch them follow one. **Deliverable:** the entries plus what they got stuck on
5. Fill in the [handoff template](../templates/handoff.md) for the same project

## Check yourself

1. Your skill works when you type its name, but the model never picks it up on its own. Where do you look first?
2. Your `SKILL.md` has grown to 900 lines because the whole damage policy is pasted in. What's the problem and the fix?
3. A customer engineer wants to "tidy up" the prompt by deleting a line nobody remembers the reason for. What should already exist so this is safe?
4. Handover is Friday. The owner has read all the docs but hasn't changed anything themselves. Are you ready?
5. The skill says "never promise a refund". Is that enough to stop refunds being promised?

<details markdown="1">
<summary>Answers</summary>

1. The description. It's the only thing the model sees before deciding to load the skill. Rewrite it with what the skill does, when to use it, and the words users really say.
2. Every use pays for all 900 lines of context, and the important rules get buried. Keep steps and rules in `SKILL.md`, move the policy to a reference file the skill reads when needed, and put anything deterministic in a script.
3. A changelog saying why the line was added, and an eval set that includes the case it fixed. Then they delete it, run the evals, and know in minutes whether it mattered.
4. No. Reading is not doing. Have them make one real change alone before Friday, even a small one, and move the date if they can't. The gaps you find are the handover.
5. No. It lowers the odds. The control is that no tool can issue a refund, eligibility is computed in code, and a human sends the reply. Instructions shape behaviour and code limits it.

</details>

## Real world

- Morgan Stanley's rollout leaned on an eval framework that experts kept using as the system changed. An eval set the customer can run themselves is the most valuable thing in your handover package. See [Real world #4](../REAL-WORLD.md#4-morgan-stanley-builds-evals-before-shipping)
- MIT NANDA found most pilots stall before they become part of how the business works. A pilot that only its builder can change is one of those. See [Real world #2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)

## You're done when

- [ ] You've written a skill for one of your own repeat tasks and used it for a week
- [ ] You've versioned a prompt with a changelog that records the eval score for each change
- [ ] Someone else followed your runbook entry without asking you anything
- [ ] Someone else changed something you built using only your docs
