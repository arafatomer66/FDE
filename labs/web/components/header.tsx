import Link from "next/link";
import { logout } from "@/app/actions";
import { Button } from "@/components/ui/button";
import type { User } from "@/lib/api";

export function Header({ user }: { user: User }) {
  return (
    <header className="border-b border-slate-200 bg-white">
      <div className="mx-auto flex max-w-3xl items-center justify-between px-4 py-3">
        <Link href="/tickets" className="font-semibold">
          Tidewell drafts
        </Link>
        <div className="flex items-center gap-3 text-sm">
          <span className="text-slate-600">
            {user.name} · {user.role} · {user.team}
          </span>
          <form action={logout}>
            <Button variant="outline" type="submit">
              Sign out
            </Button>
          </form>
        </div>
      </div>
    </header>
  );
}
