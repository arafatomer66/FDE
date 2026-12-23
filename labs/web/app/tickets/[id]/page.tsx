import Link from "next/link";
import { notFound } from "next/navigation";
import { Header } from "@/components/header";
import { Card, CardTitle } from "@/components/ui/card";
import { api, ApiError, type Ticket, type User } from "@/lib/api";
import { DraftPanel } from "./draft-panel";

export default async function TicketPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const user = await api<User>("/v1/me");
  let ticket: Ticket;
  try {
    ticket = await api<Ticket>(`/v1/tickets/${encodeURIComponent(id)}`);
  } catch (e) {
    // Lab 15 answers 404 for "missing" and for "another team's ticket". So do we.
    if (e instanceof ApiError && e.status === 404) notFound();
    throw e;
  }
  return (
    <>
      <Header user={user} />
      <main className="mx-auto max-w-3xl space-y-4 px-4 py-6">
        <Link href="/tickets" className="text-sm text-slate-500 hover:underline">
          ← All tickets
        </Link>
        <Card>
          <div className="flex items-baseline justify-between">
            <CardTitle>{ticket.subject}</CardTitle>
            <span className="text-xs text-slate-500">{ticket.id}</span>
          </div>
          <p className="mt-1 text-sm text-slate-500">From {ticket.customer}</p>
          <p className="mt-4 whitespace-pre-wrap">{ticket.text}</p>
        </Card>
        {/* Hiding the button is for the user's sake, not security: lab 15 refuses a viewer either way. */}
        {user.role === "viewer" ? (
          <p className="text-sm text-slate-500">Your role can read tickets but not draft replies.</p>
        ) : (
          <DraftPanel ticketId={ticket.id} />
        )}
      </main>
    </>
  );
}
