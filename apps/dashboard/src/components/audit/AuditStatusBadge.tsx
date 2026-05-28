import { cn } from "@/lib/utils";

export type AuditStatus = "PASSED" | "FAILED" | "AUDIT_REQUIRED" | "PENDING";

function badgeStyle(status: AuditStatus) {
  switch (status) {
    case "PASSED":
      return "border-emerald-200 bg-emerald-50 text-emerald-800 dark:border-emerald-900 dark:bg-emerald-950 dark:text-emerald-200";
    case "FAILED":
      return "border-rose-200 bg-rose-50 text-rose-800 dark:border-rose-900 dark:bg-rose-950 dark:text-rose-200";
    case "AUDIT_REQUIRED":
      return "border-amber-200 bg-amber-50 text-amber-900 dark:border-amber-900 dark:bg-amber-950 dark:text-amber-200";
    case "PENDING":
    default:
      return "border-zinc-200 bg-zinc-50 text-zinc-800 dark:border-zinc-800 dark:bg-zinc-900 dark:text-zinc-200";
  }
}

export function AuditStatusBadge({
  status,
  className,
}: {
  status: AuditStatus;
  className?: string;
}) {
  return (
    <span
      className={cn(
        "inline-flex items-center rounded-full border px-2 py-0.5 text-xs font-medium",
        badgeStyle(status),
        className,
      )}
    >
      {status}
    </span>
  );
}

