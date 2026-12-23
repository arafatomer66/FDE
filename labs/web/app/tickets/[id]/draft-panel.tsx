"use client";

import { useActionState } from "react";
import { draftReply, type DraftState } from "@/app/actions";
import { Button } from "@/components/ui/button";
import { Card, CardTitle } from "@/components/ui/card";

export function DraftPanel({ ticketId }: { ticketId: string }) {
  // The browser sends only the ticket id, never the ticket text. The text comes from the
  // server's own copy, so nobody can draft against words they made up.
  const [state, action, pending] = useActionState<DraftState, FormData>(draftReply, undefined);
  return (
    <Card>
      <div className="flex items-center justify-between">
        <CardTitle>Reply draft</CardTitle>
        <form action={action}>
          <input type="hidden" name="ticketId" value={ticketId} />
          <Button type="submit" disabled={pending}>
            {pending ? "Drafting…" : state?.draft ? "Draft again" : "Draft a reply"}
          </Button>
        </form>
      </div>
      {state?.error && (
        <p role="alert" className="mt-3 text-sm text-red-700">
          {state.error}
        </p>
      )}
      {state?.draft && (
        <>
          {/* key: a new draft resets the box instead of keeping the agent's old edits */}
          <textarea
            key={state.draft.draft}
            defaultValue={state.draft.draft}
            rows={6}
            aria-label="Reply draft, edit before sending"
            className="mt-3 w-full rounded-md border border-slate-300 p-3 text-sm"
          />
          <p className="mt-2 text-xs text-slate-500">
            A draft, not a reply. You edit it and send it from the helpdesk. Cost ${state.draft.cost_usd.toFixed(4)} ·{" "}
            {state.draft.model}
          </p>
        </>
      )}
    </Card>
  );
}
