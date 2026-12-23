import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // The browser only ever talks to this app. The API URL stays on the server.
  poweredByHeader: false,
};

export default nextConfig;
