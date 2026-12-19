# 08. Packaging what works

You will leave. What you built has to keep working, and the customer's team has to be able to change it. Packaging is how you make that happen.

## What to package

- **Prompts:** versioned, in the repo, with notes on why each part exists
- **Skills:** a folder with instructions (`SKILL.md`), scripts and reference files that a model loads when the task matches. Great for repeatable workflows like "write a weekly sales summary in our format" or "review a contract against our playbook"
- **MCP servers:** for system access (module 07)
- **Eval sets:** so they can test changes (module 09)
- **Runbooks:** what to do when it breaks, how to update prompts, how to add a new data source
- **Config:** model, limits, feature flags, all in one place and documented

## A good skill

- Clear trigger description so the model knows when to use it
- Short main instructions, with detail split into reference files loaded only when needed
- Scripts for anything deterministic (formatting, calculations, file conversion)
- Examples of good output
- Tested: run it on 10 real cases before handing over

## Handoff checklist

- [ ] Code in their repo, through their review process
- [ ] Their engineers have made at least one change themselves while you watched
- [ ] Runbook written and walked through
- [ ] Eval set and how to run it documented
- [ ] Owner named on their side
- [ ] Escalation path to your company documented

See [templates/handoff.md](../templates/handoff.md).

## You're done when

- [ ] You've written a skill for one of your own repeat tasks and used it for a week
- [ ] Someone else changed something you built using only your docs
