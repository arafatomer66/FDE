# Pilot agreement: [Client] / [Use case]

One page between you, working for yourself, and a client, for a small paid pilot. It says what you'll do, how you'll both know it worked, what it costs, what happens to their data, who owns the result, and how either of you can stop. Sign it before any work starts, together with the [data permission](data-permission.md). The detail lives in the [pilot plan](pilot-plan.md); this page is the promise around it.

**This is a starting point, not legal advice.** I'm an engineer, not a lawyer. Contract, tax and data protection rules differ between countries, and a clause that's normal in one place can be unenforceable in another. Have a lawyer in your country read it once before you use it, and again if a client sends back changes you don't understand.

**Agreement date:**  **Agreement number:**

## 1. Who

| | Engineer | Client |
|---|----------|--------|
| Name / business name | | |
| Address | | |
| Contact (email, phone) | | |
| Person who signs and decides | | |

## 2. Scope

| The engineer will | The engineer will not (unless agreed in writing later) |
|-------------------|--------------------------------------------------------|
| | |
| | |

- **Deliverables:** (the working tool, the results summary, the handoff document)
- **Start date:**  **End date:**  **Length:** ___ weeks
- **The detail** (slice one, users, timeline) is in the pilot plan dated ___, attached. If the two disagree, this page wins on money, data and ownership, and the plan wins on scope

## 3. Success measure

Agreed before any building. Copied from the pilot plan.

| Measure | Baseline | Target | Minimum | How it's measured, and by whom |
|---------|----------|--------|---------|-------------------------------|
| Primary | | | | |
| Guardrail (what must not get worse) | | | | |

- **Decision at the end:** target met and guardrail holds → the client may continue to a wider rollout (priced separately). Between minimum and target → we talk about a short extension. Below minimum or guardrail broken → the pilot stops
- The fee in section 4 is for doing the work properly and reporting the result honestly. It is not conditional on hitting the target, unless you both write that in here: ___

## 4. Price and payment

| Item | Amount | Currency | When it's due |
|------|--------|----------|---------------|
| Pilot fee, fixed | | | ___% on signing, ___% on delivery of the results summary |
| Running costs (model usage, hosting) | Estimate: ___ a month | | Paid by the client directly to the provider, or passed on at cost with receipts |
| Support after the end date | ___ weeks included. After that: ___ a month, or none | | |

- **Invoices** are sent with the [invoice template](invoice.md) and are payable within ___ days
- **Payment route:** (bank transfer / other), and who pays the transfer fees
- **Taxes:** each side handles its own. The fee is stated (including / excluding) ___
- **If a payment is more than ___ days late,** the engineer may pause work until it's paid

## 5. What the client provides

| Item | By when |
|------|---------|
| One person who decides, for about ___ hours a week | |
| Access to: | |
| Staff time for discovery, testing and the first users | |
| Signed [data permission](data-permission.md) | Before any data is shared |

If these are late, the dates move by the same number of days. The fee doesn't change.

## 6. Data and confidentiality

- The engineer uses the client's data only for this pilot and only as the signed data permission allows
- Each side keeps the other's confidential information private, during the pilot and for ___ years after
- The engineer may describe the work publicly (portfolio, CV, interviews): yes, naming the client / yes, without naming the client / no. Any published numbers are checked by the client first

## 7. Who owns what

| Thing | Owner |
|-------|-------|
| The client's data, documents and systems | Client, always |
| What's built for this pilot (code, prompts, configuration, test cases made from the client's data) | Client, once the fee is paid in full. Until then the client may use it for the pilot only |
| Tools, libraries and templates the engineer had before or builds for general use | Engineer. The client gets a permanent right to use whatever is inside the delivered work |
| Third party software and model services | Their own licences and terms. Listed here: ___ |
| What the engineer learned (general skills and methods, no client data) | Engineer may reuse |

## 8. Changes

Anything outside section 2 is written down first: what, how long, how much. Work on it starts when the client says yes in writing (an email is enough).

## 9. Ending early

- Either side may end this with ___ days' written notice, for any reason
- The client pays for work done up to the end date: (the instalments already due, plus a fair share of the next one / a daily rate of ___ for days worked)
- The engineer hands over the work as it stands, removes their own access, and returns or deletes the client's data as the data permission says, within ___ days, confirmed in writing

## 10. What this agreement doesn't promise

- The engineer will work with care and tell the client the truth about results. No specific business result is guaranteed
- A person at the client reviews what the tool produces before it reaches a customer, unless section 2 says otherwise. The client is responsible for what it sends to its own customers
- Limits on liability, which country's law applies and how disputes are settled: ___ (ask your lawyer what to put here. Don't leave it blank and don't copy it from someone else's contract)

## 11. Signatures

| | Engineer | Client |
|---|----------|--------|
| Name | | |
| Signature (or "agreed" by email, attached) | | |
| Date | | |

## Filled in example: Padma Parcel

Fictional. "Padma Parcel" is the made up courier company from [module 25](../guide/25-remote-and-freelance-routes.md), with 8 support staff. The engineer, the owner, the fee and every other detail are invented to show a completed form. **The fee is not a suggested rate.** Module 25 shows how to work out your own.

**Agreement date:** 3 March  **Agreement number:** PP-01

| | Engineer | Client |
|---|----------|--------|
| Name / business name | Tania Ahmed (sole trader) | Padma Parcel Ltd. |
| Address | Dhaka | Dhaka |
| Contact | tania@example.com | kamal@example.com |
| Person who signs and decides | Tania Ahmed | Kamal Hossain, owner |

**Scope.**

| The engineer will | The engineer will not |
|-------------------|-----------------------|
| Build a "draft reply" helper for "where is my parcel" messages, used by 3 of the 8 support staff | Send any message to a customer automatically |
| Look up the parcel status in the tracking table, read only | Change anything in the tracking system |
| Measure time per message before and after, against the 5 staff who don't have it yet | Handle refunds, complaints or any other message type |
| Train the 3 users and hand over to the office manager | Provide support after the 4 included weeks, unless section 4 is extended |

- **Deliverables:** the working helper, a two page results summary, a handoff document
- **Start date:** 24 February (discovery week, unpaid, under the data permission signed that day). Paid work starts on signing, 3 March  **End date:** 2 May  **Length:** 10 weeks in all
- **The detail** is in the pilot plan dated 3 March, attached

**Success measure.**

| Measure | Baseline | Target | Minimum | How it's measured, and by whom |
|---------|----------|--------|---------|-------------------------------|
| Primary: average time per tracking message | About 4 minutes, timed during discovery. The two week baseline ending 14 March replaces this figure. The target and minimum stay as written unless both sides agree a change by email | 2.5 minutes or less | 3.2 minutes | Same timing method, weeks 7 and 8, for the 3 users and for the 5 staff without the tool |
| Guardrail: wrong parcel status sent to a customer | Not counted today | 0 | 0 | Office manager checks 20 sent replies a week |

The fee is not conditional on hitting the target.

**Price and payment.**

| Item | Amount | Currency | When it's due |
|------|--------|----------|---------------|
| Pilot fee, fixed | 60,000 | BDT | 50% on signing, 50% on delivery of the results summary |
| Running costs (model usage, hosting) | Estimate: 2,500 a month | BDT | Paid by Padma Parcel on its own account with the model provider and its own server |
| Support after the end date | 4 weeks included. After that: to be agreed, or none | | |

- Invoices payable within 7 days. Bank transfer. Each side pays its own bank's fees
- The fee is stated before any tax that applies. Each side handles its own taxes
- If a payment is more than 14 days late, work pauses until it's paid

**What the client provides.**

| Item | By when |
|------|---------|
| Kamal Hossain, about 1 hour a week | From 24 February |
| Read only access to the parcel tracking table, and a masked sample of 200 support messages | 7 March |
| Half a day sitting with support staff, and 3 staff as first users | Week 1 (done), and from week 5 |
| Signed data permission | Done, 24 February, before discovery |

**Data and confidentiality.** As the data permission dated 24 February. Confidentiality for 2 years. Tania may describe the work publicly, naming Padma Parcel, with numbers checked by Kamal first.

**Who owns what.** As the table in section 7. Third party services: the model provider's API (Padma Parcel's own account, under that provider's terms) and the open source libraries listed in the handoff document.

**Ending early.** 7 days' written notice from either side. Padma Parcel pays the first instalment plus a daily rate of 3,000 BDT for days worked after it, up to the fee. Data returned or deleted within 7 days, confirmed by email.

**What this agreement doesn't promise.** As section 10. Staff review every draft before it's sent. Liability and governing law: the wording Tania's lawyer gave her, not reproduced here.

**Signatures.** Tania Ahmed, 3 March. Kamal Hossain, 3 March (reply by email: "Agreed").
