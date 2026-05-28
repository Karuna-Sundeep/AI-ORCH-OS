"use client";

import * as React from "react";
import ReactFlow, {
  Background,
  Controls,
  MiniMap,
  type Edge,
  type Node,
} from "reactflow";

import "reactflow/dist/style.css";

import { cn } from "@/lib/utils";

export type WorkflowGraphNode = {
  id: string;
  label: string;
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

export type WorkflowGraphEdge = {
  id: string;
  source: string;
  target: string;
};

function stateColor(state: WorkflowGraphNode["state"]) {
  switch (state) {
    case "COMPLETE":
      return "#10b981";
    case "IN_PROGRESS":
      return "#3b82f6";
    case "VALIDATING":
      return "#8b5cf6";
    case "FAILED":
      return "#f43f5e";
    case "BLOCKED":
      return "#f97316";
    case "AUDIT_REQUIRED":
      return "#eab308";
    case "PAUSED":
      return "#f59e0b";
    case "READY":
      return "#06b6d4";
    case "PLANNED":
    default:
      return "#a1a1aa";
  }
}

function layoutDag(nodes: WorkflowGraphNode[], edges: WorkflowGraphEdge[]) {
  // Deterministic, lightweight layout: layers by incoming edge depth.
  const incoming: Record<string, number> = {};
  const parents: Record<string, string[]> = {};
  for (const n of nodes) {
    incoming[n.id] = 0;
    parents[n.id] = [];
  }
  for (const e of edges) {
    incoming[e.target] = (incoming[e.target] ?? 0) + 1;
    parents[e.target] = [...(parents[e.target] ?? []), e.source];
  }

  const depthMemo: Record<string, number> = {};
  const depth = (id: string): number => {
    if (depthMemo[id] !== undefined) return depthMemo[id]!;
    const ps = parents[id] ?? [];
    if (ps.length === 0) {
      depthMemo[id] = 0;
      return 0;
    }
    const d = Math.max(...ps.map(depth)) + 1;
    depthMemo[id] = d;
    return d;
  };

  const layers = new Map<number, WorkflowGraphNode[]>();
  for (const n of nodes) {
    const d = depth(n.id);
    const arr = layers.get(d) ?? [];
    layers.set(d, [...arr, n]);
  }

  // Stable ordering within a layer by label then id.
  for (const [d, arr] of layers.entries()) {
    layers.set(
      d,
      [...arr].sort((a, b) => (a.label + a.id).localeCompare(b.label + b.id)),
    );
  }

  const positioned: Node[] = [];
  const layerKeys = [...layers.keys()].sort((a, b) => a - b);
  for (const d of layerKeys) {
    const arr = layers.get(d)!;
    arr.forEach((n, idx) => {
      positioned.push({
        id: n.id,
        data: { label: n.label },
        position: { x: idx * 240, y: d * 120 },
        style: {
          border: `1px solid ${stateColor(n.state)}`,
          background: "var(--rf-node-bg, #ffffff)",
          borderRadius: 10,
          padding: 10,
          width: 220,
        },
      });
    });
  }

  const wired: Edge[] = edges.map((e) => ({
    id: e.id,
    source: e.source,
    target: e.target,
    animated: false,
    style: { stroke: "#a1a1aa" },
  }));

  return { nodes: positioned, edges: wired };
}

export function WorkflowGraph({
  title = "Workflow DAG",
  nodes,
  edges,
  className,
}: {
  title?: string;
  nodes: WorkflowGraphNode[];
  edges: WorkflowGraphEdge[];
  className?: string;
}) {
  const { nodes: rfNodes, edges: rfEdges } = React.useMemo(
    () => layoutDag(nodes, edges),
    [nodes, edges],
  );

  return (
    <div
      className={cn(
        "rounded-xl border bg-white p-4 shadow-sm dark:bg-zinc-950",
        className,
      )}
    >
      <div className="mb-3 flex items-baseline justify-between">
        <div className="font-medium">{title}</div>
        <div className="text-xs text-zinc-500">static render</div>
      </div>
      <div className="h-[480px] w-full overflow-hidden rounded-lg border">
        <ReactFlow nodes={rfNodes} edges={rfEdges} fitView>
          <Background />
          <MiniMap />
          <Controls />
        </ReactFlow>
      </div>
    </div>
  );
}

