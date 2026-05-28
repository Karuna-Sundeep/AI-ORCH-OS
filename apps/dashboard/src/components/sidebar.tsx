import Link from "next/link";

import {
  Activity,
  FileSearch,
  Gavel,
  LayoutDashboard,
  ScrollText,
} from "lucide-react";

import { cn } from "@/lib/utils";

const NAV_ITEMS = [
  { href: "/", label: "System Overview", icon: LayoutDashboard },
  { href: "/orchestration", label: "Orchestration", icon: Activity },
  { href: "/audits", label: "Audits", icon: FileSearch },
  { href: "/governance", label: "Governance", icon: Gavel },
  { href: "/system-logs", label: "System Logs", icon: ScrollText },
] as const;

export function Sidebar({ className }: { className?: string }) {
  return (
    <aside
      className={cn(
        "hidden md:flex md:w-64 md:flex-col md:border-r md:bg-white md:dark:bg-zinc-950",
        className,
      )}
    >
      <div className="flex h-14 items-center gap-2 border-b px-4">
        <div className="size-8 rounded-md bg-zinc-900 dark:bg-zinc-50" />
        <div className="font-semibold">Control Tower</div>
      </div>

      <nav className="flex-1 p-2">
        <ul className="space-y-1">
          {NAV_ITEMS.map((item) => {
            const Icon = item.icon;
            return (
              <li key={item.href}>
                <Link
                  href={item.href}
                  className="flex items-center gap-2 rounded-md px-3 py-2 text-sm text-zinc-700 hover:bg-zinc-100 hover:text-zinc-950 dark:text-zinc-300 dark:hover:bg-zinc-900 dark:hover:text-zinc-50"
                >
                  <Icon className="size-4" />
                  <span>{item.label}</span>
                </Link>
              </li>
            );
          })}
        </ul>
      </nav>
    </aside>
  );
}

