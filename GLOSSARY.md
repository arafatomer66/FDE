# Glossary

Plain definitions for the terms used across the guide. Where a term has a home module, it's in brackets.

## AI and API terms

- **Adaptive thinking:** how current Claude models reason before answering. The model decides when and how much to think. You steer the depth with effort, not with an on/off switch (04)
- **Agent:** a model running in a loop, calling tools until a task is done (04)
- **Batch API:** sending many requests to be processed asynchronously at a lower price, with results matched back by your own ID. For work nobody is waiting on (04)
- **Chunking:** splitting documents into pieces small enough to retrieve and paste into a prompt. Split by section or heading, and keep the title with each piece (04, 19)
- **Compaction:** replacing the older part of a long conversation with a summary so it fits in the context window. Lossy, so important state should also live outside the model (04)
- **Computer use:** the model operating a screen with mouse and keyboard through screenshots. For systems with no API (04)
- **Context engineering:** deciding what goes into the model's context for each step, in what order, and what stays out (04)
- **Context window:** how much text the model can consider at once
- **Effort:** the setting that controls how much reasoning and how many tokens a model spends on a request (`low` to `max` on Claude). Higher means more thorough, slower and more expensive. Defaults differ by model, so set it explicitly (04, 05)
- **Embedding:** a list of numbers that an embedding model produces for a piece of text, so that texts with similar meaning sit close together. It's what vector search compares. The embedding model is a separate choice from the chat model (19)
- **Extended thinking:** the older name for letting a model reason before it answers, with a fixed token budget you turned on or off. On current Claude models this is replaced by adaptive thinking plus effort. On Claude Opus 5.5 thinking can't be turned off and a fixed budget is rejected
- **Grounding:** making the model answer from provided sources
- **Hallucination:** confident output that isn't true or supported
- **Hook:** a script that runs before or after an agent's tool call to check or block it (06)
- **Hybrid search:** combining keyword search with embedding (vector) search, then merging the results. Usually better than either alone (04)
- **Managed agent / hosted agent:** an agent whose loop and sandbox are run by the provider, not by your code (04)
- **MCP:** Model Context Protocol, an open standard for connecting models to tools and data (07)
- **Memory (agent):** notes an agent writes to storage outside the context window and reads back later, so facts survive across sessions and summaries (04)
- **Permission mode:** a coding agent setting for what it may do without asking (06)
- **pgvector:** a Postgres extension that stores embeddings and does vector search, so you can add retrieval without a separate vector database
- **Prompt caching:** reusing a processed prompt prefix to save cost and latency. Works only while the prefix stays byte for byte identical (04)
- **Prompt injection:** instructions hidden in data that try to steer the model. Defended with architecture (limited tools, no way to send data out), not with prompt wording alone (12)
- **RAG:** retrieval augmented generation, fetching relevant docs and putting them in context (04)
- **Reciprocal rank fusion (RRF):** a way to merge two ranked result lists, such as keyword and vector search, using positions only. Each list gives a result 1 divided by (60 plus its rank), and the sums decide the final order (19)
- **Reranking:** a second, slower pass over the top results of a search, where a model scores each one against the query and you keep the best few. Use it when the right chunk is found but ranked too low (19)
- **Server sent events (SSE):** a simple way to stream over plain HTTP. The response stays open and the server writes small `event:` and `data:` lines as text arrives. The browser's built in `EventSource` only does GET, so a POST is read with `fetch` (19)
- **Skill:** a packaged folder of instructions, scripts and resources a model loads when relevant (08)
- **Streaming:** receiving the model's output piece by piece as it's generated, instead of waiting for the whole response (04)
- **Structured output:** model output in a fixed schema (usually JSON)
- **Subagent:** a separate model run with its own context window that a lead agent hands a task to and gets a short result back from (04)
- **Token:** the unit a model reads and writes, a word or a piece of a word. Prices, context windows, output limits and rate limits are all counted in tokens (04)
- **Tool runner:** an SDK helper that runs the agent loop for you: it calls the model, runs the tools the model asks for and sends the results back until the model stops. You still check the stop reason, cap the spend and keep approval steps in your own loop (04)
- **Tool use:** the model requesting your code run a defined function

## Evaluation terms

- **Cohen's kappa:** a measure of agreement between two graders (for example a model judge and a human) that corrects for the agreement you'd get by chance. 0 is chance level, 1 is perfect (09)
- **Confidence interval:** the range a measured score could plausibly fall in given the sample size. 18 of 20 correct is "somewhere between about 70% and 97%" (09)
- **Confusion matrix:** a table of what the grader or classifier said against what was true, so you can see which kind of mistake it makes (09)
- **Eval / eval set:** a set of real examples with expected outcomes used to measure quality (09)
- **Groundedness:** whether every claim in an answer is supported by the sources the model was given. Different from correctness: an answer can be grounded in the wrong or an out of date source, and an answer can be correct but not grounded (right from memory, with nothing it was given to back it). So the judge sees only what the model was given (09)
- **Held out set:** eval cases you never tune on, kept to check that improvements are real. In the labs the retrieval question sets have a `split` field: `dev` to tune on, `test` held out (09)
- **Model as judge:** using a model to grade another model's output. Needs calibrating against human labels before you trust it (09)
- **MRR (mean reciprocal rank):** a retrieval metric. For each question take 1 divided by the position of the first correct result, then average. Shows how high the right result lands (09)
- **Recall@k:** a retrieval metric. Of the results that should have been found, the share that appear in the top k (09)
- **McNemar's test:** a test for comparing two versions on the same cases. It looks only at the cases where they disagree and asks whether the split could be luck (09)
- **Release gate:** thresholds on the eval, agreed in advance, that a change must clear before it ships. The labs check the low end of the 95% interval against the bar, not the score itself (09)
- **Task success rate:** for an agent, the share of test tasks where the tool calls and the end state were all as expected, checked by code (09)
- **Wilson interval:** the confidence interval the labs use for a pass rate. It behaves well near 0% and 100% and on small sets. 96 of 100 has a low end just over 90%, 95 of 100 just under (09)

## Production and security terms

- **CSRF (cross site request forgery):** another site making a signed in user's browser send a request to yours, cookie and all. Stopped by SameSite cookies and origin checks (26)
- **Egress control:** limiting where a system can send data (which hosts, which channels), enforced at the network or in code (12)
- **Feature flag:** a runtime switch that decides which version of something (a prompt, a model) each user gets, so you can roll out gradually and roll back without a deploy (12)
- **Guardrail:** a check around the model (on input, tools, output or by a human) that keeps behaviour safe and on policy (12)
- **httpOnly cookie:** a cookie the page's JavaScript can't read, so an injected script can't steal the session in it. Where a token belongs in the browser, never localStorage (26)
- **Idempotency:** the property that running the same operation twice has the same effect as running it once. Needed for anything that can be retried (02, 12)
- **JWT (JSON web token):** a signed token in three parts, header, payload and signature. The payload is readable by anyone who holds it, and a JWT can't be revoked unless the server also checks something, like a session id (26)
- **Object level authorisation:** checking that this user may touch this particular record, not just that they're signed in. Missing it (also called IDOR or BOLA) is the most common API breach (26)
- **OIDC (OpenID Connect):** the sign in layer on top of OAuth 2 that lets users sign in with an account they already have, like Entra ID, Okta or Google Workspace (26)
- **OpenTelemetry:** an open standard for traces, metrics and logs. A trace is one task's journey, a span is one step in it, such as a model call or a tool call (12)
- **OWASP Top 10 for LLM Applications:** a published list of the main security risks for LLM systems, useful as a shared checklist with security teams (12)
- **PKCE:** a one time secret and its hash used in the OAuth code flow, so a stolen code is useless without the secret, which never leaves your server (26)
- **Rate limit:** a cap on how much you can call an API in a period, usually counted in requests and in input and output tokens per minute (12)
- **Rollback:** returning to the previous known good version of a prompt, model or release (12)
- **SCIM:** a standard that lets a customer's IT add and remove users in your app from their side, so leavers lose access the same day (26)
- **Semantic conventions:** OpenTelemetry's agreed attribute names, so any backend can read your spans. The generative AI ones start with `gen_ai.`, for example `gen_ai.request.model` and `gen_ai.usage.input_tokens` (12)
- **Span:** one timed step inside a trace, such as a model call or a tool call, with attributes like model, token counts and stop reason. Keep raw customer text out of span attributes (12)
- **Trace:** the record of one task from start to finish, made of spans arranged as a tree. It answers "what happened to this ticket?" (12)
- **ZDR (zero data retention):** an arrangement with a model provider under which prompts and responses are not stored after the response is returned, apart from limited legal and misuse exceptions. Agreed per organisation and limited to eligible features (12)

## Delivery and customer terms

- **ADKAR:** a change management model: Awareness, Desire, Knowledge, Ability, Reinforcement. A way to check what each group of users still needs before they'll adopt something
- **Baseline:** how the work performs today, measured before the pilot
- **CAC (customer acquisition cost):** everything spent winning customers in a period, divided by new customers. Include the pilot's FDE time (21)
- **Champion:** the person on the customer side who drives the pilot day to day
- **Change request:** a written, agreed change to the scope, timeline or cost of a project after the plan is signed
- **DPA (data processing agreement):** the contract that sets out how a vendor may handle the customer's personal data
- **FDE:** Forward Deployed Engineer
- **First wave:** the first group of real users in a pilot
- **Gross margin:** revenue minus the cost of serving it (model calls, hosting, support), as a share of revenue. For AI products the model cost line can swing it a lot (21)
- **Guardrail metric:** a number that must not get worse while you improve the primary metric
- **Human in the loop:** a person reviews or approves AI output at a defined step
- **Hypercare:** the short period right after go live when the delivery team gives extra close support before handing over to normal operations
- **LTV (lifetime value):** monthly gross profit per customer times how many months a customer stays. Usually compared with CAC (21)
- **Payback:** CAC divided by monthly gross profit: how many months a customer takes to pay back what it cost to win them (21)
- **Pilot:** a time boxed, measured trial of a use case with real users
- **Readout:** the meeting (and document) where you present results to the sponsor and ask for a decision
- **Slice one:** the smallest part of a use case shipped first to prove value
- **SOW (statement of work):** the contract document that defines what will be delivered, by when, and for how much
- **Sponsor:** the exec who owns the business goal
- **Stakeholder map:** a list of everyone who can help or block the project, with what each one cares about and how much influence they have
- **TAM, SAM, SOM:** total, serviceable and obtainable market. Build them bottom up from customers you can count, and plan on the SOM (21)
- **WISMO:** "where is my order", the most common kind of ticket in retail and logistics support, and the main ticket type in this guide's Tidewell Freight example
