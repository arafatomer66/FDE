import { clsx, type ClassValue } from "clsx";
import { twMerge } from "tailwind-merge";

// The helper shadcn/ui puts in every project: join class names, and let a later
// Tailwind class win over an earlier one (so className="px-8" overrides the default px-4).
export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
