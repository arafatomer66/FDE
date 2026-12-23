"use client";

import { useActionState } from "react";
import { login } from "@/app/actions";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";

export function LoginForm() {
  // state: what the server action returned last time. pending: true while it runs.
  const [state, action, pending] = useActionState(login, undefined);
  return (
    <form action={action} className="space-y-3">
      <label className="block text-sm font-medium">
        Username
        <Input name="username" autoComplete="username" required className="mt-1" />
      </label>
      <label className="block text-sm font-medium">
        Password
        <Input name="password" type="password" autoComplete="current-password" required className="mt-1" />
      </label>
      {state?.error && (
        <p role="alert" className="text-sm text-red-700">
          {state.error}
        </p>
      )}
      <Button type="submit" disabled={pending} className="w-full">
        {pending ? "Signing in…" : "Sign in"}
      </Button>
    </form>
  );
}
