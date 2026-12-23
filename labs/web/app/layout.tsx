import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Tidewell Freight drafts",
  description: "Lab 15 front end: support reply drafts behind a login",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen">{children}</body>
    </html>
  );
}
