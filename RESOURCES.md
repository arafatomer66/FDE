# Resources

Hand picked. Every link was opened and checked on 20 December 2026. Links rot, so if one is dead, search for the title.

## Courses and learning paths

| Resource | Why |
|----------|-----|
| [Anthropic Academy](https://academy.claude.com/) | Free courses from Anthropic, including AI Fluency and AI capabilities and limitations (the topics behind module 03) |
| [AI Fluency: Framework and foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations) | The 4D framework (delegation, description, discernment, diligence) used in module 03 |
| [Anthropic partner training: learning paths](https://anthropic-partners.skilljar.com/page/learning-paths) | Role based paths, including one called Claude Forward Deployed Engineer ("take a customer from a first use case to a working pilot, on site"). It's the partner training site, so check what you can access without a partner login |
| [Claude certifications](https://www.claude.com/blog/four-role-based-claude-certifications) | Anthropic's July 2026 announcement of four role based certifications. It says the exams are for members of the Claude Partner Network, so check who can sit them before you plan around one |
| [anthropics/courses](https://github.com/anthropics/courses) | Hands on notebooks: API fundamentals, prompting, tool use, evals |

Starting from zero? The free beginner resources (CS50, The Odin Project, FastAPI tutorial, SQLBolt and more) are in [PREREQUISITES.md](PREREQUISITES.md), week by week.

## Docs you'll live in

| Resource | Use it for |
|----------|------------|
| [Claude Platform docs](https://platform.claude.com/docs) | API, tool use, structured outputs, prompt caching, batch, citations, pricing |
| [Claude Code docs](https://code.claude.com/docs) | Permission modes, hooks, subagents, settings, MCP, skills |
| [Model Context Protocol](https://modelcontextprotocol.io) | Docs, SDKs, example servers (module 07, labs [06](labs/06_mcp_server.py) and [10](labs/10_remote_mcp_auth.py)) |
| [MCP specification](https://modelcontextprotocol.io/specification/) | The spec itself, including authorization. Read it before you put a remote server in front of a customer |
| [anthropics/skills](https://github.com/anthropics/skills) | Real agent skills to read and copy |
| [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | Recipes: RAG, tool use, evals, sub agents |
| [pgvector](https://github.com/pgvector/pgvector) | Vector search inside Postgres (module 19) |
| [n8n docs](https://docs.n8n.io/) | One of the workflow automation tools from module 20 |
| [OpenTelemetry docs](https://opentelemetry.io/docs/) | The open standard for traces, metrics and logs (module 12) |

## Security, risk and compliance

| Resource | Use it for |
|----------|------------|
| [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) | The standard list of LLM application risks: prompt injection, sensitive information disclosure, excessive agency and the rest. Customer security teams often use it as their checklist (modules 12 and [23](guide/23-security-procurement-legal.md), [lab 09](labs/09_red_team.py)) |
| [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | The US framework many enterprises map their AI governance to (module 16) |

## Essential reading

| Read | Why |
|------|-----|
| [Building effective agents](https://www.anthropic.com/research/building-effective-agents) | When to use workflows vs agents. The best short guide to agent design |
| [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | Managing what goes in the context window |
| [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents) | Tool design, the thing most pilots get wrong |
| [Equipping agents with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills) | Packaging work for reuse (module 08) |
| [Claude Code best practices](https://code.claude.com/docs/en/best-practices) | Running coding agents well in real repos (module 06) |
| [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/) | Practical eval thinking from someone who ships |
| [Eugene Yan: Patterns for building LLM systems](https://eugeneyan.com/writing/llm-patterns/) | Evals, RAG, guardrails, caching, feedback, in one long read |
| [The Pragmatic Engineer: Forward deployed engineers](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers) | How the role works at Palantir, OpenAI and others |
| [Generative AI at Work (NBER)](https://www.nber.org/papers/w31161) | The best public example of measuring an AI rollout ([Real world #3](REAL-WORLD.md#3-a-real-baseline-5000-support-agents)) |
| [The GenAI Divide (MIT NANDA, PDF copy)](https://www.artificialintelligence-news.com/wp-content/uploads/2025/08/ai_report_2025.pdf) | The source of the "5% of pilots" figure. Read the methodology page before you quote it ([Real world #2](REAL-WORLD.md#2-most-ai-pilots-go-nowhere)) |

## Adoption and change

| Resource | Use it for |
|----------|------------|
| [Prosci ADKAR model](https://www.prosci.com/methodology/adkar) | A simple model for individual change: awareness, desire, knowledge, ability, reinforcement. Useful for planning a first wave (module 11) |

## Books

- [*The Mom Test*](https://www.momtestbook.com) by Rob Fitzpatrick: how to ask questions that get honest answers (discovery)
- *Crossing the Chasm* by Geoffrey Moore: early adopters vs everyone else (adoption)
- *The Pyramid Principle* by Barbara Minto: lead with the point (writing for execs)

## Job hunting

| Resource | Use it for |
|----------|------------|
| [Anthropic careers](https://www.anthropic.com/careers/jobs), [OpenAI careers](https://openai.com/careers/search/?q=forward+deployed+engineer), [Palantir careers](https://www.palantir.com/careers/) | Read real FDE postings and map them to your evidence (module 14) |
| [levels.fyi](https://www.levels.fyi/) | Crowd sourced pay data. A rough range, not a promise |

## Tools to be fluent in

- One LLM SDK in Python and TypeScript
- One coding agent
- One vector store and a hybrid search setup
- One eval harness (your own is fine, see lab 05)
- OpenTelemetry plus a dashboard
- Docker, Terraform, one cloud

## Real world cases

See [REAL-WORLD.md](REAL-WORLD.md) for ten sourced stories and what each one teaches.
