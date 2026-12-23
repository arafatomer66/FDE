# Prerequisites: if you're starting from zero

The main guide assumes you can already build software. If you're switching careers or still learning to code, do this first. Every course linked here is free to study (some sites sell optional certificates, which you don't need). One thing is not free: in weeks 17 and 18 you call a live model API, and that's paid. It's a small amount, and I've put the sums in [what it costs](#what-it-costs) below so you know before you start.

The plan below is laid out as 18 weeks at 10 to 12 hours a week. That pace assumes you already have some footing: you've written a little code before, or you pick up new tools quickly, and you get those hours every single week. If you're starting from nothing, or your weeks are uneven, plan for it to take longer, even twice as long. That's fine, and a week lost to work or family isn't failure. Use the weeks as an order to do things in, not a deadline. Don't rush it. Every FDE skill later in the guide sits on top of this.

## What it costs

- **The courses, the tools and hosting:** free. Use any host with a free tier in week 16
- **The labs' offline parts:** free. The test suite and the retrieval, red team rule checks and MCP labs run with no API key
- **Live API calls (weeks 17 and 18, and every lab marked "needs the API"):** paid, by the token. You buy API credit with a card and each call takes a little from it

How to work out what a run will cost, from the prices in the labs' own price table (per million tokens: Claude Opus 5.5 is $4 for input and $20 for output, Claude Haiku 5.5 is $0.10 and $0.50):

```
one call with 1,000 input tokens and 500 output tokens
  Haiku 5.5: (1,000 × 0.10 + 500 × 0.50) ÷ 1,000,000 = $0.00035
  Opus 5.5:  (1,000 × 4    + 500 × 20  ) ÷ 1,000,000 = $0.014

100 calls like that
  Haiku 5.5: about $0.04
  Opus 5.5:  about $1.40
```

That's arithmetic, not a promise. Your prompts will be a different size, prices change, and the provider may set a minimum credit purchase, so check the provider's current pricing page before you pay. Every lab prints its own token count and cost, so after the first run you'll know your real number. To keep it small, run with `MODEL=claude-haiku-5-5` while you're learning, and move up a tier only when you want to compare.

If you're in Bangladesh and wondering whether your card will work for this, read the "paying for API and cloud services" part of [module 25](guide/25-remote-and-freelance-routes.md) first.

## Am I ready to skip this page?

If you can tick all of these today, go straight to the [roadmap](ROADMAP.md):

- [ ] I can build a small web app with a database and put it online
- [ ] I'm comfortable with Git and the command line
- [ ] I can read code I didn't write and explain what it does
- [ ] I've called an external API from my own code and handled the errors
- [ ] I can write a SQL query with a join and a group by

## The rules

1. **Build, don't watch.** For every hour of video, spend two hours typing code
2. **One language first.** Python. The labs in this guide use it and it's the most common language in AI work
3. **Put everything on GitHub from week 1.** Your commit history is your first portfolio
4. **Use an AI assistant as a tutor, not a ghostwriter.** Ask it to explain, to review your code, to give you hints. If you can't explain a line, you don't keep it
5. **Finish small things.** Six finished small projects beat one unfinished big one

## Week by week

### Weeks 1 to 4: Python, the command line and Git

| Week | Learn | From | Build |
|------|-------|------|-------|
| 1 | Variables, conditions, loops, functions. Running a script from the terminal | [CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/), first lectures. The official [Python tutorial](https://docs.python.org/3/tutorial/) as a reference | A tip calculator, then a number guessing game |
| 2 | Lists, dictionaries, files, errors and exceptions | CS50 Python, next lectures. Practice problems on [Exercism's Python track](https://exercism.org/tracks/python) | A script that reads a CSV of expenses and prints totals per category |
| 3 | The shell: moving around, pipes, searching. Git: commit, branch, merge, push | [The Missing Semester](https://missing.csail.mit.edu/) (shell and Git lectures), [Learn Git Branching](https://learngitbranching.js.org/), GitHub's [Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world) | Put your week 1 and 2 scripts in a GitHub repo with a README |
| 4 | Libraries, virtual environments, a first test | CS50 Python (libraries, unit tests), [pytest getting started](https://docs.pytest.org/en/stable/getting-started.html) | **Project 1: a command line to do list** that saves to a file, with five tests |

If you want the wider computer science picture (memory, algorithms, how the web works), [Harvard CS50x](https://cs50.harvard.edu/x/) is excellent. It's longer, so take it alongside or after this plan, not instead of building.

### Weeks 5 to 6: how the web works, and other people's APIs

| Week | Learn | From | Build |
|------|-------|------|-------|
| 5 | HTTP, URLs, status codes, JSON, client and server | [MDN: Learn web development](https://developer.mozilla.org/en-US/docs/Learn_web_development) | Call a free public API from Python and print something useful from the JSON |
| 6 | API keys, environment variables, timeouts, retries, reading API docs | The docs of whichever API you pick | **Project 2: a command line tool on a real API** (weather, exchange rates, GitHub). It must handle a wrong input and a failed request without crashing |

### Weeks 7 to 8: data and SQL

| Week | Learn | From | Build |
|------|-------|------|-------|
| 7 | SELECT, WHERE, JOIN, GROUP BY | [SQLBolt](https://sqlbolt.com/) (all lessons). Going deeper: [CS50's Introduction to Databases with SQL](https://cs50.harvard.edu/sql/) | Load your expenses CSV into SQLite and answer five questions with queries |
| 8 | Messy data: duplicates, blanks, bad dates. Using a database from Python | Python's built in `sqlite3` module docs | **Project 3: a data clean up script.** Take a messy public CSV, clean it, load it, and write a one page report of what you found and what you had to fix |

FDEs spend a lot of time in other people's messy data. Project 3 is closer to the real job than it looks.

### Weeks 9 to 11: a backend of your own

| Week | Learn | From | Build |
|------|-------|------|-------|
| 9 | Routes, request and response models, validation | [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) | An API with two endpoints that returns JSON |
| 10 | Storing data behind an API. Create, read, update, delete | FastAPI tutorial (SQL databases section) | Add a database to it |
| 11 | Tests for an API. Basic login. Reading someone else's code | pytest docs. Read the source of one small open source project you use | **Project 4: a notes or expenses API** with a database, tests and a README that shows how to run it |

### Weeks 12 to 15: enough frontend to demo

You don't need to be a frontend expert. You need to put a usable screen in front of a customer, and to read the TypeScript and React you'll find in their repos. Four weeks gets you there.

| Week | Learn | From | Build |
|------|-------|------|-------|
| 12 | HTML, CSS, layout with Flexbox and Grid, making a page work on a phone | [MDN: Learn web development](https://developer.mozilla.org/en-US/docs/Learn_web_development) (the HTML, CSS and layout sections), [Flexbox Froggy](https://flexboxfroggy.com/) and [Grid Garden](https://cssgridgarden.com/) for practice | A one page profile or product page that looks right on a laptop and a phone, with no framework |
| 13 | JavaScript: variables, functions, arrays and objects, the DOM, `fetch`, `async` and `await`, handling a failed request | [javascript.info](https://javascript.info/) (part 1, and the promises and async chapters) | A single page that lists items from your project 4 API, with a loading state and an error message when the API is down |
| 14 | TypeScript basics, then React: components, props, state, forms | The [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html) (the basics and everyday types), [React: Learn](https://react.dev/learn) (the tutorial and "Thinking in React") | Rebuild week 13's page in React with TypeScript, typed API responses and a form that adds an item |
| 15 | Next.js: Server and Client Components, routing, Server Actions. Styling with Tailwind, and shadcn/ui components | [Next.js: Learn](https://nextjs.org/learn) (the App Router course), [Tailwind docs](https://tailwindcss.com/docs), [shadcn/ui docs](https://ui.shadcn.com/docs) | **Project 5: a small web front end** for project 4 in Next.js: list, add, delete, styled with Tailwind, with a basic login in front |

The login in project 5 can be simple. You'll do it properly in [module 26](guide/26-frontend-and-auth.md) and lab 15, which also give you a finished Next.js app to compare yours with.

Want a full structured web curriculum instead? [The Odin Project](https://www.theodinproject.com/), [freeCodeCamp](https://www.freecodecamp.org/) and [Full Stack Open](https://fullstackopen.com/en/) are all free and good. Pick one and stick to it. Hopping between courses is the most common way people stall.

### Week 16: put it online

| Learn | From | Build |
|-------|------|-------|
| Containers, environment config, deploying, reading logs | [Docker's get started guide](https://docs.docker.com/get-started/) and the docs of any host with a free tier | Projects 4 and 5 running at a public URL. Break it on purpose and find the error in the logs |

### Weeks 17 to 18: AI native engineering

| Week | Learn | From | Build |
|------|-------|------|-------|
| 17 | Calling an LLM API, reading tokens and cost, structured output | [Lab 01](labs/01_first_call.py) and [lab 02](labs/02_structured_output.py) in this repo, [module 03](guide/03-ai-capabilities-and-limits.md) | Run both labs. Change lab 02 to classify something of your own |
| 18 | Working with a coding agent: asking for a plan, reviewing its changes, saying no | [Module 06](guide/06-coding-agents-in-customer-repos.md) | **Project 6: add one AI feature to project 4** (for example, auto categorise a note). Ten test examples, and a count of how many it gets right |

Rule for these two weeks and forever after: if you can't explain the code, you don't ship it.

## The six projects, in one list

1. Command line to do list with tests
2. Command line tool on a real API with error handling
3. Data clean up script with a written report
4. API with a database and tests
5. Web front end for it, in Next.js and TypeScript, with a login
6. One AI feature with ten test examples and a score

All six on GitHub, each with a README that says what it does, how to run it and what you'd improve.

## Readiness checklist

Start the [roadmap](ROADMAP.md) at week 1 when all of these are true:

- [ ] All six projects are finished and on GitHub
- [ ] Projects 4 and 5 are online at a public URL
- [ ] I can explain every line in them
- [ ] I can clone a small unfamiliar repo, run it, and make a change within an hour
- [ ] I can write a SQL query with a join and a group by without looking it up
- [ ] I've found and fixed a bug by reading logs or a stack trace
- [ ] I've run labs 01 and 02 and changed one of them
- [ ] I can explain to a friend what an API, a database and a token are

Missing one or two? Fix those first. They come back in every later module.

## If you get stuck

- Stuck for more than 30 minutes: write down what you expected, what happened, and what you tried. Half the time writing it fixes it. Then ask someone, or an AI assistant, with that note
- Bored: you're probably watching instead of building. Skip ahead to the week's project and come back to the lessons when you hit a wall
- Overwhelmed: drop to one hour a day and keep the streak. Stopping for two weeks costs more than going slowly
