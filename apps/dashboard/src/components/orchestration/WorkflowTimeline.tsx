"use client";

import {
  Bar,
  BarChart,
  CartesianGrid,
  Cell,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

import { cn } from "@/lib/utils";

export type TimelineItem = {
  name: string;
  progress: number; // 0..100
  executionId: string;
  state:
    | "PLANNED"
    | "READY"
    | "IN_PROGRESS"
    | "VALIDATING"
    | "FAILED"
    | "BLOCKED"
    | "COMPLETE"
    | "AUDIT_REQUIRED"
    | "PAUSED";
};

function barColor(state: TimelineItem["state"]) {
  switch (state) {
    case "COMPLETE":
      return "#10b981"; // emerald-500
    case "IN_PROGRESS":
      return "#3b82f6"; // blue-500
    case "VALIDATING":
      return "#8b5cf6"; // violet-500
    case "FAILED":
      return "#f43f5e"; // rose-500
    case "BLOCKED":
      return "#f97316"; // orange-500
    case "AUDIT_REQUIRED":
      return "#eab308"; // yellow-500
    case "PAUSED":
      return "#f59e0b"; // amber-500
    case "READY":
      return "#06b6d4"; // cyan-500
    case "PLANNED":
    default:
      return "#a1a1aa"; // zinc-400
  }
}

export function WorkflowTimeline({
  items,
  className,
  title = "Workflow timeline",
}: {
  items: TimelineItem[];
  className?: string;
  title?: string;
}) {
  return (
    <div
      className={cn(
        "rounded-xl border bg-white p-4 shadow-sm dark:bg-zinc-950",
        className,
      )}
    >
      <div className="mb-3 flex items-baseline justify-between">
        <div className="font-medium">{title}</div>
        <div className="text-xs text-zinc-500">mock timeline</div>
      </div>

      <div className="h-[260px] w-full">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart
            data={items}
            layout="vertical"
            margin={{ top: 8, right: 16, bottom: 8, left: 80 }}
          >
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis type="number" domain={[0, 100]} tickFormatter={(v) => `${v}%`} />
            <YAxis type="category" dataKey="name" width={80} />
            <Tooltip
              formatter={(value, _name, props) => {
                const state = (props?.payload as TimelineItem | undefined)?.state;
                const exec = (props?.payload as TimelineItem | undefined)?.executionId;
                return [
                  `${value}% (${state ?? "unknown"})${exec ? ` · ${exec}` : ""}`,
                  "progress",
                ];
              }}
            />
            <Bar
              dataKey="progress"
              isAnimationActive={false}
              radius={[6, 6, 6, 6]}
            >
              {items.map((it, idx) => (
                // eslint-disable-next-line react/no-array-index-key
                <Cell key={idx} fill={barColor(it.state)} />
              ))}
            </Bar>
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}

