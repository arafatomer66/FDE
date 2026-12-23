import { NextResponse, type NextRequest } from "next/server";
import { SESSION_COOKIE } from "@/lib/session-name";

// Next.js 16 renamed middleware.ts to proxy.ts. This runs before a page renders.
// It is an optimistic check only: "no cookie at all, go and log in". It can't tell a valid
// token from an expired one, and it doesn't need to. The real check is lab 15, on every
// API call. Never let a check like this be the only thing between a user and data.
export function proxy(request: NextRequest) {
  if (!request.cookies.has(SESSION_COOKIE)) {
    return NextResponse.redirect(new URL("/login", request.url));
  }
  return NextResponse.next();
}

export const config = { matcher: ["/tickets/:path*"] };
