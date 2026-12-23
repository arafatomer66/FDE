# 26. Frontend and auth: a pilot screen people can sign in to

> **Time:** about 6 hours, plus 4 hours for lab 15 and its web app · **Before this:** modules 02 and 19, and lab 14 · **You'll be able to:** put a small typed web screen in front of a customer's users, have them sign in with a password or their company account, and make sure each person sees and does only what they're allowed to

Module 19 says the best frontend is often no frontend: a Slack bot, a helpdesk sidebar, a CRM button. I still think that. But sooner or later a pilot needs its own screen. The helpdesk has no sidebar API, or the reviewers need a queue, or the sponsor wants something to click in the readout. And the moment you have a screen, you have people signing in to it, and someone in the customer's security team asking how.

This module covers both halves. It's not a frontend course. I'm teaching the 20% you need to build a pilot UI that a customer's users can use, and the auth you need for that UI to pass a security review. If you want to go deep on frontend, the [prerequisites](../PREREQUISITES.md#weeks-12-to-15-enough-frontend-to-demo) list full courses.

The worked example all the way through is [lab 15](../labs/15_auth.py) and its web app in [`labs/web/`](../labs/web/). Lab 15 puts lab 14's draft service behind a login. The web app is a Next.js screen where a Tidewell Freight agent signs in, sees their team's tickets and drafts a reply.

## The frontend you actually need

### TypeScript: types at the edges

Most of the frontend code you'll meet at customers is TypeScript. You need enough of it to read their code and to type your own boundaries:

```ts
// What lab 15 sends back. Write the type once, use it everywhere.
export type User = { username: string; name: string; role: "viewer" | "agent" | "lead" | "admin"; team: string };
export type Ticket = { id: string; team: string; customer: string; subject: string; text: string };
```

That `role` type means a typo like `"admn"` fails at build time instead of in front of the sponsor. Turn on `"strict": true` in `tsconfig.json` and leave it on.

One thing catches every Python developer: **TypeScript types disappear when the code runs.** `api<Ticket>("/v1/tickets/T-1")` tells the compiler what to expect. It doesn't check what the server really sent. For anything from outside your code (an API you don't own, a form, a webhook, model output), check it at runtime too, with a schema library like [Zod](https://zod.dev). Same rule as Pydantic in module 19: validate everything that comes in.

### React: components, props, state

A React component is a function that takes props and returns UI. State is data that changes and makes the UI redraw. That's most of it. Read [React: Learn](https://react.dev/learn), do the tic tac toe tutorial and "Thinking in React", and you know enough to start.

Two habits that save trouble in a pilot:

- **Keep components small and dumb.** One component fetches, the ones under it just display. The ticket page in `labs/web` fetches on the server and hands plain data to the parts below
- **Treat `useEffect` as a last resort.** Most data fetching belongs on the server (next section) or in a form action, not in an effect that runs after the page draws

### Next.js: what runs where

Next.js is the most common way to build a React app now, and it's the default in module 19's reference stack. The idea that matters most is that **some code runs on the server and some in the browser**, and you choose:

| | Server Component (the default) | Client Component (`"use client"` at the top) |
|--|--|--|
| Runs | On the server, for each request | In the browser |
| Can | Read cookies, call your API with a secret, query a database | Use state, respond to clicks, use `useActionState` |
| Can't | Respond to clicks or hold state | See secrets. Anything in it is public |
| In `labs/web` | `app/tickets/page.tsx` fetches the user and tickets | `draft-panel.tsx`, the button and the draft box |

Then three more pieces:

- **Server Actions** (`"use server"`): functions the browser can call, like a form's submit. Login, logout and "draft a reply" are all Server Actions in [`app/actions.ts`](../labs/web/app/actions.ts). They're public endpoints with a nicer syntax, so validate their inputs like any other endpoint
- **Routes are folders.** `app/tickets/[id]/page.tsx` is `/tickets/T-1001`
- **`proxy.ts`** runs before a page renders. Next.js 16 renamed it from `middleware.ts`, so you'll see both names in customer repos. Use it for quick redirects, not as your only security check (more on that below)

### Tailwind and shadcn/ui: looking decent fast

Nobody should spend pilot time on CSS. **Tailwind** lets you style with classes in the markup (`rounded-md border px-4`), so there's no stylesheet to keep in sync. **shadcn/ui** isn't a library you install. It's a set of good, accessible components that a CLI copies into your repo as plain files. You own them, so matching a customer's brand is editing a file, not fighting a theme API.

`labs/web/components/ui/` has three of them (Button, Card, Input), written out by hand in the same style so you can see there's no magic. In a real project, `npx shadcn@latest init` and then `npx shadcn@latest add button` does it for you.

### Accessibility, the minimum

The customer's users may include people on screen readers or keyboards, and some customers check. The minimum costs almost nothing:

- Every input has a `<label>`
- Errors use `role="alert"` so screen readers announce them
- Everything works with Tab and Enter, and focus is visible (`focus-visible:` styles)
- Buttons are `<button>`, links are `<a>`. Not a `<div>` with a click handler

## Where the token lives

This is the frontend decision with the most security weight, and the one I see done wrong most often:

| Where | What goes wrong | Use it? |
|--|--|--|
| `localStorage` | Any script on the page can read it. One XSS bug, one compromised npm package, and the token is gone | No |
| A normal cookie | Same: `document.cookie` can read it | No |
| **httpOnly cookie** | JavaScript can't read it. The browser sends it automatically, so you need SameSite and CSRF care (below) | Yes |
| **httpOnly cookie + backend for frontend** | The browser only talks to your Next.js server. That server holds the cookie and calls the API with the token | Yes, and it's what `labs/web` does |

```
browser ──cookie──▶ Next.js server ──Bearer token──▶ lab 15 ──▶ model
         (httpOnly)                                   (checks every call)
```

The cookie settings in [`lib/session.ts`](../labs/web/lib/session.ts), and why:

```ts
store.set("session", token, {
  httpOnly: true,                                   // document.cookie can't see it
  secure: process.env.NODE_ENV === "production",    // https only once deployed
  sameSite: "lax",                                  // not sent on cross site POSTs
  path: "/",
  maxAge: maxAgeSeconds,                            // dies with the token
});
```

A nice side effect: since the browser never calls lab 15 directly, lab 15 needs no CORS setup at all, and its URL never appears in the page.

## Three checks, every request

People say "auth" for three different questions. Keep them apart, because each one fails in its own way:

| Check | Question | In lab 15 | Fails as |
|--|--|--|--|
| **Authentication** | Who are you? | The middleware checks the token | 401 |
| **Authorisation** | What may your role do? | `require_role("agent")` on the draft route | 403 |
| **Object level** | May you touch *this* record? | `can_see(user, ticket)`, the team check | 404 |

The third one is where real breaches happen. Your login is perfect, your roles are right, and then `/v1/tickets/T-1003` returns a ticket from another team because the code looked up the id and never asked whose it was. OWASP puts this first on its [API security top 10](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) as broken object level authorisation. In an AI pilot it's worse, because the same missing check lets the model read records the user couldn't, then summarise them for the user.

How lab 15 makes it hard to get wrong:

- **Deny by default.** One middleware guards every `/v1` path. A route is public only if it's named in `PUBLIC_PATHS`. Whoever adds a route next month gets protection without remembering to ask for it. `test_every_v1_route_needs_a_token_unless_listed_public` walks every route and fails if one answers without a token
- **One rule, one place.** `can_see()` is the only code that decides who sees a ticket. Listing, reading and drafting all call it
- **404, not 403**, for a ticket you may not see. A 403 tells an attacker "this id exists, keep trying"
- **The server's copy of the data.** `POST /v1/tickets/{id}/draft` takes only the id. The ticket text comes from the server, so nobody can draft against words they typed and file it under a real ticket
- **The check runs before the model call.** A refused request costs nothing. The tests prove the fake model was never called

And in the browser: hiding the draft button from a viewer is for the user's sake, not security. The web app hides it, and lab 15 refuses a viewer anyway. Same for `proxy.ts`: it redirects you if there's no cookie at all, but it can't tell a valid token from a dead one, and it doesn't try. **The API checks every call. Everything in front of it is convenience.**

## Sessions, tokens and JWTs

Two common ways to remember who someone is after they sign in:

| | Server session | Signed token (JWT) |
|--|--|--|
| What the client holds | A random id | The claims themselves, signed |
| Server keeps | A row per session | Nothing, in theory |
| Sign out, "kill all sessions for Rina" | Delete the row, done | Can't, until it expires, unless you keep a list |
| Every request | One lookup | Check the signature |

Lab 15 uses both on purpose, because that's what most real systems end up with. The token is a JWT, so you can see the format, and it carries a session id (`sid`) that the server checks on every request. That makes logout real: `test_logout_kills_the_token_at_once`.

Open `sign_jwt` and `verify_jwt` in lab 15 and read them once. A JWT is three base64url parts, `header.payload.signature`, and what matters:

- **The payload is signed, not encrypted.** Anyone holding the token can read it. Lab 15's offline demo prints one. So no secrets and no personal data in there
- **Decide the algorithm yourself.** Never trust the token's own `alg` header. `"alg": "none"` is the classic attack, and `test_alg_none_is_refused` covers it
- **Check `exp`, `iss` and `aud`.** A token issued for another service must fail here
- **Keep it short.** 15 minutes in lab 15. The session behind it can last a working day
- **Don't put the role in it.** Lab 15 reads the role fresh from the user record, so a demotion takes effect at once. `test_a_demotion_takes_effect_without_a_new_token`
- **Refuse a weak key.** Lab 15 won't start if `AUTH_SECRET` is under 32 bytes, because anyone with that key can mint an admin token

I wrote the JWT code by hand so you can read it. In a real project use a maintained library (PyJWT, joserfc, or `jose` in TypeScript), or better, let the customer's identity provider issue the tokens.

## Passwords, if you must

Usually you shouldn't have passwords at all (next section). When a pilot genuinely needs them, for a demo environment or a small customer with no identity provider, lab 15 shows the minimum:

- **Hash with a slow, salted function:** scrypt in lab 15, Argon2id is also good. Never SHA 256 on its own, never anything you can reverse. The [OWASP password storage cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) has current settings
- **Same message for unknown user and wrong password.** And hash something even for an unknown user, so the reply time doesn't give it away either
- **Lock out after repeated failures.** Five in 15 minutes in lab 15. Lock the username, and in production also rate limit by IP at the load balancer
- **Never log a password,** not even a failed one. People type their password into the username box all the time

## Sign in with your company account

What customers actually want is for their staff to use the account they already have: Microsoft Entra ID, Okta, Google Workspace. That's OpenID Connect (OIDC), which sits on top of OAuth 2. The flow, as lab 15 runs it:

1. The user clicks "Sign in with Tidewell". Your server makes a random `state` and a PKCE pair: a secret `code_verifier` and its SHA 256 `code_challenge`. It keeps both and sends the user to the identity provider with the challenge and the state
2. The user signs in on the identity provider's own page. Your app never sees their password
3. The identity provider sends the browser back to your callback with a one time `code` and the same `state`
4. Your server checks the `state` is one it issued (this stops someone planting their own sign in on your user), then swaps the code plus the verifier for the user's identity
5. You check `email_verified`, find the matching user **who already exists in your app**, and start a session

PKCE is what makes a stolen code useless: whoever has the code also needs the verifier, which never left your server. `test_a_stolen_code_without_the_verifier_is_useless` shows it. [RFC 9700](https://datatracker.ietf.org/doc/html/rfc9700), the current OAuth security advice, requires PKCE for public clients like mobile and single page apps, and recommends it for server side apps with a client secret too.

Step 5 matters most for an FDE: **the identity provider proves who someone is. It doesn't decide what they can do in your app.** Lab 15 refuses a verified email that has no account (`test_unknown_or_unverified_emails_get_no_account`). In a real deployment you map the customer's groups to your roles ("Support Agents" group → agent) and agree that mapping in writing with their IT team.

What you'll meet at bigger customers:

- **SAML** instead of OIDC at older enterprises. Same idea, XML instead of JSON. Use a library or a service, never hand roll it
- **SCIM**, so the customer's IT adds and removes users in your app from their side. When someone leaves, their access goes the same day. Security reviewers ask about this
- **MFA** is the identity provider's job, which is one more reason to use theirs

Which library or service: for a Next.js app, [Auth.js](https://authjs.dev) and [Better Auth](https://www.better-auth.com/docs) are open source and handle OIDC, sessions and the cookie details. Hosted services (Auth0, Clerk, WorkOS and others) cost money and save weeks, and WorkOS and Auth0 are built around enterprise SSO and SCIM. If the customer already has an identity provider, the question is only how you connect to it. Don't build your own identity provider for a pilot.

## CSRF, CORS and XSS in one table

Three acronyms that get mixed up all the time:

| | What it is | What stops it in `labs/web` |
|--|--|--|
| **XSS** | Someone gets their script running in your page | React escapes text by default. Never use `dangerouslySetInnerHTML` with model output or user text. The token is httpOnly, so even a working XSS can't read it |
| **CSRF** | Another site makes the user's browser send a request to yours, cookie and all | `SameSite=Lax` on the cookie. Next.js also refuses Server Actions whose `Origin` doesn't match the host. I tested it: a POST with `Origin: https://evil.example` is aborted |
| **CORS** | Browser rules for which other sites' JavaScript may call your API | Nothing needed: the browser never calls lab 15. If your API must be called from a browser, list the exact origins. Never `*` with credentials |

Model output deserves a special mention under XSS. A model can be talked into writing `<script>` or a markdown link to an attacker's site (module 12, prompt injection). Render model text as text. If you render markdown, use a renderer that strips HTML and check where links point.

## Lab 15 and the web app, step by step

1. Run `python 15_auth.py --offline` and read the output top to bottom. Each line is one of the rules above
2. Run `python -m pytest tests/test_auth.py`. 47 tests, offline. Read the test names as a checklist
3. Start lab 15 with `--serve-offline` and the web app with `npm run dev` ([labs/web README](../labs/web/README.md)). Sign in as each of the four users and try the list in that README
4. Read the web app in this order: `lib/session.ts`, `lib/api.ts`, `app/actions.ts`, `app/tickets/page.tsx`, `app/tickets/[id]/draft-panel.tsx`. It's about 400 lines in total
5. Break one thing on purpose and watch a test catch it. Delete the `can_see` check from `visible_ticket`, rerun the tests, then put it back

## The auth part of a security review

When the customer's security team sends their questionnaire (module 23), these are the auth questions you should be able to answer in one line each, with the code to back it:

- [ ] How do users sign in? Their identity provider through OIDC or SAML, with MFA on their side
- [ ] How are users added and removed? SCIM, or a named admin, and how fast removal takes effect
- [ ] What decides what a user can see? Roles mapped from their groups, plus the object level rule, written down
- [ ] Where are tokens kept in the browser? httpOnly, Secure, SameSite cookie. Never localStorage
- [ ] How long do sessions last, and can you end one? Lifetimes, and the revocation path
- [ ] Is every endpoint authenticated? Deny by default, plus the test that proves it
- [ ] Can the AI read data the user couldn't? No: retrieval and tools run as the user, with the same object level checks
- [ ] Where are the secrets? A secret store, rotated, never in the repo or the frontend bundle
- [ ] What's logged? Sign ins, failures and permission denials, with no passwords or tokens in the logs

## Practice

1. Add a `lead` user to lab 15 who can see two teams. **Deliverable:** the change to `can_see`, three new tests (sees both teams, still can't see a third, can draft on both), and the full suite passing
2. Wire up "Sign in with your company account" in `labs/web`. Add a button that calls `/v1/auth/oidc/start`, and an `app/auth/callback/route.ts` that passes `code` and `state` to lab 15 and sets the cookie. Use `FakeIdP.sign_in` to stand in for the identity provider's page. **Deliverable:** the flow working end to end, plus a note on what changes with a real Entra ID or Okta tenant (discovery URL, client registration, redirect URI)
3. Add Zod validation to `lib/api.ts` so a malformed response from lab 15 becomes a clear error instead of a crash somewhere in a component. **Deliverable:** the schema, and a screenshot of the error when you make lab 15 return a ticket with `subject` missing
4. Write a Playwright test (see [Playwright: getting started](https://playwright.dev/docs/intro)): sign in as rina, open `/tickets/T-1003`, expect the not found page. Then sign in as omar and expect no draft button. **Deliverable:** the test file and a passing run
5. Fill in the security review checklist above for a real or imagined customer that uses Okta and has 300 support agents in three teams. **Deliverable:** one page, every line answered, with the parts you'd need their IT team for marked

## Check yourself

1. A developer stores the access token in `localStorage` "because the cookie was annoying with CORS". What's the risk, and what do you suggest?
2. Your login works, roles work, and a pen tester still reads another customer's invoice. What did you most likely miss, and how do you stop it happening again?
3. Why does lab 15 return 404 instead of 403 for another team's ticket?
4. The customer asks you to turn off logout "because JWTs can't be revoked anyway". What's your answer?
5. The sponsor wants anyone with a verified company email to be able to sign in automatically. What's wrong with that, and what do you propose?
6. Your Next.js `proxy.ts` checks for the session cookie. A teammate says that's the access control done. Why isn't it?
7. When would you choose a hosted auth service over Auth.js or Better Auth for a pilot?

<details markdown="1">
<summary>Answers</summary>

1. Any script on the page can read `localStorage`: one XSS bug or one bad npm dependency and every user's token can be stolen. Move the token to an httpOnly, Secure, SameSite cookie, and ideally put a backend for frontend in between, so the browser never calls the API directly and the CORS problem goes away.
2. The object level check: the code fetched the invoice by id without asking whether it belongs to the caller. Fix it in one place (a single "may this user see this record" function that every read goes through), and add a test that tries another customer's id on every endpoint that takes one, so the next endpoint can't skip it.
3. A 403 tells the caller the ticket exists, so they can map which ids are real by trying them. A 404 gives the same answer for "doesn't exist" and "not yours". The test checks that the two replies are identical.
4. A JWT on its own can't be revoked, which is exactly why lab 15 keeps a session id in it and checks it on every request. Logout has to really end the session, or a stolen or shared laptop keeps access until the token expires. Keep logout, keep tokens short, and keep a way to end all of a user's sessions when they leave.
5. Proving who someone is isn't permission. A verified email could belong to a contractor, someone in another department, or someone who should have been offboarded. Pre-provision users (by hand for a pilot, by SCIM later), map the identity provider's groups to roles, and refuse anyone who isn't on the list.
6. It only checks that some cookie exists. It can't tell a valid token from an expired, revoked or forged one, and it says nothing about which records the user may see. The real checks (token, role, object) have to happen in the API, on every call. The proxy is only a fast redirect to the login page.
7. When the customer needs enterprise SSO or SCIM soon, when nobody on the team should be maintaining auth after you leave, or when the weeks saved are worth more than the monthly cost. For a demo with a few users and no identity provider, a library is enough. Either way, never build your own identity provider for a pilot.

</details>

## Real world

- In 2019, KrebsOnSecurity [reported](https://krebsonsecurity.com/2019/05/first-american-financial-corp-leaked-hundreds-of-millions-of-title-insurance-records/) that First American Financial's website exposed about 885 million documents, some with bank account numbers. Anyone with a link to one document could read others by changing a digit in the URL, and no sign in was needed. That's a missing object level check, the same one `can_see` is there to prevent
- A company owns what its AI tells customers, including anything the AI could see that the user shouldn't have. See [Real world #6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)
- Giving an agent more access than the task needs ends badly. The same least privilege idea applies to users. See [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## You're done when

- [ ] You've run lab 15 and its web app, signed in as all four users, and seen each rule from this module happen
- [ ] You can explain authentication, authorisation and object level checks, with an example of each failing
- [ ] You can say where a token should live in the browser and why, without looking it up
- [ ] You've added one feature to lab 15 or the web app with tests, and the deny by default test still passes
- [ ] You can answer the auth part of a security review in one line per question
