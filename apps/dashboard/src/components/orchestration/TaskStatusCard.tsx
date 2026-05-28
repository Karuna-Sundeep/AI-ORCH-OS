import { cn } from "@/lib/utils";
import { MoreHorizontal } from "lucide-react";

import { Button } from "@/components/ui/button";
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from "@/components/ui/dropdown-menu";

import { OrchestrationControls } from "./OrchestrationControls";

export type OrchestrationTaskState =
  | "PLANNED"
  | "READY"
  | "IN_PROGRESS"
  | "VALIDATING"
  | "FAILED"
  | "BLOCKED"
  | "COMPLETE"
  | "AUDIT_REQUIRED"
  | "PAUSED";

function stateColor(state: OrchestrationTaskState) {
  switch (state) {
    case "COMPLETE":
      return "bg-emerald-500";
    case "IN_PROGRESS":
      return "bg-blue-500";
    case "VALIDATING":
      return "bg-violet-500";
    case "READY":
      return "bg-cyan-500";
    case "PLANNED":
      return "bg-zinc-400";
    case "PAUSED":
      return "bg-amber-500";
    case "BLOCKED":
      return "bg-orange-500";
    case "AUDIT_REQUIRED":
      return "bg-yellow-500";
    case "FAILED":
      return "bg-rose-500";
    default:
      return "bg-zinc-400";
  }
}

export function TaskStatusCard(props: {
  title: string;
  state: OrchestrationTaskState;
  executionId: string;
  className?: string;
  onAfterAction?: () => void;
}) {
  const actionable =
    props.state === "IN_PROGRESS" || props.state === "PAUSED" || props.state === "FAILED" || props.state === "READY" || props.state === "PLANNED";

  return (
    <div
      className={cn(
        "rounded-xl border bg-white p-4 shadow-sm dark:bg-zinc-950",
        props.className,
      )}
    >
      <div className="flex items-start justify-between gap-3">
        <div className="min-w-0">
          <div className="truncate font-medium">{props.title}</div>
          <div className="mt-1 truncate text-xs text-zinc-500">
            execution_id: <span className="font-mono">{props.executionId}</span>
          </div>
        </div>

        <div className="flex items-center gap-2">
          <span className={cn("size-2.5 rounded-full", stateColor(props.state))} />
          <span className="text-xs font-medium text-zinc-700 dark:text-zinc-300">
            {props.state}
          </span>

          {actionable ? (
            <DropdownMenu>
              <DropdownMenuTrigger asChild>
                <Button variant="ghost" size="icon" className="h-8 w-8">
                  <MoreHorizontal className="size-4" />
                </Button>
              </DropdownMenuTrigger>
              <DropdownMenuContent align="end" className="w-56">
                <DropdownMenuLabel>Controls</DropdownMenuLabel>
                <DropdownMenuSeparator />
                <div className="p-2">
                  <OrchestrationControls
                    executionId={props.executionId}
                    state={props.state}
                    onAfterAction={props.onAfterAction}
                    variant="inline"
                  />
                </div>
              </DropdownMenuContent>
            </DropdownMenu>
          ) : null}
        </div>
      </div>
    </div>
  );
}

