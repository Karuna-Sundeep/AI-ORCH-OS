import { ShieldCheck, TriangleAlert, Workflow } from "lucide-react";

export default function Home() {
  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-semibold tracking-tight">System Overview</h1>
          <p className="text-sm text-zinc-600 dark:text-zinc-400">
            High-level operational status for deterministic orchestration.
          </p>
        </div>
      </div>

      <div className="grid gap-4 md:grid-cols-3">
        <div className="rounded-xl border bg-white p-5 shadow-sm dark:bg-zinc-950">
          <div className="flex items-center justify-between">
            <div className="text-sm text-zinc-600 dark:text-zinc-400">
              Active workflows
            </div>
            <Workflow className="size-4 text-zinc-500" />
          </div>
          <div className="mt-2 text-3xl font-semibold">0</div>
          <div className="mt-1 text-xs text-zinc-500">
            Placeholder until API wiring.
          </div>
        </div>

        <div className="rounded-xl border bg-white p-5 shadow-sm dark:bg-zinc-950">
          <div className="flex items-center justify-between">
            <div className="text-sm text-zinc-600 dark:text-zinc-400">
              Recent audit warnings
            </div>
            <TriangleAlert className="size-4 text-zinc-500" />
          </div>
          <div className="mt-2 text-3xl font-semibold">0</div>
          <div className="mt-1 text-xs text-zinc-500">
            Placeholder until audit engine feed.
          </div>
        </div>

        <div className="rounded-xl border bg-white p-5 shadow-sm dark:bg-zinc-950">
          <div className="flex items-center justify-between">
            <div className="text-sm text-zinc-600 dark:text-zinc-400">
              System health
            </div>
            <ShieldCheck className="size-4 text-zinc-500" />
          </div>
          <div className="mt-2 text-3xl font-semibold">Healthy</div>
          <div className="mt-1 text-xs text-zinc-500">
            Derived from governance + audit status later.
          </div>
        </div>
      </div>
    </div>
  );
}
