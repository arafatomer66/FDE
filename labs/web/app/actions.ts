"use server";

import { redirect } from "next/navigation";
import { api, ApiError, type Draft, type Login } from "@/lib/api";
import { clearSession, setSession } from "@/lib/session";

// Server Actions run on the server. Next.js only accepts them from pages it served, checking
// the Origin header, which is its built in CSRF protection. They are still public endpoints:
// validate every input as if anyone could call them, because anyone can.

export type LoginState = { error?: string } | undefined;

export async function login(_prev: LoginState, form: FormData): Promise<LoginState> {
  const username = String(form.get("username") ?? "").trim();
  const password = String(form.get("password") ?? "");
  if (!username || !password) return { error: "Enter your username and password" };
  try {
    const res = await api<Login>("/v1/auth/login", { method: "POST", body: JSON.stringify({ username, password }) });
    await setSession(res.access_token, res.expires_in);
  } catch (e) {
    if (e instanceof ApiError) return { error: e.message };
    throw e;
  }
  redirect("/tickets"); // outside the try: redirect() throws on purpose
}

export async function logout() {
  try {
    await api("/v1/auth/logout", { method: "POST" }); // kill the session on the server too, not only the cookie
  } catch {
    // Already signed out or the API is down. Clear the cookie either way.
  }
  await clearSession();
  redirect("/login");
}

export type DraftState = { draft?: Draft; error?: string } | undefined;

export async function draftReply(_prev: DraftState, form: FormData): Promise<DraftState> {
  // The id comes from the browser, so treat it as untrusted: check its shape here, and lab 15
  // checks that this user may see this ticket. Changing it in devtools gets a 404, nothing more.
  const ticketId = String(form.get("ticketId") ?? "");
  if (!/^[A-Za-z0-9-]{1,64}$/.test(ticketId)) return { error: "Bad ticket id" };
  try {
    const draft = await api<Draft>(`/v1/tickets/${encodeURIComponent(ticketId)}/draft`, { method: "POST" });
    return { draft };
  } catch (e) {
    if (!(e instanceof ApiError)) throw e; // lets redirect() through
    if (e.status === 403) return { error: "Your role can read tickets but not draft replies" };
    if (e.status === 422 || e.status === 502) return { error: `No draft this time. ${e.message}` };
    return { error: e.message };
  }
}
