# Kickoff

Three parts: the email that sets it up, the pre read people get two days before, and the timed agenda. The kickoff is the first meeting of week 0. Often the use case isn't chosen yet, and then the meeting agrees where you'll look and how you'll choose. One hour is enough. The goal is not to present. It's to leave with names, dates and access requests that people have said yes to out loud. Filled in example: [case study documents](../case-study/documents.md#2-kickoff-agenda).

**Customer:**  **Date and time:**  **Length:** 60 minutes  **Where / link:**  **Run by:**  **Note taker:**

## 1. Who must be there

| Person | Role | Why they're needed | Confirmed? |
|--------|------|--------------------|------------|
| | Exec sponsor | States the goal, first 15 minutes at least | |
| | Champion | Owns the users and the weekly rhythm | |
| | Technical owner | Access, environment, takes it over later | |
| | Security / IT | Hears the data flow early | |
| | Account lead (our side) | Commercial questions | |
| | FDE | Runs it | |

If the sponsor can't come, move the meeting. Don't run a kickoff without them.

## 2. Kickoff email

Send a week before. Edit the parts in brackets.

> **Subject:** [Customer] × [Our company]: kickoff for [use case], [date]
>
> Hi all,
>
> I'm [name], the engineer who'll be working with you on [use case] for the next [N] weeks. [Sponsor] asked us to [goal in one line, in their words].
>
> I've booked one hour on [date, time] to kick off. By the end of it I'd like us to have agreed:
>
> 1. The one workflow we start with [or, if it isn't chosen yet: which parts of the work we'll look at this week, and how we'll pick one]
> 2. How we'll measure it, and what counts as success
> 3. Who does what, and how much time it needs from each of you
> 4. The access and security steps, with a name and date on each
>
> A two page pre read is attached. It should take ten minutes. If something in it is wrong, tell me before the meeting. That's the most useful thing you can do.
>
> Two things I need before we meet:
>
> - [Technical owner]: could you start the access request for [systems]? Details are on page 2
> - [Security contact]: I've attached a one page summary of the data flow [or, before the use case is chosen: of where the model would run]. Who should review it, and what steps does the review go through?
>
> Thanks,
> [Name]

## 3. Pre read (send 2 working days before)

Two pages, no more.

| Section | Content |
|---------|---------|
| Why we're here | The ask, in the sponsor's words. The business number behind it |
| What we heard so far | Three to five lines from discovery, or "discovery starts this week" |
| Proposed first workflow | One paragraph. What's in, what's out |
| How we'll know it worked | Draft measures: one primary, two guardrails, one adoption |
| How we'll work | Weekly rhythm, Friday update, where questions go |
| What we need from you | Access list, users' time, a domain expert, a security reviewer. Name and date for each |
| Timeline | Week by week, one line each |
| Open questions | The three you most need answered in the meeting |

Attach: draft [pilot plan](pilot-plan.md) if you have one, the [security one pager](security-one-pager.md).

## 4. Timed agenda (60 minutes)

| Time | Min | Topic | Who leads | Output |
|------|-----|-------|-----------|--------|
| 0:00 | 5 | Introductions: name, role, one thing you want from this | FDE | Everyone has spoken |
| 0:05 | 10 | Why now, and what good looks like in a year | Sponsor | The goal, in the sponsor's words |
| 0:15 | 10 | The first workflow: what's in, what's out. If it isn't chosen yet: where we'll look this week and how we'll choose | FDE, champion | Scope agreed, or a discovery plan with a day for the decision |
| 0:25 | 10 | How we'll measure: baseline, comparison group, target, guardrails | FDE | Draft measures, and who signs them |
| 0:35 | 10 | Access, data and security: what, who, by when | Technical owner, security | Every item has a name and a date. The steps of the security review are known |
| 0:45 | 5 | How we'll work: weekly rhythm, update, channel, who's the first wave | Champion | Days and times booked |
| 0:50 | 5 | Risks and worries: one each, round the table | Everyone | Top three in the [risk register](risk-register.md) |
| 0:55 | 5 | Actions read back, next meeting | FDE | Action list everyone has heard |

## 5. What to say at the start

> "Thanks for making the time. My job over the next [N] weeks is to get one workflow working for real users here, measure whether it helps, and leave you able to run it without me. I'd rather prove one thing properly than demo ten. Today I want to leave with the scope, the measures and the access steps agreed. I'll send notes and actions within the hour."

## 6. Decisions and actions

| # | Decision made | By whom |
|---|---------------|---------|
| 1 | | |

| # | Action | Owner | Due |
|---|--------|-------|-----|
| 1 | | | |

## 7. Within an hour of the meeting

- [ ] Notes and actions sent to everyone (use [meeting notes](meeting-notes.md))
- [ ] Decisions added to the [decision log](decision-log.md)
- [ ] Access requests raised, ticket numbers noted
- [ ] Weekly working sessions and the readout date in calendars
- [ ] [Stakeholder map](stakeholder-map.md) updated
