"use client";

import * as React from "react";
import ReactFlow, {
  Background,
  Controls,
  type Edge,
  type Node,
} from "reactflow";

import "reactflow/dist/style.css";

import { cn } from "@/lib/utils";

export type DependencyNodeType = "plugin" | "contract" | "module";
export type DependencyRelType = "depends_on" | "implements" | "modifies";

export type DependencyNode = {
  id: string;
  node_type: DependencyNodeType;
  label: string;
};

export type DependencyEdge = {
  id: string;
  from_node_id: string;
  to_node_id: string;
  relationship_type: DependencyRelType;
};

function nodeColor(t: DependencyNodeType) {
  switch (t) {
    case "plugin":
      return "#3b82f6";
    case "contract":
      return "#8b5cf6";
    case "module":
    default:
      return "#10b981";
  }
}

function edgeColor(t: DependencyRelType) {
  switch (t) {
    case "implements":
      return "#8b5cf6";
    case "modifies":
      return "#f59e0b";
    case "depends_on":
    default:
      return "#a1a1aa";
  }
}

export function DependencyMap({
  title = "Dependency Map",
  nodes,
  edges,
  className,
}: {
  title?: string;
  nodes: DependencyNode[];
  edges: DependencyEdge[];
  className?: string;
}) {
  const rf = React.useMemo(() => {
    // Deterministic simple layout by node_type buckets.
    const buckets: Record<DependencyNodeType, DependencyNode[]> = {
      plugin: [],
      contract: [],
      module: [],
    };
    for (const n of nodes) buckets[n.node_type].push(n);
    for (const k of Object.keys(buckets) as DependencyNodeType[]) {
      buckets[k] = [...buckets[k]].sort((a, b) =>
        (a.label + a.id).localeCompare(b.label + b.id),
      );
    }

    const order: DependencyNodeType[] = ["plugin", "contract", "module"];
    const rfNodes: Node[] = [];
    order.forEach((t, col) => {
      buckets[t].forEach((n, row) => {
        rfNodes.push({
          id: n.id,
          data: { label: `${n.label} (${n.node_type})` },
          position: { x: col * 320, y: row * 110 },
          style: {
            border: `1px solid ${nodeColor(n.node_type)}`,
            borderRadius: 10,
            padding: 10,
            width: 280,
          },
        });
      });
    });

    const rfEdges: Edge[] = edges.map((e) => ({
      id: e.id,
      source: e.from_node_id,
      target: e.to_node_id,
      animated: false,
      label: e.relationship_type,
      style: { stroke: edgeColor(e.relationship_type) },
      labelStyle: { fill: "#71717a", fontSize: 11 },
    }));

    return { nodes: rfNodes, edges: rfEdges };
  }, [nodes, edges]);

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
      <div className="h-[520px] w-full overflow-hidden rounded-lg border">
        <ReactFlow nodes={rf.nodes} edges={rf.edges} fitView>
          <Background />
          <Controls />
        </ReactFlow>
      </div>
    </div>
  );
}

