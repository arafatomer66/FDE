# 14. Getting the job

## Who hires FDEs

- AI labs (Anthropic, OpenAI, and others) for enterprise deployments
- AI application startups selling to enterprises (agents for support, legal, finance, coding)
- Data and analytics platforms (Palantir started it, plus others)
- Consulting and partner firms building on AI platforms (partner programs often have their own certifications and tiers)
- Big companies building internal "AI enablement" teams. The title might be AI engineer, solutions architect, or applied AI engineer, but the work is the same

## What they screen for

1. Can you code, fast, in unfamiliar places?
2. Do you understand LLMs deeply enough to build real systems and explain limits?
3. Can you talk to customers and figure out the real problem?
4. Have you owned outcomes, not just tasks?

## Portfolio

Your portfolio should prove all four. Build the projects in [projects/README.md](../projects/README.md). For each one, the README should have:

- The problem and who it's for
- A short demo video or GIF
- Architecture diagram
- Eval results with numbers
- Cost per task
- What you'd do next

One project with a real user and real numbers beats five toy demos.

## Your story

Rewrite your CV and LinkedIn around outcomes:

- "Built X that cut Y from A to B for Z users"
- Any customer facing work: demos, onboarding, support escalations, talking to users
- Any time you scoped something from a vague ask

## Interview loop (typical)

Full question bank with answer outlines: [INTERVIEW.md](../INTERVIEW.md). Rate yourself first with the [skills matrix](../SKILLS-MATRIX.md).


| Round | What it tests | How to prep |
|-------|---------------|-------------|
| Coding | Practical coding, often in a realistic setting (debug, build an API, data wrangling) | Practise building small apps end to end, not just algorithm puzzles |
| LLM system design | Design an agent / RAG system for a business problem | Use modules 04, 05, 07, 09, 12. Always cover evals, cost, security, failure modes |
| Customer case / role play | Discovery, scoping, handling a tough customer | Use module 10 and 13, practise out loud |
| Take home or live build | Build a small LLM app in a few hours | Have a starter template ready; ship evals with it |
| Behavioural | Ownership, ambiguity, conflict, failure | Prepare 6 stories with numbers |

### Stories to prepare

1. A time you turned a vague request into a scoped deliverable
2. A time you delivered under a hard deadline
3. A time you said no to a stakeholder
4. A time something you built failed, and what you did
5. A time you learned a new system or stack fast
6. A time you got people to adopt something

## Certifications

Not required, but they help, especially with partners. Examples:

- Vendor developer certifications (for example the Claude Certified Developer track, Foundations and Professional)
- Cloud certs (AWS, GCP or Azure associate level)
- Vendor learning paths built for this role (Anthropic's Forward Deployed Engineer path on its academy covers capabilities, platform, Claude Code, MCP, skills, delivery methodology and enterprise adoption)

Do the cert after you've built things, not instead.

## You're done when

- [ ] Portfolio has at least three projects with evals and numbers
- [ ] Six stories written and practised out loud
- [ ] You've done at least two mock LLM system design interviews
