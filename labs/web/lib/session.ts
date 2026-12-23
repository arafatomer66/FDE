import "server-only";
import { cookies } from "next/headers";
import { SESSION_COOKIE } from "./session-name";

// The token from lab 15 lives in a cookie the browser's JavaScript can't read (httpOnly).
// If a script injected into the page can't read it, it can't steal it. That is the whole
// reason not to keep tokens in localStorage.

export async function setSession(token: string, maxAgeSeconds: number) {
  const store = await cookies();
  store.set(SESSION_COOKIE, token, {
    httpOnly: true, // not readable from document.cookie
    secure: process.env.NODE_ENV === "production", // https only once deployed. Local dev is plain http
    sameSite: "lax", // not sent on cross site POSTs, which blocks the classic CSRF form
    path: "/",
    maxAge: maxAgeSeconds, // match the token's own lifetime, so a dead token doesn't linger
  });
}

export async function getToken(): Promise<string | undefined> {
  return (await cookies()).get(SESSION_COOKIE)?.value;
}

export async function clearSession() {
  (await cookies()).delete(SESSION_COOKIE);
}
