# Data permission: [Client] / [Use case]

Written permission from a client to use their customers' data in a pilot. Get it signed before you see a single real record, even if the owner says "just take what you need". It protects their customers, it protects them, and it protects you: if anything is ever questioned, this page shows what you were allowed to do. It goes with the [pilot agreement](pilot-agreement.md).

**This is a starting point, not legal advice.** Data protection law differs between countries and between industries, and some data (health, children's, payment card, government ID) carries extra rules. If the pilot touches any of those, or data about people in another country, the client needs proper advice before signing. Inside a larger company this page is not enough: their security and legal teams own the process ([module 23](../guide/23-security-procurement-legal.md)).

**Client:**  **Engineer:**  **Pilot:**  **Date:**  **Valid from ___ to ___**

## 1. What data, and why

One row per kind of data. If you can't say why you need a field, don't ask for it.

| Data | Fields included | Contains personal data? | Why the pilot needs it | Fields left out on purpose |
|------|-----------------|-------------------------|------------------------|----------------------------|
| | | | | |
| | | | | |

**Never included:** (for example payment card numbers, passwords, ID document numbers, health information)

**How much:** (for example "a sample of 200 messages", "read access to one table")

## 2. What the engineer may do with it

- [ ] Read it to understand how the work is done
- [ ] Use it to build and test the pilot tool
- [ ] Keep a small set as test cases, with names and contact details removed
- [ ] Send it to a model provider so the tool can work (details in section 3)
- [ ] Nothing else. In particular: not for any other client, not for training any model of the engineer's own, not shared with anyone not named here

## 3. Where it's processed

| Place | What goes there | Who runs it | Whose account | Terms that apply |
|-------|-----------------|-------------|---------------|------------------|
| The client's own systems | | Client | Client | |
| The engineer's laptop | | Engineer | | Disk encrypted: yes / no. Screen lock: yes / no |
| Hosting for the tool | | | | |
| Model provider | | | | The provider's current published data terms, copy attached, checked on ___ |

Fill in the "terms that apply" column from the provider's own current documents, not from memory. Whether the provider keeps the data, for how long, and whether it's used for training depends on the provider, the plan and the settings. If you can't find the answer in writing, that's a question to settle before signing.

**Does any data leave the country?** yes / no. If yes, where, and has the client checked that's allowed for this data?

## 4. Who can see it

| Person | Role | Access to | Until |
|--------|------|-----------|-------|
| | Engineer | | |
| | Client's staff using the tool | | |

Nobody else. The engineer doesn't use subcontractors or share logins.

## 5. How long it's kept

| Store | What's in it | Kept until | Deleted how |
|-------|--------------|------------|-------------|
| Sample on the engineer's laptop | | | |
| Test cases (personal details removed) | | | |
| Tool logs | | | |
| Model provider | | As the provider's terms say | |

## 6. Deletion and the end of the pilot

- Within ___ days of the end date, or of the client asking, the engineer deletes every copy outside the client's systems and confirms it in writing, listing what was deleted and from where
- Access the client gave the engineer (accounts, keys) is removed on the end date
- What stays with the client: (the tool, its logs, the test cases)

## 7. If something goes wrong

- If the engineer thinks data has been lost, exposed or sent to the wrong place, they tell the client's contact the same day, by phone and then in writing: what, when, how many records, what's been done
- **Client contact for this:**  **Engineer contact:**
- The client decides whether its customers or any authority need to be told. The engineer helps with the facts

## 8. What may be published

| Thing | Allowed? |
|-------|----------|
| Naming the client in a portfolio or CV | yes / no |
| Results as numbers (time saved, volumes), checked by the client first | yes / no |
| Screenshots, with all customer data replaced by made up data | yes / no |
| Any real customer data, in any form | Never |

## 9. Signatures

"I confirm I have the authority to give this permission for the data listed above."

| | Client | Engineer |
|---|--------|----------|
| Name and role | | |
| Signature (or "agreed" by email, attached) | | |
| Date | | |

## Filled in example: Padma Parcel

Fictional. Same made up client and engineer as the example in the [pilot agreement](pilot-agreement.md). It was signed a week before the agreement, on the first day of discovery, because it has to exist before the engineer sees any data. Where an answer depends on a real provider's terms, the example says where it comes from and doesn't invent it.

**Client:** Padma Parcel Ltd.  **Engineer:** Tania Ahmed  **Pilot:** draft replies for parcel tracking messages  **Date:** 24 February  **Valid from 24 February to 2 May**

**What data, and why.**

| Data | Fields included | Contains personal data? | Why the pilot needs it | Fields left out on purpose |
|------|-----------------|-------------------------|------------------------|----------------------------|
| Support messages asking where a parcel is | Message text, date, parcel ID | Yes: customers sometimes type a name, phone number or address into the message | To see what people ask, and to test drafts against real questions | Sender's phone number and profile name are masked by the office manager before the sample is exported |
| Parcel tracking table | Parcel ID, status, last scan time, branch | No | The draft has to state the real status | Sender and receiver names, addresses, phone numbers, payment amounts |

**Never included:** payment details, national ID numbers, the staff payroll sheet that sits in the same folder.

**How much:** a masked sample of 200 messages from February. Read only access to one view of the tracking table.

**What the engineer may do with it.** Read it, build and test with it, keep 30 messages as test cases with personal details removed, and send message text and parcel status to the model provider so the tool can draft. Nothing else.

**Where it's processed.**

| Place | What goes there | Who runs it | Whose account | Terms that apply |
|-------|-----------------|-------------|---------------|------------------|
| Padma Parcel's office server | The tool, its logs, the tracking view | Padma Parcel | Padma Parcel | Their own |
| Tania's laptop | The masked sample of 200 messages, during the build only | Tania | | Disk encrypted: yes. Screen lock: yes |
| Model provider | Message text and parcel status, one message at a time | The provider | Padma Parcel's own API account, opened by Kamal | The provider's published data terms, printed and attached, checked on 22 February. Kamal read the retention and training sections himself before signing |

**Does any data leave the country?** Yes, to the model provider. Kamal checked with his own adviser that this is acceptable for tracking messages with phone numbers masked.

**Who can see it.**

| Person | Role | Access to | Until |
|--------|------|-----------|-------|
| Tania Ahmed | Engineer | The sample, the tracking view, the tool's logs | 2 May |
| Three named support staff | First users | The tool | Ongoing |
| Office manager | Checks 20 sent replies a week | The tool's logs | Ongoing |

**How long it's kept.**

| Store | What's in it | Kept until | Deleted how |
|-------|--------------|------------|-------------|
| Sample on Tania's laptop | 200 masked messages | 2 May | Deleted, and the bin emptied. Confirmed by email |
| Test cases | 30 messages, personal details removed | Stay with Padma Parcel on their server | Not on Tania's laptop after 2 May |
| Tool logs | Message text, status looked up, draft | 30 days, then deleted automatically | A scheduled job on the server |
| Model provider | As the attached terms say | As the attached terms say | Through Padma Parcel's own account |

**Deletion.** Within 7 days of 2 May, or of Kamal asking. Tania's login to the server and her access to the API account are removed on 2 May.

**If something goes wrong.** Tania phones Kamal the same day. Client contact: Kamal Hossain. Engineer contact: Tania Ahmed.

**What may be published.** Naming the client: yes. Results as numbers, checked by Kamal: yes. Screenshots with made up data: yes. Real customer data: never.

**Signatures.** Kamal Hossain, owner, 24 February. Tania Ahmed, 24 February.
