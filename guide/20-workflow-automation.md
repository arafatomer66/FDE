# 20. Workflow automation

A lot of customer value doesn't need a custom app. It needs "when X happens, do Y, ask a human about Z". Workflow automation tools and simple agent pipelines deliver that fast, and the customer's ops team can often maintain them without engineers.

## Workflows vs agents

| | Workflow | Agent |
|--|----------|-------|
| Path | Fixed steps you define | Model decides the steps |
| Predictable | Very | Less |
| Good for | Known processes: intake, routing, enrichment, notifications, approvals | Open ended tasks: research, investigation, messy multi step problems |
| Cost / latency | Low | Higher |
| Start with | **Usually this** | When a workflow can't express it |

Anthropic's guide [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) makes the same point: start with the simplest pattern that works.

### Workflow patterns with an LLM inside

- **Prompt chaining:** step 1 extracts, step 2 checks, step 3 drafts
- **Routing:** classify the input, send it down the right path (lab 02 is a router)
- **Parallelisation:** run several checks at once, combine results
- **Orchestrator and workers:** one call plans, others do the pieces
- **Evaluator and optimiser:** one call drafts, another grades, loop until it passes

## Tools you'll meet

| Tool | What it is | When it fits |
|------|------------|--------------|
| **n8n** | Open source workflow automation, can be self hosted | Customer wants it in their own infrastructure, technical ops team |
| **Zapier / Make** | Hosted no code automation | Fast, simple SaaS to SaaS flows |
| **Power Automate** | Microsoft's automation | Customer lives in Microsoft 365 |
| **Cloud workflow services** (Step Functions, Logic Apps, Workflows) | Code adjacent orchestration | Engineering owned, needs reliability and audit |
| **Plain code + a queue** | Your own small service | Logic is complex, needs tests and versioning |

Every major automation tool now has LLM steps and many can call MCP servers or HTTP APIs, so the model can sit inside the flow.

## How to build one properly

1. **Map the current process** with the people who do it. Every step, every system, every decision
2. **Mark each step:** keep manual / automate with rules / automate with an LLM / needs human approval
3. **Rules in rules, judgment in the model.** If a step is "if amount > 500 then escalate", that's a rule, not a prompt
4. **Human approval steps** for anything irreversible or customer facing at first
5. **Error branches** on every external call: retry, then alert a human
6. **Log every run** with inputs, outputs and decisions
7. **Test with real past cases** before switching it on
8. **Hand it to an owner** who can open and change the flow

## Example: inbound lead triage

```
New form submission
   → enrich company data (API)
   → LLM: classify fit (ICP / not), extract need, draft first reply   [structured output]
   → rule: if fit = high and size > 200 → assign to senior rep, else → nurture list
   → human: rep reviews draft in CRM, edits, sends
   → log run + outcome; weekly: compare LLM fit score vs deals won
```

Same pattern works for support intake, invoice processing, HR requests, vendor onboarding.

## When to move from a workflow tool to code

- The flow has more than ~20 steps or lots of branching
- You need proper tests, code review and versioning
- Volume or latency outgrows the tool
- Security or audit needs something the tool can't provide

## Real world

- Klarna's support numbers show what automation can do at volume, and its 2025 rebalancing shows why you keep a human path. See [Real world #5](../REAL-WORLD.md#5-klarna-big-numbers-then-a-rethink)
- MIT NANDA found the biggest ROI in back office automation, not the flashy front office projects most budgets go to. See [#2](../REAL-WORLD.md#2-most-ai-pilots-go-nowhere)

## You're done when

- [ ] You've built one workflow with an LLM step, a rule step, a human approval and an error branch, in n8n or similar
- [ ] You can explain to a customer when to use a workflow vs an agent vs custom code
