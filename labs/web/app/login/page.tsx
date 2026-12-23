import { Card, CardTitle } from "@/components/ui/card";
import { LoginForm } from "./login-form";

export default function LoginPage() {
  return (
    <main className="mx-auto flex min-h-screen max-w-sm flex-col justify-center px-4">
      <Card>
        <CardTitle>Sign in</CardTitle>
        <p className="mt-1 mb-4 text-sm text-slate-500">Tidewell Freight support drafts</p>
        <LoginForm />
      </Card>
      <p className="mt-4 text-xs text-slate-500">
        Lab users: rina (agent, parcels), karim (agent, freight), omar (viewer), tania (admin). Passwords are in
        labs/15_auth.py.
      </p>
    </main>
  );
}
