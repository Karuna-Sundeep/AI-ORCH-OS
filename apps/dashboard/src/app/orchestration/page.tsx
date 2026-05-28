"use client";

import { RefreshCcw } from "lucide-react";

import { AuditStatusBadge } from "@/components/audit/AuditStatusBadge";
import { DependencyMap } from "@/components/orchestration/DependencyMap";
import { TaskStatusCard } from "@/components/orchestration/TaskStatusCard";
import { WorkflowGraph } from "@/components/orchestration/WorkflowGraph";
import { WorkflowTimeline } from "@/components/orchestration/WorkflowTimeline";
import { Button } from "@/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { useOrchestrationData } from "@/hooks/useOrchestrationData";

export default function OrchestrationPage() {
  const { data, loading, error, refresh } = useOrchestrationData({ pollMs: 15_000 });

  const execIds = data.recent_task_executions.slice(0, 6).map((t) => t.execution_id);
  const graph = {
    nodes: data.recent_task_executions.slice(0, 6).map((t) => ({
      id: t.execution_id,
      label: t.task_name,
      state: t.state,
    })),
    edges: [
      // Deterministic mock lineage (only if ids exist)
      execIds[0] && execIds[1] ? { id: "e1", source: execIds[0], target: execIds[1] } : null,
      execIds[1] && execIds[2] ? { id: "e2", source: execIds[1], target: execIds[2] } : null,
      execIds[1] && execIds[3] ? { id: "e3", source: execIds[1], target: execIds[3] } : null,
    ].filter(Boolean) as Array<{ id: string; source: string; target: string }>,
  };

  const dep = {
    nodes: [
      { id: "plugin:plugin-sdk", node_type: "plugin" as const, label: "plugin-sdk" },
      { id: "contract:orchestrator-api", node_type: "contract" as const, label: "orchestrator-api" },
      { id: "module:workflow-kernel", node_type: "module" as const, label: "workflow-kernel" },
      { id: "module:context-engine", node_type: "module" as const, label: "context-engine" },
    ],
    edges: [
      { id: "d1", from_node_id: "module:context-engine", to_node_id: "contract:orchestrator-api", relationship_type: "depends_on" as const },
      { id: "d2", from_node_id: "plugin:plugin-sdk", to_node_id: "contract:orchestrator-api", relationship_type: "implements" as const },
      { id: "d3", from_node_id: "module:workflow-kernel", to_node_id: "module:context-engine", relationship_type: "depends_on" as const },
    ],
  };

  return (
    <div className="space-y-6">
      <div className="flex items-start justify-between gap-4">
        <div className="space-y-1">
      <h1 className="text-2xl font-semibold tracking-tight">Orchestration</h1>
      <p className="text-sm text-zinc-600 dark:text-zinc-400">
            Active workflows, task execution states, and a basic timeline view.
      </p>
          {error ? (
            <p className="text-xs text-rose-600 dark:text-rose-300">
              Using mock data (API not available): {error}
            </p>
          ) : null}
        </div>

        <Button
          variant="outline"
          onClick={() => refresh()}
          disabled={loading}
          className="gap-2"
        >
          <RefreshCcw className="size-4" />
          Refresh
        </Button>
      </div>

      <Tabs defaultValue="list" className="w-full">
        <TabsList>
          <TabsTrigger value="list">Task List View</TabsTrigger>
          <TabsTrigger value="graph">Workflow Graph View</TabsTrigger>
        </TabsList>

        <TabsContent value="list" className="space-y-6">
          <div className="grid gap-4 lg:grid-cols-2">
            <div className="rounded-xl border bg-white p-4 shadow-sm dark:bg-zinc-950">
              <div className="mb-3 flex items-baseline justify-between">
                <div className="font-medium">Active Workflows</div>
                <div className="text-xs text-zinc-500">
                  {data.active_workflows.length} active
                </div>
              </div>

              <div className="space-y-2">
                {data.active_workflows.map((wf) => (
                  <div
                    key={wf.id}
                    className="flex items-center justify-between rounded-lg border px-3 py-2"
                  >
                    <div className="min-w-0">
                      <div className="truncate text-sm font-medium">{wf.name}</div>
                      <div className="truncate text-xs text-zinc-500">
                        v{wf.version} · {wf.state}
                      </div>
                    </div>
                    <span className="text-xs font-mono text-zinc-500">{wf.id}</span>
                  </div>
                ))}
              </div>
            </div>

            <WorkflowTimeline
              title="Workflow progress (mock)"
              items={data.recent_task_executions.slice(0, 6).map((t, idx) => ({
                name: `${idx + 1}. ${t.task_name}`,
                executionId: t.execution_id,
                state: t.state,
                progress:
                  t.state === "COMPLETE"
                    ? 100
                    : t.state === "VALIDATING"
                      ? 85
                      : t.state === "IN_PROGRESS"
                        ? 55
                        : t.state === "READY"
                          ? 25
                          : t.state === "FAILED"
                            ? 60
                            : 10,
              }))}
            />
          </div>

          <div className="rounded-xl border bg-white p-4 shadow-sm dark:bg-zinc-950">
            <div className="mb-3 flex items-baseline justify-between">
              <div className="font-medium">Recent Task Executions</div>
              <div className="text-xs text-zinc-500">
                {data.recent_task_executions.length} records
              </div>
            </div>

            <div className="grid gap-3 md:grid-cols-2">
              {data.recent_task_executions.map((t) => (
                <div key={t.id} className="space-y-2">
                  <div className="flex items-center justify-between gap-2">
                    <div className="truncate text-xs text-zinc-500">
                      workflow:{" "}
                      <span className="font-mono">{t.workflow_family_name}</span>
                    </div>
                    <AuditStatusBadge status={t.audit_status} />
                  </div>
                  <TaskStatusCard
                    title={t.task_name}
                    state={t.state}
                    executionId={t.execution_id}
                    onAfterAction={() => refresh()}
                  />
                </div>
              ))}
            </div>
          </div>
        </TabsContent>

        <TabsContent value="graph" className="space-y-6">
          <WorkflowGraph nodes={graph.nodes} edges={graph.edges} />
          <DependencyMap nodes={dep.nodes} edges={dep.edges} />
        </TabsContent>
      </Tabs>

    </div>
  );
}

