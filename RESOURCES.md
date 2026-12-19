# Resources

Hand picked. Every link was checked when this was written.

## Courses and learning paths

| Resource | Why |
|----------|-----|
| [Anthropic Academy](https://anthropic.skilljar.com) | Free courses. The Forward Deployed Engineer path (about 9.5 hours) covers AI capabilities and limits, AI fluency, platform foundations, Claude Platform 101, Claude Code, MCP, agent skills, delivery methodology and enterprise adoption. Also Building with the Claude API, with Bedrock and Vertex AI versions |
| [Anthropic Learn](https://www.anthropic.com/learn) | Entry point to courses, guides and certifications (Claude Certified Developer, Architect) |
| [AI Fluency framework](https://www.anthropic.com/ai-fluency) | The 4D framework (delegation, description, discernment, diligence) used in module 03 |
| [anthropics/courses](https://github.com/anthropics/courses) | Hands on notebooks: API fundamentals, prompting, tool use, evals |

## Docs you'll live in

| Resource | Use it for |
|----------|------------|
| [Claude Platform docs](https://platform.claude.com/docs) | API, tool use, structured outputs, prompt caching, batch, citations, pricing |
| [Claude Code docs](https://code.claude.com/docs) | Permission modes, hooks, subagents, settings, MCP, skills |
| [Model Context Protocol](https://modelcontextprotocol.io) | Spec, SDKs, example servers |
| [anthropics/skills](https://github.com/anthropics/skills) | Real agent skills to read and copy |
| [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | Recipes: RAG, tool use, evals, sub agents |

## Essential reading

| Read | Why |
|------|-----|
| [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | When to use workflows vs agents. The best short guide to agent design |
| [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Managing what goes in the context window |
| [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) | Tool design, the thing most pilots get wrong |
| [Equipping agents with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) | Packaging work for reuse (module 08) |
| [Claude Code best practices](https://www.anthropic.com/engineering/claude-code-best-practices) | Running coding agents well in real repos (module 06) |
| [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/) | Practical eval thinking from someone who ships |
| [Eugene Yan: Patterns for building LLM systems](https://eugeneyan.com/writing/llm-patterns/) | Evals, RAG, guardrails, caching, feedback, in one long read |
| [The Pragmatic Engineer: Forward deployed engineers](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers) | How the role works at Palantir, OpenAI and others |
| [Generative AI at Work (NBER)](https://www.nber.org/papers/w31161) | The best public example of measuring an AI rollout |

## Books

- [*The Mom Test*](https://www.momtestbook.com) by Rob Fitzpatrick: how to ask questions that get honest answers (discovery)
- *Crossing the Chasm* by Geoffrey Moore: early adopters vs everyone else (adoption)
- *The Pyramid Principle* by Barbara Minto: lead with the point (writing for execs)

## Tools to be fluent in

- One LLM SDK in Python and TypeScript
- One coding agent
- One vector store and a hybrid search setup
- One eval harness (your own is fine, see lab 05)
- OpenTelemetry plus a dashboard
- Docker, Terraform, one cloud

## Real world cases

See [REAL-WORLD.md](REAL-WORLD.md) for ten sourced stories and what each one teaches.
