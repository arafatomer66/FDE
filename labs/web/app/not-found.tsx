import Link from "next/link";

export default function NotFound() {
  return (
    <main className="mx-auto max-w-sm px-4 py-24 text-center">
      <h1 className="text-lg font-semibold">Not found</h1>
      <p className="mt-2 text-sm text-slate-500">That page or ticket doesn&apos;t exist, or isn&apos;t yours to see.</p>
      <Link href="/tickets" className="mt-4 inline-block text-sm underline">
        Back to tickets
      </Link>
    </main>
  );
}
