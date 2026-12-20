# রিসোর্স

হাতে বাছাই করা। প্রতিটা লিংক 20 ডিসেম্বর 2026 এ খুলে দেখে নেওয়া হয়েছে। লিংক মরে যায়, তাই কোনোটা না খুললে শিরোনাম ধরে সার্চ করো।

## কোর্স আর শেখার পথ

| রিসোর্স | কেন |
|----------|-----|
| [Anthropic Academy](https://academy.claude.com/) | Anthropic এর ফ্রি কোর্স, এর মধ্যে AI Fluency আর AI capabilities and limitations ও আছে (মডিউল 03 এর পেছনের বিষয়গুলো) |
| [AI Fluency: Framework and foundations](https://academy.claude.com/courses/ai-fluency-framework-foundations) | মডিউল 03 এ ব্যবহার করা 4D framework (delegation, description, discernment, diligence) |
| [Anthropic partner training: learning paths](https://anthropic-partners.skilljar.com/page/learning-paths) | Role ধরে সাজানো পথ, এর একটার নাম Claude Forward Deployed Engineer ("take a customer from a first use case to a working pilot, on site")। এটা partner training সাইট, তাই partner login ছাড়া কতটুকু দেখতে পাও সেটা দেখে নিও |
| [Claude certifications](https://www.claude.com/blog/four-role-based-claude-certifications) | Role ধরে চারটা certification নিয়ে Anthropic এর জুলাই 2026 এর ঘোষণা। সেখানে বলা আছে পরীক্ষাগুলো Claude Partner Network এর সদস্যদের জন্য, তাই কোনোটা ঘিরে প্ল্যান করার আগে দেখে নাও কারা পরীক্ষা দিতে পারে |
| [anthropics/courses](https://github.com/anthropics/courses) | হাতে কলমে notebook: API fundamentals, prompting, tool use, eval |

একদম শূন্য থেকে শুরু করছ? নতুনদের ফ্রি রিসোর্সগুলো (CS50, The Odin Project, FastAPI tutorial, SQLBolt আর আরও অনেক কিছু) [PREREQUISITES.md](PREREQUISITES.md) তে সপ্তাহ ধরে ধরে দেওয়া আছে।

## যে docs এ তোমার দিন কাটবে

| রিসোর্স | কী কাজে লাগবে |
|----------|------------|
| [Claude Platform docs](https://platform.claude.com/docs) | API, tool use, structured output, prompt caching, batch, citation, pricing |
| [Claude Code docs](https://code.claude.com/docs) | Permission mode, hook, subagent, settings, MCP, skill |
| [Model Context Protocol](https://modelcontextprotocol.io) | Docs, SDK, উদাহরণ server (মডিউল 07, ল্যাব [06](../labs/06_mcp_server.py) আর [10](../labs/10_remote_mcp_auth.py)) |
| [MCP specification](https://modelcontextprotocol.io/specification/) | খোদ spec টা, authorization সহ। কাস্টমারের সামনে remote server রাখার আগে এটা পড়ে নাও |
| [anthropics/skills](https://github.com/anthropics/skills) | পড়ার আর কপি করার মতো আসল agent skill |
| [anthropics/claude-cookbooks](https://github.com/anthropics/claude-cookbooks) | Recipe: RAG, tool use, eval, sub agent |
| [pgvector](https://github.com/pgvector/pgvector) | Postgres এর ভেতরেই vector search (মডিউল 19) |
| [n8n docs](https://docs.n8n.io/) | মডিউল 20 এর workflow automation tool গুলোর একটা |
| [OpenTelemetry docs](https://opentelemetry.io/docs/) | Trace, metric আর log এর open standard (মডিউল 12) |

## Security, রিস্ক আর compliance

| রিসোর্স | কী কাজে লাগবে |
|----------|------------|
| [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) | LLM application এর রিস্কের standard তালিকা: prompt injection, sensitive information disclosure, excessive agency আর বাকিগুলো। কাস্টমারের security টিম প্রায়ই এটাকেই নিজেদের checklist হিসেবে ব্যবহার করে (মডিউল 12 আর [23](guide/23-security-procurement-legal.md), [ল্যাব 09](../labs/09_red_team.py)) |
| [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) | যুক্তরাষ্ট্রের framework, অনেক enterprise নিজেদের AI governance এর সাথেই মিলিয়ে সাজায় (মডিউল 16) |

## না পড়লেই নয়

| কী পড়বে | কেন |
|------|-----|
| [Building effective agents](https://www.anthropic.com/research/building-effective-agents) | কখন workflow আর কখন agent। Agent ডিজাইন নিয়ে সেরা ছোট গাইড |
| [Effective context engineering for AI agents](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents) | Context window তে কী যাবে তা সামলানো |
| [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents) | Tool ডিজাইন, যে জায়গায় বেশিরভাগ pilot ভুল করে |
| [Equipping agents with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills) | আবার ব্যবহারের জন্য কাজ প্যাকেজ করা (মডিউল 08) |
| [Claude Code best practices](https://code.claude.com/docs/en/best-practices) | আসল repo তে coding agent ভালোভাবে চালানো (মডিউল 06) |
| [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/) | যিনি নিজে ship করেন, তাঁর কাছ থেকে eval নিয়ে কাজের ভাবনা |
| [Eugene Yan: Patterns for building LLM systems](https://eugeneyan.com/writing/llm-patterns/) | Eval, RAG, guardrail, caching, feedback, সব এক লম্বা লেখায় |
| [The Pragmatic Engineer: Forward deployed ইঞ্জিনিয়ার](https://newsletter.pragmaticengineer.com/p/forward-deployed-engineers) | Palantir, OpenAI আর অন্যদের কাছে এই রোল কীভাবে চলে |
| [Generative AI at Work (NBER)](https://www.nber.org/papers/w31161) | AI rollout মাপার সবচেয়ে ভালো প্রকাশ্য উদাহরণ ([সত্যি ঘটনা #3](REAL-WORLD.md#3-a-real-baseline-5000-support-agents)) |
| [The GenAI Divide (MIT NANDA, PDF copy)](https://www.artificialintelligence-news.com/wp-content/uploads/2025/08/ai_report_2025.pdf) | "5% of pilots" সংখ্যাটার উৎস। উদ্ধৃত করার আগে methodology র পাতাটা পড়ে নিও ([সত্যি ঘটনা #2](REAL-WORLD.md#2-most-ai-pilots-go-nowhere)) |

## Adoption আর change

| রিসোর্স | কী কাজে লাগবে |
|----------|------------|
| [Prosci ADKAR model](https://www.prosci.com/methodology/adkar) | একজন মানুষের বদলের সহজ একটা model: awareness, desire, knowledge, ability, reinforcement। First wave প্ল্যান করতে কাজে লাগে (মডিউল 11) |

## বই

- [*The Mom Test*](https://www.momtestbook.com), Rob Fitzpatrick: এমন প্রশ্ন কীভাবে করবে যাতে সৎ উত্তর আসে (discovery)
- *Crossing the Chasm*, Geoffrey Moore: early adopter বনাম বাকি সবাই (adoption)
- *The Pyramid Principle*, Barbara Minto: আসল কথাটা আগে বলো (exec দের জন্য লেখা)

## চাকরি খোঁজা

| রিসোর্স | কী কাজে লাগবে |
|----------|------------|
| [Anthropic careers](https://www.anthropic.com/careers/jobs), [OpenAI careers](https://openai.com/careers/search/?q=forward+deployed+engineer), [Palantir careers](https://www.palantir.com/careers/) | আসল FDE posting পড়ো আর নিজের প্রমাণের সাথে মিলিয়ে দেখো (মডিউল 14) |
| [levels.fyi](https://www.levels.fyi/) | অনেক মানুষের দেওয়া বেতনের ডেটা। মোটামুটি একটা range, কোনো প্রতিশ্রুতি না |

## যে tool গুলোতে হাত পাকা থাকা চাই

- Python আর TypeScript এ একটা LLM SDK
- একটা coding agent
- একটা vector store আর একটা hybrid search setup
- একটা eval harness (নিজের বানানো হলেও চলবে, ল্যাব 05 দেখো)
- OpenTelemetry আর সাথে একটা dashboard
- Docker, Terraform, একটা cloud

## সত্যি ঘটনা

উৎসসহ দশটা গল্প আর প্রতিটা থেকে কী শেখা যায়, তার জন্য [REAL-WORLD.md](REAL-WORLD.md) দেখো।
