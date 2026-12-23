import Link from "next/link";
import { Header } from "@/components/header";
import { Card } from "@/components/ui/card";
import { api, type Ticket, type User } from "@/lib/api";

// A Server Component: it runs on the server, calls the API with the user's token and sends
// finished HTML. The token and the API URL never reach the browser.
export default async function TicketsPage() {
  const [user, tickets] = await Promise.all([api<User>("/v1/me"), api<Ticket[]>("/v1/tickets")]);
  return (
    <>
      <Header user={user} />
      <main className="mx-auto max-w-3xl space-y-3 px-4 py-6">
        <h1 className="text-lg font-semibold">
          {user.role === "admin" ? "All tickets" : `Tickets for the ${user.team} team`}
        </h1>
        {tickets.length === 0 && <p className="text-sm text-slate-500">No tickets you can see.</p>}
        {tickets.map((t) => (
          <Link key={t.id} href={`/tickets/${t.id}`} className="block">
            <Card className="transition-colors hover:border-slate-400">
              <div className="flex items-baseline justify-between">
                <span className="font-medium">{t.subject}</span>
                <span className="text-xs text-slate-500">{t.id}</span>
              </div>
              <p className="mt-1 text-sm text-slate-600">{t.customer}</p>
            </Card>
          </Link>
        ))}
      </main>
    </>
  );
}
