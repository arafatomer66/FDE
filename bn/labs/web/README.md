# ল্যাব 15 web: draft সার্ভিসের জন্য একটা Next.js স্ক্রিন

[ল্যাব 15](../../../labs/15_auth.py) এর জন্য একটা ছোট front end: sign in করো, নিজের টিমের টিকেট দেখো, একটা রিপ্লাই ড্রাফট করো, এডিট করো, sign out করো। এটা [মডিউল 26](../../guide/26-frontend-and-auth.md) এর pilot UI, এত ছোট রাখা যে এক বসায় পড়ে ফেলা যায়।

Stack: Next.js 16 (App Router, Server Components, Server Actions), React 19, TypeScript, Tailwind CSS 4, আর shadcn/ui যেভাবে component লেখে সেভাবে লেখা তিনটা component (`components/ui/`)।

## চালাও

তোমার লাগবে Node 20.9 বা তার নতুন, আর ল্যাব 15 এর Python setup ([labs README](../README.md#setup))।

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

http://localhost:3000 খোলো (`localhost` ব্যবহার করো, `127.0.0.1` না: browser localhost কে একটা secure origin ধরে, তাই cookie টা ঠিক সেভাবেই আচরণ করে যেভাবে https এ করবে)। `rina` হিসেবে sign in করো, `15_auth.py` এর `DEMO_PASSWORDS` থেকে password নিয়ে।

যা যা চেষ্টা করে দেখবে:

- rina হিসেবে sign in করো, তারপর http://localhost:3000/tickets/T-1003 খোলো। ওটা একটা freight টিকেট আর rina আছে parcels এ, তাই 404
- omar (viewer) হিসেবে sign in করো। টিকেট পড়তে পারবে, কিন্তু কোনো draft বাটন নেই, আর তবুও action টা call করলে ল্যাব 15 বলে 403
- devtools খোলো, Application → Cookies এ যাও। `session` cookie টা ওখানে আছে, HttpOnly চিহ্ন দেওয়া। এবার console এ `document.cookie` টাইপ করো। ওটা তালিকায় নেই, আর পুরো ব্যাপারটা এটাই
- devtools এ লুকানো `ticketId` field টা বদলে `T-1003` করো আর Draft এ ক্লিক করো। পাবে "No such ticket"। browser যা খুশি পাঠাতে পারে, তাই সার্ভার সবকিছু চেক করে
- ল্যাব 15 বন্ধ করে reload দাও। crash এর বদলে একটা error পেজ পাবে

`npm run build` আর `npm run typecheck` দুটোই কোনো error ছাড়া পাস করার কথা।

## টুকরোগুলো কীভাবে জোড়া লাগে

```
browser ──cookie──▶ Next.js server ──Bearer token──▶ lab 15 (FastAPI) ──▶ model
         (httpOnly)  (Server Components,              (login, roles,
                      Server Actions)                  team check)
```

browser শুধু Next.js এর সাথেই কথা বলে। Next.js httpOnly cookie থেকে token টা পড়ে আর সার্ভার থেকে ল্যাব 15 কে call করে। API এর URL (`API_URL`, কোনো `NEXT_PUBLIC_` prefix নেই) আর token কখনো browser এর JavaScript পর্যন্ত পৌঁছায় না। এটাকে প্রায়ই backend for frontend বলা হয়। এর মানে এটাও যে ল্যাব 15 এর কোনো CORS setup ই লাগে না।

| ফাইল | কী করে |
|------|--------------|
| `lib/session.ts` | cookie সেট করে, পড়ে আর মুছে দেয়: httpOnly, SameSite=Lax, production এ Secure, মেয়াদ token এর সাথে মেলানো |
| `lib/api.ts` | একমাত্র জায়গা যেটা ল্যাব 15 কে call করে। token যোগ করে, 401 পেলে তোমাকে `/login` এ পাঠায়, error গুলোকে `ApiError` বানায় |
| `app/actions.ts` | Server Actions: login, logout (শুধু cookie না, সার্ভারের session ও শেষ করে), draft। প্রতিটা নিজের input validate করে |
| `proxy.ts` | Next.js 16 এর নতুন নাম পাওয়া middleware। কোনো cookie ই না থাকলে তোমাকে `/login` এ পাঠায়। শুধু আশাবাদী চেক, আসল চেকটা করে API |
| `app/tickets/page.tsx` | Server Component: সার্ভারেই তোমাকে আর তোমার টিকেটগুলো fetch করে, HTML পাঠায় |
| `app/tickets/[id]/draft-panel.tsx` | একমাত্র interactive অংশ: `useActionState` সহ একটা Client Component |
| `components/ui/` | shadcn/ui স্টাইলে Button, Card, Input: সাদামাটা ফাইল যেগুলোর মালিক তুমি, Tailwind দিয়ে style করা |

## ইচ্ছা করে যা বাদ রাখা হয়েছে

- **কোম্পানির account দিয়ে sign in।** ল্যাব 15 এ PKCE flow আর তার টেস্ট আছে। এখানে জুড়তে হলে একটা `/auth/callback` route লাগবে যেটা `code` আর `state` ল্যাব 15 কে পাঠায়। এটা মডিউল 26 এর প্রথম stretch exercise
- **Token refresh করা।** এটা 15 মিনিট চলে, তারপর আবার sign in করতে হয়। আসল একটা অ্যাপ হয় পেছনে পেছনে এটা refresh করে, নয়তো আরও লম্বা একটা server session ব্যবহার করে
- **component library install।** `npx shadcn@latest init` আসল জিনিসটা সেট আপ করে। এখানে তিনটা component লিখে রাখা, যাতে কিছুই লুকানো না থাকে
- **টেস্ট।** নিয়মগুলো ঢাকে ল্যাব 15 এর 47টা টেস্ট। UI এর জন্য পরের ধাপ Playwright: sign in করো, অন্য টিমের একটা টিকেট খোলো, 404 পেজ আশা করো

এটা বানাতে গিয়ে একটা জিনিসে ধাক্কা খেয়েছিলাম: Next.js 16.5 এ, `.bind(null, id)` দিয়ে বানানো আর `useActionState` এর সাথে ব্যবহার করা একটা Server Action JavaScript ছাড়া form এর রাস্তায় আটকে যাচ্ছিল। স্বাভাবিক রাস্তাটা চলছিল। একটা লুকানো form field দুটোতেই চলে, তাই draft panel ওটাই ব্যবহার করে। যেভাবেই হোক, id টা অবিশ্বস্ত input।
