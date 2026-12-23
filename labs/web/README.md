# Lab 15 web: a Next.js screen for the draft service

A small front end for [lab 15](../15_auth.py): sign in, see your team's tickets, draft a reply, edit it, sign out. It's the pilot UI from [module 26](../../guide/26-frontend-and-auth.md), kept small enough to read in one sitting.

Stack: Next.js 16 (App Router, Server Components, Server Actions), React 19, TypeScript, Tailwind CSS 4, and three components written the way shadcn/ui writes them (`components/ui/`).

## Run it

You need Node 20.9 or newer and lab 15's Python setup ([labs README](../README.md#setup)).

```bash
# terminal 1: the API, with scripted model replies, so no credentials needed
cd labs
AUTH_SECRET=$(python -c "import secrets; print(secrets.token_urlsafe(48))") python 15_auth.py --serve-offline

# terminal 2: the web app
cd labs/web
cp .env.example .env.local
npm install
npm run dev
```

Open http://localhost:3000 (use `localhost`, not `127.0.0.1`: the browser treats localhost as a secure origin, so the cookie behaves the way it will on https). Sign in as `rina` with the password from `DEMO_PASSWORDS` in `15_auth.py`.

Things to try:

- Sign in as rina, then open http://localhost:3000/tickets/T-1003. That's a freight ticket and rina is on parcels, so it's a 404
- Sign in as omar (viewer). You can read tickets, but there's no draft button, and if you call the action anyway, lab 15 says 403
- Open devtools, go to Application → Cookies. The `session` cookie is there, marked HttpOnly. Now type `document.cookie` in the console. It isn't listed, which is the point
- Change the hidden `ticketId` field in devtools to `T-1003` and click Draft. You get "No such ticket". The browser can send anything, so the server checks everything
- Stop lab 15 and reload. You get an error page instead of a crash

`npm run build` and `npm run typecheck` should both pass with no errors.

## How the pieces fit

```
browser ──cookie──▶ Next.js server ──Bearer token──▶ lab 15 (FastAPI) ──▶ model
         (httpOnly)  (Server Components,              (login, roles,
                      Server Actions)                  team check)
```

The browser only ever talks to Next.js. Next.js reads the token from the httpOnly cookie and calls lab 15 from the server. The API URL (`API_URL`, no `NEXT_PUBLIC_` prefix) and the token never reach the browser's JavaScript. This is often called a backend for frontend. It also means lab 15 needs no CORS setup at all.

| File | What it does |
|------|--------------|
| `lib/session.ts` | Sets, reads and clears the cookie: httpOnly, SameSite=Lax, Secure in production, lifetime matching the token |
| `lib/api.ts` | The one place that calls lab 15. Adds the token, sends you to `/login` on a 401, turns errors into `ApiError` |
| `app/actions.ts` | Server Actions: login, logout (kills the server session too, not only the cookie), draft. Each validates its input |
| `proxy.ts` | Next.js 16's renamed middleware. Sends you to `/login` if there's no cookie at all. Optimistic only, the API does the real check |
| `app/tickets/page.tsx` | Server Component: fetches you and your tickets on the server, sends HTML |
| `app/tickets/[id]/draft-panel.tsx` | The only interactive part: a Client Component with `useActionState` |
| `components/ui/` | Button, Card, Input in the shadcn/ui style: plain files you own, styled with Tailwind |

## What this leaves out on purpose

- **Sign in with your company account.** Lab 15 has the PKCE flow and its tests. Wiring it here means a `/auth/callback` route that passes `code` and `state` to lab 15. It's the first stretch exercise in module 26
- **Refreshing the token.** It lasts 15 minutes and then you sign in again. A real app either refreshes it in the background or uses a longer server session
- **A component library install.** `npx shadcn@latest init` sets up the real thing. Here the three components are written out so nothing is hidden
- **Tests.** Lab 15's 47 tests cover the rules. For the UI, the next step is Playwright: sign in, open another team's ticket, expect the 404 page

One thing I hit while building it: in Next.js 16.5, a Server Action made with `.bind(null, id)` and used with `useActionState` hung on the no JavaScript form path. The normal path worked. A hidden form field works on both, so that's what the draft panel uses. Either way the id is untrusted input.
