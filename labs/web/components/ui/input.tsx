import * as React from "react";
import { cn } from "@/lib/utils";

export function Input({ className, ...props }: React.InputHTMLAttributes<HTMLInputElement>) {
  return (
    <input
      className={cn(
        "h-9 w-full rounded-md border border-slate-300 bg-white px-3 text-sm",
        "focus-visible:outline-2 focus-visible:outline-offset-1 focus-visible:outline-slate-900",
        className,
      )}
      {...props}
    />
  );
}
