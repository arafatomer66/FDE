# Security one pager: [Use case]

Hand this to the customer's security team in week 0, before they ask. It answers the questions every reviewer starts with, so the review begins at the hard parts. Keep it to one page plus the data flow table. Every statement must be true and checkable: take provider terms from the contract and the provider's published documentation, never from memory. Write "to be confirmed" instead of guessing. Filled in example: [case study documents](../case-study/documents.md#10-security-one-pager).

**Customer:**  **Version:**  **Date:**  **Author (FDE):**  **Customer security reviewer:**  **Review status:** not started / in review / approved for pilot / approved for production

## 1. What it does

Two or three lines in plain words. Who uses it, what it reads, what it produces, and whether a person reviews the output before anything happens.

## 2. Architecture summary

- **Where it runs:** (customer's cloud account / our hosted service / on premises), region
- **Components:**
- **Entry point for users:** and how they sign in
- **Network path:** what calls what, over what (for example HTTPS / TLS), any traffic leaving the customer's network
- **Diagram:** link

## 3. Data flow

One row per kind of data. If a field isn't needed, don't send it.

| Data | Classification (public / internal / confidential / personal) | From | To | Sent to the model? | Stored where | Retention | Encrypted in transit / at rest |
|------|--------------------------------------------------------------|------|----|--------------------|--------------|-----------|-------------------------------|
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

**Data that is never sent:** (for example payment card numbers, passwords, health data)

**Data minimisation:** what's masked or dropped before the model sees it.

## 4. Retention and deletion

| Store | What's kept | How long | Who can delete | How deletion is requested |
|-------|-------------|----------|----------------|---------------------------|
| Application logs | | | | |
| Prompt and response logs | | | | |
| Eval set (real cases) | | | | |
| Model provider | | | | |
| Backups | | | | |

**At the end of the pilot:** what's deleted, what's handed over, by when.

## 5. Access

| Who / what | Can access | Level (read / write) | How it's granted | How it's reviewed and removed |
|------------|------------|----------------------|------------------|-------------------------------|
| End users | | | | |
| The application (service account) | | | | |
| FDE | | | | |
| Customer admins | | | | |
| Vendor support | | | | |

- **Authentication:** (SSO, MFA)
- **Secrets:** stored in ___, rotated every ___
- **Least privilege:** the service account can read only ___ and cannot ___
- **Audit log:** what's recorded, where, how long

## 6. Model and provider

| Item | Answer | Source (contract clause or provider document) |
|------|--------|-----------------------------------------------|
| Provider and model | | |
| How it's reached (direct API / through the customer's cloud provider) | | |
| Processing region | | |
| Is customer data used to train models? | | |
| Provider's retention of inputs and outputs | | |
| Sub processors | | |
| Provider's certifications and audit reports | | |
| Data processing agreement in place? | | |

## 7. What the model can and cannot do

| Capability | Allowed? | Control |
|------------|----------|---------|
| Read from systems | | Read only tools, scoped account |
| Write to systems | | |
| Send anything to a customer or third party | | Human approves first |
| Act without a human | | |
| Access the internet | | |

## 8. Prompt injection and misuse defences

Text the model reads (tickets, documents, web pages) can contain instructions written by an attacker. Assume it will.

| Defence | In place? | Detail |
|---------|-----------|--------|
| Untrusted content is passed as data, clearly separated from instructions | | |
| Tools are read only, or writes need human approval | | |
| Tool inputs are validated in code (types, allowed values, row limits) | | |
| The model has no access to secrets | | |
| Output is checked before use (schema, allowed links, no hidden content) | | |
| A human reviews before anything leaves the company | | |
| Red team cases are in the eval set and run on every change | | |
| Limits on steps, spend and rate | | |
| Logs let us reconstruct what the model saw and did | | |

**Known residual risks:** what could still go wrong, and why that's acceptable for this pilot.

## 9. Incidents

| Item | Answer |
|------|--------|
| What counts as an incident here | Wrong output reaching a customer, data sent where it shouldn't go, unexpected tool action, suspected injection |
| How to turn the feature off | |
| Incident contact, customer side (name, phone, email) | |
| Incident contact, our side (name, phone, email) | |
| Who is told, and how fast | |
| Vendor security contact | |

## 10. Open items

| # | Question from security | Owner | Due | Answer |
|---|------------------------|-------|-----|--------|
| 1 | | | | |

## 11. Approval

| Scope approved | Conditions | Approved by | Date |
|----------------|------------|-------------|------|
| Pilot (N users, these data types) | | | |
| Production | | | |
