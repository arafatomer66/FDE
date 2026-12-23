import "server-only";
import { redirect } from "next/navigation";
import { getToken } from "./session";

// Server side only. The browser never sees this URL or the token: it talks to Next.js,
// and Next.js talks to the API. People call this a backend for frontend (BFF).
const API_URL = process.env.API_URL ?? "http://127.0.0.1:8000";

export type User = { username: string; name: string; role: "viewer" | "agent" | "lead" | "admin"; team: string };
export type Ticket = { id: string; team: string; customer: string; subject: string; text: string };
export type Draft = { ticket_id: string; draft: string; model: string; stop_reason: string; cost_usd: number };
export type Login = { access_token: string; token_type: string; expires_in: number; user: User };

export class ApiError extends Error {
  constructor(
    public status: number,
    message: string,
  ) {
    super(message);
  }
}

export async function api<T>(path: string, init: RequestInit = {}): Promise<T> {
  const token = await getToken();
  let res: Response;
  try {
    res = await fetch(`${API_URL}${path}`, {
      ...init,
      cache: "no-store", // per user data: never cache it across users
      headers: {
        "content-type": "application/json",
        ...(token ? { authorization: `Bearer ${token}` } : {}),
        ...init.headers,
      },
    });
  } catch {
    throw new ApiError(503, "Can't reach the draft service. Is lab 15 running?");
  }
  // Not signed in, or the token expired or was revoked: back to the login page.
  // redirect() works by throwing, so callers must not swallow it in a catch all.
  if (res.status === 401 && path !== "/v1/auth/login") redirect("/login");
  if (!res.ok) {
    const body = (await res.json().catch(() => ({}))) as { detail?: unknown };
    throw new ApiError(res.status, typeof body.detail === "string" ? body.detail : `Request failed (${res.status})`);
  }
  return (await res.json()) as T;
}
