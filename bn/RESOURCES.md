# Resources

বেছে বেছে নেওয়া। এটা লেখার সময় প্রতিটা link যাচাই করা হয়েছে।

## Course আর learning path

| Resource | কেন |
|----------|-----|
| [Anthropic Academy](https://anthropic.skilljar.com) | Free course। Forward Deployed Engineer path এ (প্রায় 9.5 ঘণ্টা) আছে AI capabilities আর limits, AI fluency, platform foundations, Claude Platform 101, Claude Code, MCP, agent skills, delivery methodology আর enterprise adoption। সাথে আছে Building with the Claude API, যার Bedrock আর Vertex AI version ও আছে |
| [Anthropic Learn](https://www.anthropic.com/learn) | Course, guide আর certification এ ঢোকার দরজা (Claude Certified Developer, Architect) |
| [AI Fluency framework](https://www.anthropic.com/ai-fluency) | 4D framework (delegation, description, discernment, diligence), যেটা module 03 এ ব্যবহার হয়েছে |
| [anthropics/courses](https://github.com/anthropics/courses) | হাতে কলমে করার notebook: API fundamentals, prompting, tool use, evals |

## যে docs এ আপনার দিন কাটবে

| Resource | কী কাজে লাগবে |
|----------|------------|
| [Claude Platform docs](https://platform.claude.com/docs) | API, tool use, structured outputs, prompt caching, batch, citations, pricing |
| [Claude Code docs](https://code.claude.com/docs) | Permission mode, hook, subagent, settings, MCP, skill |
| [Model Context Protocol](https://modelcontextprotocol.io) | Spec, SDK, example server |
| [anthropics/skills](https://github.com/anthropics/skills) | পড়ার আর copy করার মতো আসল agent skill |
| [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | Recipe: RAG, tool use, evals, sub agents |

## অবশ্যই পড়ার মতো

| পড়ুন | কেন |
|------|-----|
| [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | কখন workflow আর কখন agent ব্যবহার করবেন। Agent design নিয়ে সেরা ছোট guide |
| [Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | Context window তে কী ঢুকবে তা সামলানো |
| [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) | Tool design, যেটা বেশিরভাগ pilot এ ভুল হয় |
| [Equipping agents with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills) | আবার ব্যবহারের জন্য কাজকে package করা (module 08) |
| [Claude Code best practices](https://www.anthropic.com/engineering/claude-code-best-practices) | আসল repo তে coding agent ভালোভাবে চালানো (module 06) |
| [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/) | Eval নিয়ে কাজের চিন্তা, এমন একজনের কাছ থেকে যিনি নিজে ship করেন |
| [Eugene Yan: Patterns for building LLM systems](https://eugeneyan.com/writing/llm-patterns/) | Evals, RAG, guardrails, caching, feedback, সব এক লম্বা লেখায় |
| [The Pragmatic Engineer: Forward deployed engineers](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers) | Palantir, OpenAI আর অন্যদের কাছে role টা কীভাবে কাজ করে |
| [Generative AI at Work (NBER)](https://www.nber.org/papers/w31161) | একটা AI rollout মাপার সেরা public উদাহরণ |

## বই

- [*The Mom Test*](https://www.momtestbook.com), লেখক Rob Fitzpatrick: কীভাবে এমন প্রশ্ন করবেন যাতে সৎ উত্তর পাওয়া যায় (discovery)
- *Crossing the Chasm*, লেখক Geoffrey Moore: early adopter বনাম বাকি সবাই (adoption)
- *The Pyramid Principle*, লেখক Barbara Minto: আসল কথাটা আগে বলুন (exec দের জন্য লেখা)

## যে tool গুলোতে সাবলীল হতে হবে

- Python আর TypeScript এ একটা LLM SDK
- একটা coding agent
- একটা vector store আর একটা hybrid search setup
- একটা eval harness (নিজের বানানো হলেও চলবে, lab 05 দেখুন)
- OpenTelemetry আর সাথে একটা dashboard
- Docker, Terraform, একটা cloud

## বাস্তব দুনিয়া থেকে

Source সহ দশটা গল্প আর প্রতিটা থেকে কী শেখার আছে, তা দেখুন [REAL-WORLD.md](REAL-WORLD.md) এ।
