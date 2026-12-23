# 26. Frontend আর auth: একটা pilot স্ক্রিন, যেটায় মানুষ sign in করতে পারে

> **সময়:** প্রায় 6 ঘণ্টা, সাথে ল্যাব 15 আর ওর web app এর জন্য 4 ঘণ্টা · **আগে পড়ো:** মডিউল 02 আর 19, আর ল্যাব 14 · **শেষে পারবে:** কাস্টমার এর ইউজারদের সামনে একটা ছোট typed web স্ক্রিন বসাতে, ওদেরকে password বা কোম্পানির account দিয়ে sign in করাতে, আর নিশ্চিত করতে যে প্রত্যেকে শুধু ততটুকুই দেখে আর করে যতটুকু তার অনুমতি আছে

মডিউল 19 বলে, অনেক সময় সবচেয়ে ভালো frontend হলো কোনো frontend ই না: একটা Slack bot, একটা helpdesk sidebar, CRM এ একটা বাটন। আমি এখনো তাই মনে করি। কিন্তু আগে হোক পরে হোক, একটা pilot এর নিজের একটা স্ক্রিন লাগেই। helpdesk এর কোনো sidebar API নেই, বা রিভিউয়ারদের একটা queue লাগবে, বা sponsor readout এ ক্লিক করার মতো কিছু চায়। আর যে মুহূর্তে তোমার একটা স্ক্রিন হলো, তখনই সেখানে মানুষ sign in করছে, আর কাস্টমার এর security টিমের কেউ জিজ্ঞেস করছে কীভাবে।

এই মডিউলে দুটো অর্ধেকই আছে। এটা frontend কোর্স না। আমি শেখাচ্ছি সেই 20% যেটা দিয়ে এমন একটা pilot UI বানানো যায় যেটা কাস্টমার এর ইউজাররা ব্যবহার করতে পারে, আর সেই auth যেটা থাকলে UI টা একটা security রিভিউ পার হয়। frontend এ গভীরে যেতে চাইলে [prerequisites](../PREREQUISITES.md#weeks-12-to-15-enough-frontend-to-demo) এ পুরো কোর্সের তালিকা আছে।

পুরোটা জুড়ে উদাহরণ হলো [ল্যাব 15](../../labs/15_auth.py) আর [`labs/web/`](../../labs/web/) এ ওর web app। ল্যাব 15 ল্যাব 14 এর draft সার্ভিসটাকে একটা login এর পেছনে বসায়। web app টা একটা Next.js স্ক্রিন, যেখানে Tidewell Freight এর একজন agent sign in করে, নিজের টিমের টিকেট দেখে আর একটা রিপ্লাই ড্রাফট করে।

## যতটুকু frontend আসলে লাগে

### TypeScript: কিনারায় type

কাস্টমারদের কাছে যত frontend কোড দেখবে, তার বেশিরভাগই TypeScript। ওদের কোড পড়তে পারা আর নিজের সীমানাগুলোতে type দিতে পারার মতো জানলেই চলবে:

```ts
// What lab 15 sends back. Write the type once, use it everywhere.
export type User = { username: string; name: string; role: "viewer" | "agent" | "lead" | "admin"; team: string };
export type Ticket = { id: string; team: string; customer: string; subject: string; text: string };
```

ওই `role` type এর মানে হলো `"admn"` এর মতো একটা টাইপো build এর সময়েই ফেল করবে, sponsor এর সামনে না। `tsconfig.json` এ `"strict": true` চালু করো আর চালুই রাখো।

একটা জিনিসে প্রত্যেক Python ডেভেলপার আটকায়: **কোড চলার সময় TypeScript এর type গায়েব হয়ে যায়।** `api<Ticket>("/v1/tickets/T-1")` compiler কে বলে কী আশা করতে হবে। সার্ভার আসলে কী পাঠাল, সেটা চেক করে না। তোমার কোডের বাইরে থেকে আসা যেকোনো কিছুর জন্য (যে API তোমার না, একটা form, একটা webhook, model এর output) runtime এও চেক করো, [Zod](https://zod.dev) এর মতো একটা schema library দিয়ে। মডিউল 19 এর Pydantic এর মতো একই নিয়ম: যা ঢুকছে সব validate করো।

### React: component, props, state

একটা React component হলো একটা function, যেটা props নেয় আর UI ফেরত দেয়। State হলো এমন ডেটা যেটা বদলায় আর বদলালে UI আবার আঁকা হয়। মোটামুটি এটুকুই। [React: Learn](https://react.dev/learn) পড়ো, tic tac toe tutorial আর "Thinking in React" করো, শুরু করার মতো জানা হয়ে যাবে।

দুটো অভ্যাস যেটা pilot এ ঝামেলা বাঁচায়:

- **Component ছোট আর বোকা রাখো।** একটা component fetch করে, তার নিচেরগুলো শুধু দেখায়। `labs/web` এর টিকেট পেজটা সার্ভারে fetch করে আর নিচের অংশগুলোকে সাদামাটা ডেটা ধরিয়ে দেয়
- **`useEffect` কে শেষ উপায় হিসেবে দেখো।** বেশিরভাগ data fetching এর জায়গা সার্ভারে (পরের সেকশন) বা একটা form action এ, পেজ আঁকার পরে চলা কোনো effect এ না

### Next.js: কোনটা কোথায় চলে

React অ্যাপ বানানোর সবচেয়ে প্রচলিত উপায় এখন Next.js, আর মডিউল 19 এর reference stack এ এটাই ডিফল্ট। সবচেয়ে জরুরি ধারণা হলো **কিছু কোড চলে সার্ভারে আর কিছু browser এ**, আর বেছে নাও তুমি:

| | Server Component (ডিফল্ট) | Client Component (উপরে `"use client"`) |
|--|--|--|
| চলে | সার্ভারে, প্রতিটা request এ | browser এ |
| পারে | cookie পড়তে, secret দিয়ে তোমার API call করতে, database এ query করতে | state রাখতে, ক্লিকে সাড়া দিতে, `useActionState` ব্যবহার করতে |
| পারে না | ক্লিকে সাড়া দিতে বা state রাখতে | secret দেখতে। এর ভেতরের সবকিছুই public |
| `labs/web` এ | `app/tickets/page.tsx` ইউজার আর টিকেটগুলো fetch করে | `draft-panel.tsx`, বাটন আর ড্রাফটের বক্স |

তারপর আরও তিনটা জিনিস:

- **Server Actions** (`"use server"`): এমন function যেটা browser call করতে পারে, যেমন একটা form এর submit। Login, logout আর "রিপ্লাই ড্রাফট করো" সবগুলোই [`app/actions.ts`](../../labs/web/app/actions.ts) এ Server Action। এগুলো আসলে সুন্দর syntax ওয়ালা public endpoint, তাই অন্য যেকোনো endpoint এর মতোই এদের input validate করো
- **Route মানে folder।** `app/tickets/[id]/page.tsx` হলো `/tickets/T-1001`
- **`proxy.ts`** একটা পেজ render হওয়ার আগে চলে। Next.js 16 এটার নাম `middleware.ts` থেকে বদলেছে, তাই কাস্টমারদের repo তে দুটো নামই দেখবে। এটা দ্রুত redirect এর জন্য ব্যবহার করো, তোমার একমাত্র security চেক হিসেবে না (নিচে এ নিয়ে আরও আছে)

### Tailwind আর shadcn/ui: তাড়াতাড়ি দেখতে ভদ্রস্থ

pilot এর সময় CSS এ খরচ করা কারো উচিত না। **Tailwind** দিয়ে markup এর ভেতরেই class দিয়ে style করা যায় (`rounded-md border px-4`), তাই মিলিয়ে রাখার মতো কোনো stylesheet থাকে না। **shadcn/ui** install করার মতো কোনো library না। এটা ভালো, accessible কিছু component এর একটা সেট, যেগুলো একটা CLI সাদামাটা ফাইল হিসেবে তোমার repo তে কপি করে দেয়। ওগুলোর মালিক তুমি, তাই কাস্টমার এর brand এর সাথে মেলানো মানে একটা ফাইল এডিট করা, কোনো theme API এর সাথে যুদ্ধ না।

`labs/web/components/ui/` এ এরকম তিনটা আছে (Button, Card, Input), একই স্টাইলে হাতে লেখা, যাতে দেখতে পাও এখানে কোনো জাদু নেই। আসল প্রজেক্টে `npx shadcn@latest init` আর তারপর `npx shadcn@latest add button` তোমার হয়ে কাজটা করে দেয়।

### Accessibility, একদম ন্যূনতম

কাস্টমার এর ইউজারদের মধ্যে screen reader বা keyboard ব্যবহার করা মানুষ থাকতে পারে, আর কিছু কাস্টমার এটা চেক করে। ন্যূনতমটুকুর খরচ প্রায় শূন্য:

- প্রতিটা input এর একটা `<label>` আছে
- Error এ `role="alert"`, যাতে screen reader সেটা পড়ে শোনায়
- সবকিছু Tab আর Enter দিয়ে চলে, আর focus চোখে পড়ে (`focus-visible:` style)
- বাটন হলো `<button>`, লিংক হলো `<a>`। click handler লাগানো কোনো `<div>` না

## Token টা কোথায় থাকে

frontend এর সিদ্ধান্তগুলোর মধ্যে security র দিক থেকে এটাই সবচেয়ে ভারী, আর এটাই আমি সবচেয়ে বেশি ভুলভাবে করা দেখি:

| কোথায় | কী ভুল হয় | ব্যবহার করবে? |
|--|--|--|
| `localStorage` | পেজের যেকোনো script এটা পড়তে পারে। একটা XSS বাগ, একটা compromised npm package, আর token টা হাওয়া | না |
| সাধারণ একটা cookie | একই কথা: `document.cookie` এটা পড়তে পারে | না |
| **httpOnly cookie** | JavaScript এটা পড়তে পারে না। browser নিজে থেকেই এটা পাঠায়, তাই SameSite আর CSRF নিয়ে সাবধান থাকতে হয় (নিচে) | হ্যাঁ |
| **httpOnly cookie + backend for frontend** | browser শুধু তোমার Next.js সার্ভারের সাথে কথা বলে। cookie টা রাখে ওই সার্ভার, আর token দিয়ে API call করে | হ্যাঁ, আর `labs/web` এটাই করে |

```
browser ──cookie──▶ Next.js server ──Bearer token──▶ lab 15 ──▶ model
         (httpOnly)                                   (checks every call)
```

[`lib/session.ts`](../../labs/web/lib/session.ts) এর cookie সেটিং, আর কেন:

```ts
store.set("session", token, {
  httpOnly: true,                                   // document.cookie can't see it
  secure: process.env.NODE_ENV === "production",    // https only once deployed
  sameSite: "lax",                                  // not sent on cross site POSTs
  path: "/",
  maxAge: maxAgeSeconds,                            // dies with the token
});
```

একটা বাড়তি সুবিধা: browser যেহেতু কখনো সরাসরি ল্যাব 15 কে call করে না, ল্যাব 15 এর কোনো CORS setup ই লাগে না, আর ওর URL পেজে কখনো দেখা যায় না।

## তিনটা চেক, প্রতিটা request এ

মানুষ "auth" বলে তিনটা আলাদা প্রশ্ন বোঝায়। এগুলো আলাদা রাখো, কারণ প্রতিটা নিজের মতো করে ফেল করে:

| চেক | প্রশ্ন | ল্যাব 15 এ | ফেল করলে |
|--|--|--|--|
| **Authentication** | তুমি কে? | middleware token চেক করে | 401 |
| **Authorisation** | তোমার role কী কী করতে পারে? | draft route এ `require_role("agent")` | 403 |
| **Object level** | তুমি কি *এই* record টা ছুঁতে পারো? | `can_see(user, ticket)`, টিমের চেক | 404 |

তিন নম্বরটাতেই আসল breach গুলো হয়। তোমার login নিখুঁত, role ঠিকঠাক, অথচ `/v1/tickets/T-1003` অন্য টিমের একটা টিকেট ফেরত দেয়, কারণ কোড id ধরে খুঁজেছে কিন্তু কখনো জিজ্ঞেস করেনি ওটা কার। OWASP তাদের [API security top 10](https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/) এ এটাকে এক নম্বরে রেখেছে, broken object level authorisation নামে। AI pilot এ এটা আরও খারাপ, কারণ একই চেক না থাকায় model এমন record পড়ে ফেলে যেটা ইউজার পারত না, তারপর ইউজারের জন্য সেটার সারাংশ বানিয়ে দেয়।

ল্যাব 15 কীভাবে এটা ভুল করা কঠিন বানায়:

- **Deny by default।** একটা middleware প্রতিটা `/v1` path পাহারা দেয়। একটা route public হয় শুধু তখনই, যদি `PUBLIC_PATHS` এ ওর নাম থাকে। আগামী মাসে যে নতুন route যোগ করবে, সে মনে করে চাওয়া ছাড়াই সুরক্ষা পেয়ে যাবে। `test_every_v1_route_needs_a_token_unless_listed_public` প্রতিটা route ঘুরে দেখে, আর কোনোটা token ছাড়া উত্তর দিলে ফেল করে
- **এক নিয়ম, এক জায়গা।** কে একটা টিকেট দেখবে সেটা ঠিক করে শুধু `can_see()`। তালিকা দেখানো, পড়া আর ড্রাফট করা, সবাই এটাকেই call করে
- **403 না, 404**, এমন টিকেটের জন্য যেটা তুমি দেখতে পারো না। 403 একজন attacker কে বলে দেয় "এই id আছে, চেষ্টা চালিয়ে যাও"
- **ডেটার সার্ভারের কপি।** `POST /v1/tickets/{id}/draft` শুধু id নেয়। টিকেটের লেখা আসে সার্ভার থেকে, তাই কেউ নিজের টাইপ করা কথার ওপর ড্রাফট বানিয়ে সেটা একটা আসল টিকেটের নামে জমা দিতে পারে না
- **চেক চলে model call এর আগে।** ফিরিয়ে দেওয়া request এর কোনো খরচ নেই। টেস্টগুলো প্রমাণ করে fake model কে কখনো call করা হয়নি

আর browser এ: একজন viewer এর কাছ থেকে draft বাটন লুকানো ইউজারের সুবিধার জন্য, security র জন্য না। web app টা বাটন লুকায়, আর ল্যাব 15 তবুও viewer কে ফিরিয়ে দেয়। `proxy.ts` এর বেলাতেও একই: কোনো cookie ই না থাকলে ও তোমাকে redirect করে, কিন্তু একটা valid token আর একটা মরা token এর পার্থক্য ও বুঝতে পারে না, আর চেষ্টাও করে না। **API প্রতিটা call চেক করে। ওর সামনের সবকিছু শুধু সুবিধার জন্য।**

## Session, token আর JWT

কেউ sign in করার পর সে কে সেটা মনে রাখার দুটো প্রচলিত উপায়:

| | Server session | Signed token (JWT) |
|--|--|--|
| client এর কাছে কী থাকে | একটা random id | claim গুলো নিজেই, signed |
| সার্ভার রাখে | প্রতি session এ একটা row | কিছুই না, তত্ত্বে |
| Sign out, "Rina র সব session শেষ করো" | row টা মুছে দাও, হয়ে গেল | পারবে না, expire হওয়া পর্যন্ত, যদি না একটা তালিকা রাখো |
| প্রতিটা request এ | একটা lookup | signature চেক |

ল্যাব 15 ইচ্ছা করেই দুটোই ব্যবহার করে, কারণ বেশিরভাগ আসল সিস্টেম শেষমেশ এটাতেই গিয়ে দাঁড়ায়। token টা একটা JWT, যাতে তুমি format টা দেখতে পাও, আর এর ভেতরে একটা session id (`sid`) থাকে যেটা সার্ভার প্রতিটা request এ চেক করে। এতে logout সত্যিকারের হয়: `test_logout_kills_the_token_at_once`।

ল্যাব 15 এ `sign_jwt` আর `verify_jwt` খুলে একবার পড়ে নাও। একটা JWT হলো তিনটা base64url অংশ, `header.payload.signature`, আর যেগুলো জরুরি:

- **Payload signed, encrypted না।** token যার হাতে আছে, সে-ই এটা পড়তে পারে। ল্যাব 15 এর offline demo একটা print করে দেখায়। তাই ওখানে কোনো secret বা ব্যক্তিগত ডেটা না
- **Algorithm নিজে ঠিক করো।** token এর নিজের `alg` header কে কখনো বিশ্বাস কোরো না। `"alg": "none"` হলো ক্লাসিক attack, আর `test_alg_none_is_refused` সেটা ধরে
- **`exp`, `iss` আর `aud` চেক করো।** অন্য সার্ভিসের জন্য issue করা token এখানে ফেল করতেই হবে
- **ছোট রাখো।** ল্যাব 15 এ 15 মিনিট। ওর পেছনের session টা পুরো একটা কর্মদিবস চলতে পারে
- **ভেতরে role রেখো না।** ল্যাব 15 role টা প্রতিবার ইউজারের record থেকে নতুন করে পড়ে, তাই কারো পদ নামিয়ে দিলে সেটা সাথে সাথে কার্যকর হয়। `test_a_demotion_takes_effect_without_a_new_token`
- **দুর্বল key ফিরিয়ে দাও।** `AUTH_SECRET` 32 byte এর কম হলে ল্যাব 15 চালুই হয় না, কারণ ওই key যার হাতে আছে সে একটা admin token বানিয়ে ফেলতে পারে

JWT এর কোড আমি হাতে লিখেছি যাতে তুমি পড়তে পারো। আসল প্রজেক্টে একটা maintained library ব্যবহার করো (PyJWT, joserfc, বা TypeScript এ `jose`), বা আরও ভালো, token issue করার কাজটা কাস্টমার এর identity provider কে করতে দাও।

## Password, যদি লাগেই

সাধারণত তোমার password থাকারই কথা না (পরের সেকশন)। যখন একটা pilot এ সত্যিই লাগে, একটা demo environment এর জন্য বা identity provider নেই এমন ছোট একটা কাস্টমার এর জন্য, তখন ল্যাব 15 ন্যূনতমটুকু দেখায়:

- **ধীর, salted function দিয়ে hash করো:** ল্যাব 15 এ scrypt, Argon2id ও ভালো। শুধু SHA 256 কখনো না, উল্টানো যায় এমন কিছু কখনো না। [OWASP password storage cheat sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html) এ এখনকার সেটিং আছে
- **অজানা ইউজার আর ভুল password এর জন্য একই মেসেজ।** আর অজানা ইউজারের জন্যও কিছু একটা hash করো, যাতে উত্তর আসার সময় দেখেও ব্যাপারটা ধরা না যায়
- **বারবার ব্যর্থ হলে lock করো।** ল্যাব 15 এ 15 মিনিটে পাঁচবার। username টা lock করো, আর production এ load balancer এ IP ধরে rate limit ও করো
- **Password কখনো log কোরো না,** ব্যর্থ হওয়াটাও না। মানুষ হরদম username এর বক্সে নিজের password টাইপ করে ফেলে

## কোম্পানির account দিয়ে sign in

কাস্টমাররা আসলে যা চায়: ওদের স্টাফ যে account আগে থেকে ব্যবহার করে সেটা দিয়েই ঢুকবে: Microsoft Entra ID, Okta, Google Workspace। এটা হলো OpenID Connect (OIDC), যেটা OAuth 2 এর ওপর বসে। ল্যাব 15 যেভাবে flow টা চালায়:

1. ইউজার "Sign in with Tidewell" এ ক্লিক করে। তোমার সার্ভার একটা random `state` আর একটা PKCE জোড়া বানায়: একটা গোপন `code_verifier` আর তার SHA 256 `code_challenge`। দুটোই রেখে দেয়, আর challenge আর state দিয়ে ইউজারকে identity provider এর কাছে পাঠায়
2. ইউজার identity provider এর নিজের পেজে sign in করে। তোমার অ্যাপ কখনো তার password দেখে না
3. identity provider browser কে তোমার callback এ ফেরত পাঠায়, একবার ব্যবহারযোগ্য একটা `code` আর একই `state` সহ
4. তোমার সার্ভার চেক করে `state` টা ওর নিজের issue করা কি না (এতে কেউ তোমার ইউজারের ওপর নিজের sign in বসিয়ে দিতে পারে না), তারপর code আর verifier দিয়ে ইউজারের পরিচয়টা নিয়ে নেয়
5. তুমি `email_verified` চেক করো, মিলে যায় এমন সেই ইউজারকে খুঁজে বের করো **যে আগে থেকেই তোমার অ্যাপে আছে**, আর একটা session শুরু করো

PKCE ই একটা চুরি যাওয়া code কে অকেজো বানায়: code যার হাতে, তার verifier ও লাগবে, আর সেটা কখনো তোমার সার্ভার ছেড়ে যায়নি। `test_a_stolen_code_without_the_verifier_is_useless` এটা দেখায়। [RFC 9700](https://datatracker.ietf.org/doc/html/rfc9700), এখনকার OAuth security পরামর্শ, mobile আর single page অ্যাপের মতো public client এর জন্য PKCE বাধ্যতামূলক করে, আর client secret ওয়ালা server side অ্যাপের জন্যও এটা recommend করে।

একজন FDE এর জন্য 5 নম্বর ধাপটাই সবচেয়ে জরুরি: **identity provider প্রমাণ করে কেউ কে। তোমার অ্যাপে সে কী করতে পারবে, সেটা ঠিক করে না।** ল্যাব 15 এমন verified email ফিরিয়ে দেয় যার কোনো account নেই (`test_unknown_or_unverified_emails_get_no_account`)। আসল deployment এ তুমি কাস্টমার এর group গুলোকে তোমার role এর সাথে ম্যাপ করো ("Support Agents" group → agent), আর সেই ম্যাপিং ওদের IT টিমের সাথে লিখিতভাবে ঠিক করে নাও।

বড় কাস্টমারদের কাছে যা সামনে পড়বে:

- পুরনো enterprise এ OIDC এর বদলে **SAML**। একই ধারণা, JSON এর বদলে XML। library বা সার্ভিস ব্যবহার করো, কখনো নিজে হাতে বানাতে যেও না
- **SCIM**, যাতে কাস্টমার এর IT নিজেদের দিক থেকে তোমার অ্যাপে ইউজার যোগ করে আর সরায়। কেউ চলে গেলে সেদিনই তার access চলে যায়। security রিভিউয়াররা এটা নিয়ে প্রশ্ন করে
- **MFA** হলো identity provider এর কাজ, ওদেরটা ব্যবহার করার এটা আরও একটা কারণ

কোন library বা সার্ভিস: Next.js অ্যাপের জন্য [Auth.js](https://authjs.dev) আর [Better Auth](https://www.better-auth.com/docs) open source, আর OIDC, session আর cookie এর খুঁটিনাটি সামলায়। Hosted সার্ভিসগুলোতে (Auth0, Clerk, WorkOS আর অন্যরা) টাকা লাগে আর কয়েক সপ্তাহ বাঁচে, আর WorkOS আর Auth0 বানানোই হয়েছে enterprise SSO আর SCIM ঘিরে। কাস্টমার এর আগে থেকেই identity provider থাকলে প্রশ্ন শুধু এটুকু, তুমি ওটার সাথে কীভাবে জুড়বে। একটা pilot এর জন্য নিজের identity provider বানাতে যেও না।

## CSRF, CORS আর XSS এক টেবিলে

তিনটা acronym যেগুলো সবসময় গুলিয়ে যায়:

| | এটা কী | `labs/web` এ কী এটা থামায় |
|--|--|--|
| **XSS** | কেউ তোমার পেজে নিজের script চালিয়ে ফেলে | React ডিফল্টভাবে text escape করে। model এর output বা ইউজারের লেখা দিয়ে কখনো `dangerouslySetInnerHTML` ব্যবহার কোরো না। token টা httpOnly, তাই কাজ করা একটা XSS ও এটা পড়তে পারে না |
| **CSRF** | অন্য একটা সাইট ইউজারের browser কে দিয়ে তোমার সাইটে একটা request পাঠায়, cookie সহ | cookie তে `SameSite=Lax`। Next.js ও সেই Server Action গুলো ফিরিয়ে দেয় যাদের `Origin` host এর সাথে মেলে না। আমি টেস্ট করেছি: `Origin: https://evil.example` দিয়ে একটা POST বাতিল হয়ে যায় |
| **CORS** | অন্য কোন সাইটের JavaScript তোমার API call করতে পারবে, তার browser এর নিয়ম | কিছুই লাগে না: browser কখনো ল্যাব 15 কে call করে না। তোমার API কে যদি browser থেকে call করতেই হয়, ঠিক ঠিক origin গুলোর তালিকা দাও। credential সহ কখনো `*` না |

XSS এর মধ্যে model এর output এর কথা আলাদা করে বলা দরকার। একটা model কে কথা বলে `<script>` বা একজন attacker এর সাইটের markdown লিংক লেখানো যায় (মডিউল 12, prompt injection)। model এর লেখা text হিসেবে render করো। markdown render করলে এমন renderer ব্যবহার করো যেটা HTML ছেঁটে ফেলে, আর লিংক কোথায় যাচ্ছে চেক করো।

## ল্যাব 15 আর web app, ধাপে ধাপে

1. `python 15_auth.py --offline` চালাও আর output টা উপর থেকে নিচ পর্যন্ত পড়ো। প্রতিটা লাইন উপরের একটা নিয়ম
2. `python -m pytest tests/test_auth.py` চালাও। 47টা টেস্ট, offline। টেস্টের নামগুলো একটা checklist হিসেবে পড়ো
3. ল্যাব 15 চালু করো `--serve-offline` দিয়ে আর web app চালু করো `npm run dev` দিয়ে ([labs/web README](../labs/web/README.md))। চারজন ইউজারের প্রত্যেকে হিসেবে sign in করো আর ওই README এর তালিকাটা চেষ্টা করো
4. web app টা এই ক্রমে পড়ো: `lib/session.ts`, `lib/api.ts`, `app/actions.ts`, `app/tickets/page.tsx`, `app/tickets/[id]/draft-panel.tsx`। সব মিলিয়ে প্রায় 400 লাইন
5. ইচ্ছা করে একটা জিনিস ভাঙো আর দেখো একটা টেস্ট সেটা ধরছে। `visible_ticket` থেকে `can_see` চেকটা মুছে দাও, টেস্টগুলো আবার চালাও, তারপর আবার বসিয়ে দাও

## security রিভিউয়ের auth অংশ

কাস্টমার এর security টিম যখন তাদের questionnaire পাঠায় (মডিউল 23), এই auth প্রশ্নগুলোর উত্তর তোমার এক লাইনে দিতে পারা উচিত, পেছনে কোড সহ:

- [ ] ইউজাররা কীভাবে sign in করে? ওদের identity provider দিয়ে, OIDC বা SAML এর মাধ্যমে, MFA ওদের দিকে
- [ ] ইউজার কীভাবে যোগ হয় আর সরানো হয়? SCIM, বা একজন নির্দিষ্ট admin, আর সরানো কত দ্রুত কার্যকর হয়
- [ ] একজন ইউজার কী দেখতে পারবে, সেটা কী ঠিক করে? ওদের group থেকে ম্যাপ করা role, সাথে object level নিয়ম, লিখিত
- [ ] browser এ token কোথায় রাখা হয়? httpOnly, Secure, SameSite cookie তে। কখনো localStorage এ না
- [ ] session কতক্ষণ চলে, আর একটা শেষ করা যায়? মেয়াদ, আর revocation এর রাস্তা
- [ ] প্রতিটা endpoint কি authenticated? Deny by default, সাথে যে টেস্ট সেটা প্রমাণ করে
- [ ] AI কি এমন ডেটা পড়তে পারে যেটা ইউজার পারে না? না: retrieval আর tool চলে ইউজার হিসেবেই, একই object level চেক সহ
- [ ] secret গুলো কোথায়? একটা secret store এ, rotate করা, কখনো repo তে বা frontend bundle এ না
- [ ] কী log হয়? sign in, ব্যর্থতা আর permission denial, log এ কোনো password বা token ছাড়া

## হাতে কলমে

1. ল্যাব 15 এ একজন `lead` ইউজার যোগ করো, যে দুটো টিম দেখতে পারে। **জমা দেবে:** `can_see` এর বদলটা, তিনটা নতুন টেস্ট (দুটো টিমই দেখে, তৃতীয়টা এখনো দেখে না, দুটোতেই ড্রাফট করতে পারে), আর পুরো suite পাস
2. `labs/web` এ "কোম্পানির account দিয়ে sign in" জুড়ে দাও। একটা বাটন যোগ করো যেটা `/v1/auth/oidc/start` কে call করে, আর একটা `app/auth/callback/route.ts` যেটা `code` আর `state` ল্যাব 15 কে পাঠায় আর cookie সেট করে। identity provider এর পেজের বদলি হিসেবে `FakeIdP.sign_in` ব্যবহার করো। **জমা দেবে:** শুরু থেকে শেষ পর্যন্ত চলা flow টা, সাথে একটা নোট যে আসল Entra ID বা Okta tenant এ কী কী বদলায় (discovery URL, client registration, redirect URI)
3. `lib/api.ts` এ Zod validation যোগ করো, যাতে ল্যাব 15 এর একটা বিকৃত response কোনো component এর ভেতরে কোথাও crash না হয়ে একটা পরিষ্কার error হয়। **জমা দেবে:** schema টা, আর ল্যাব 15 কে দিয়ে `subject` ছাড়া একটা টিকেট ফেরত দেওয়ালে যে error আসে তার একটা স্ক্রিনশট
4. একটা Playwright টেস্ট লেখো (দেখো [Playwright: getting started](https://playwright.dev/docs/intro)): rina হিসেবে sign in করো, `/tickets/T-1003` খোলো, not found পেজ আশা করো। তারপর omar হিসেবে sign in করো আর আশা করো কোনো draft বাটন নেই। **জমা দেবে:** টেস্ট ফাইলটা আর একটা পাস করা run
5. উপরের security রিভিউ checklist টা পূরণ করো এমন একটা আসল বা কাল্পনিক কাস্টমার এর জন্য, যারা Okta ব্যবহার করে আর যাদের তিনটা টিমে 300 জন support agent আছে। **জমা দেবে:** এক পেজ, প্রতিটা লাইনের উত্তর সহ, আর যে অংশগুলোর জন্য ওদের IT টিমকে লাগবে সেগুলো চিহ্ন দেওয়া

## নিজেকে যাচাই করো

1. একজন ডেভেলপার access token রাখে `localStorage` এ, "কারণ CORS নিয়ে cookie টা ঝামেলা করছিল"। ঝুঁকিটা কী, আর তুমি কী পরামর্শ দেবে?
2. তোমার login চলে, role চলে, তবুও একজন pen tester অন্য এক কাস্টমার এর invoice পড়ে ফেলে। সম্ভবত কী বাদ পড়েছে, আর এটা যাতে আবার না হয় তার জন্য কী করবে?
3. অন্য টিমের টিকেটের জন্য ল্যাব 15 কেন 403 না দিয়ে 404 দেয়?
4. কাস্টমার তোমাকে logout বন্ধ করে দিতে বলে, "কারণ JWT তো এমনিতেও revoke করা যায় না"। তোমার উত্তর কী?
5. sponsor চায় verified কোম্পানি email আছে এমন যে কেউ নিজে থেকেই sign in করতে পারুক। এতে সমস্যা কী, আর তুমি কী প্রস্তাব দেবে?
6. তোমার Next.js `proxy.ts` session cookie আছে কি না চেক করে। এক সহকর্মী বলে access control তো এতেই হয়ে গেল। কেন হয়নি?
7. pilot এর জন্য কখন Auth.js বা Better Auth এর বদলে একটা hosted auth সার্ভিস বেছে নেবে?

<details markdown="1">
<summary>উত্তর দেখো</summary>

1. পেজের যেকোনো script `localStorage` পড়তে পারে: একটা XSS বাগ বা একটা খারাপ npm dependency, আর প্রত্যেক ইউজারের token চুরি হয়ে যেতে পারে। token টা একটা httpOnly, Secure, SameSite cookie তে সরাও, আর সম্ভব হলে মাঝখানে একটা backend for frontend বসাও, যাতে browser কখনো সরাসরি API call না করে আর CORS এর সমস্যাটাই না থাকে।
2. object level চেক: কোড id ধরে invoice টা এনেছে, কিন্তু জিজ্ঞেস করেনি ওটা caller এর কি না। এক জায়গায় ঠিক করো (একটাই "এই ইউজার কি এই record দেখতে পারে" function, যেটার ভেতর দিয়ে প্রতিটা read যায়), আর একটা টেস্ট যোগ করো যেটা id নেয় এমন প্রতিটা endpoint এ অন্য কাস্টমার এর id দিয়ে চেষ্টা করে, যাতে পরের endpoint টা এটা এড়িয়ে যেতে না পারে।
3. 403 caller কে বলে দেয় টিকেটটা আছে, তাই সে চেষ্টা করে করে কোন id গুলো আসল তার একটা ম্যাপ বানাতে পারে। 404 "নেই" আর "তোমার না" দুটোর জন্য একই উত্তর দেয়। টেস্টটা চেক করে দুটো রিপ্লাই হুবহু এক কি না।
4. শুধু একটা JWT কে revoke করা যায় না, আর ঠিক এজন্যই ল্যাব 15 এর ভেতরে একটা session id রাখে আর প্রতিটা request এ সেটা চেক করে। logout এ সত্যিই session শেষ হতে হবে, নইলে চুরি যাওয়া বা শেয়ার করা একটা ল্যাপটপ token expire হওয়া পর্যন্ত access রেখে দেয়। logout রাখো, token ছোট রাখো, আর কেউ চলে গেলে তার সব session শেষ করার একটা উপায় রাখো।
5. কেউ কে সেটা প্রমাণ হওয়া মানে অনুমতি না। একটা verified email কোনো contractor এর হতে পারে, অন্য department এর কারো হতে পারে, বা এমন কারো যাকে offboard করে ফেলার কথা ছিল। ইউজারদের আগে থেকে provision করো (pilot এ হাতে, পরে SCIM দিয়ে), identity provider এর group গুলো role এর সাথে ম্যাপ করো, আর তালিকায় নেই এমন যে কাউকে ফিরিয়ে দাও।
6. এটা শুধু চেক করে কোনো একটা cookie আছে কি না। একটা valid token আর একটা expired, revoke করা বা জাল token এর পার্থক্য এটা বুঝতে পারে না, আর ইউজার কোন record দেখতে পারবে সে ব্যাপারে কিছুই বলে না। আসল চেকগুলো (token, role, object) হতে হবে API তে, প্রতিটা call এ। proxy শুধু login পেজে একটা দ্রুত redirect।
7. যখন কাস্টমার এর শিগগিরই enterprise SSO বা SCIM লাগবে, যখন তুমি চলে যাওয়ার পর টিমের কারোরই auth maintain করার কথা না, বা যখন বাঁচানো সপ্তাহগুলোর দাম মাসিক খরচের চেয়ে বেশি। কয়েকজন ইউজার আর কোনো identity provider ছাড়া একটা demo র জন্য একটা library ই যথেষ্ট। যেভাবেই করো, একটা pilot এর জন্য কখনো নিজের identity provider বানাতে যেও না।

</details>

## সত্যি ঘটনা থেকে

- 2019 এ KrebsOnSecurity [রিপোর্ট করেছিল](https://krebsonsecurity.com/2019/05/first-american-financial-corp-leaked-hundreds-of-millions-of-title-insurance-records/) যে First American Financial এর website প্রায় 885 million ডকুমেন্ট খোলা রেখে দিয়েছিল, কিছুতে bank account নম্বর সহ। একটা ডকুমেন্টের লিংক যার কাছে ছিল, সে URL এর একটা অঙ্ক বদলে অন্যগুলো পড়তে পারত, আর কোনো sign in লাগত না। এটা একটা বাদ পড়া object level চেক, ঠিক যেটা আটকানোর জন্য `can_see` আছে
- একটা কোম্পানির AI কাস্টমারদের যা বলে তার দায় কোম্পানির, এর মধ্যে AI এমন কিছু দেখতে পেলে যেটা ইউজারের দেখার কথা না, সেটাও পড়ে। দেখো [Real world #6](../REAL-WORLD.md#6-air-canada-pays-for-its-chatbot)
- একটা agent কে কাজের দরকারের চেয়ে বেশি access দিলে শেষটা খারাপ হয়। ইউজারদের বেলাতেও একই least privilege ধারণা খাটে। দেখো [Real world #9](../REAL-WORLD.md#9-a-coding-agent-deletes-production)

## কখন বুঝবে শেষ

- [ ] ল্যাব 15 আর ওর web app চালিয়েছ, চারজন ইউজারের প্রত্যেকে হিসেবে sign in করেছ, আর এই মডিউলের প্রতিটা নিয়ম ঘটতে দেখেছ
- [ ] authentication, authorisation আর object level চেক বোঝাতে পারো, প্রতিটার ফেল করার একটা উদাহরণ সহ
- [ ] browser এ একটা token কোথায় থাকা উচিত আর কেন, না দেখেই বলতে পারো
- [ ] ল্যাব 15 বা web app এ টেস্ট সহ একটা ফিচার যোগ করেছ, আর deny by default টেস্ট এখনো পাস করে
- [ ] security রিভিউয়ের auth অংশের উত্তর প্রতি প্রশ্নে এক লাইনে দিতে পারো
