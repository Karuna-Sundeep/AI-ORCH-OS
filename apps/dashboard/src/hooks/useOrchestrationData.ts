"use client";

import { useCallback, useEffect, useMemo, useState } from "react";

import { apiFetch } from "@/lib/api";

export type TaskState =
  | "PLANNED"
  | "READY"
  | "IN_PROGRESS"
  | "VALIDATING"
  | "FAILED"
  | "BLOCKED"
  | "COMPLETE"
  | "AUDIT_REQUIRED"
  | "PAUSED";

export type WorkflowFamily = {
  id: string;
  name: string;
  version: string;
  state: "draft" | "active" | "deprecated";
};

export type TaskExecution = {
  id: string;
  execution_id: string;
  state: TaskState;
  task_name: string;
  workflow_family_name: string;
  audit_status: "PASSED" | "FAILED" | "AUDIT_REQUIRED" | "PENDING";
};

export type OrchestrationData = {
  active_workflows: WorkflowFamily[];
  recent_task_executions: TaskExecution[];
};

const MOCK: OrchestrationData = {
  active_workflows: [
    { id: "wf_1", name: "factory-bootstrap", version: "0.1.0", state: "active" },
    { id: "wf_2", name: "governed-change", version: "0.1.0", state: "active" },
  ],
  recent_task_executions: [
    {
      id: "te_1",
      execution_id: "exec_2026_05_28_0001",
      state: "IN_PROGRESS",
      task_name: "Scaffold orchestration API",
      workflow_family_name: "factory-bootstrap",
      audit_status: "PENDING",
    },
    {
      id: "te_2",
      execution_id: "exec_2026_05_28_0002",
      state: "VALIDATING",
      task_name: "Run governance checks",
      workflow_family_name: "governed-change",
      audit_status: "AUDIT_REQUIRED",
    },
    {
      id: "te_3",
      execution_id: "exec_2026_05_28_0003",
      state: "FAILED",
      task_name: "Dependency boundary validation",
      workflow_family_name: "governed-change",
      audit_status: "FAILED",
    },
  ],
};

export function useOrchestrationData(opts?: { pollMs?: number }) {
  const pollMs = opts?.pollMs ?? 10_000;

  const [data, setData] = useState<OrchestrationData>(MOCK);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const refresh = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      // Placeholder endpoint shape; until orchestrator-api exposes it, fall back to mock.
      const res = await apiFetch<OrchestrationData>("/orchestration/overview");
      setData(res);
    } catch (e) {
      setError(e instanceof Error ? e.message : String(e));
      setData(MOCK);
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void refresh();
  }, [refresh]);

  useEffect(() => {
    const id = window.setInterval(() => {
      void refresh();
    }, pollMs);
    return () => window.clearInterval(id);
  }, [pollMs, refresh]);

  return useMemo(
    () => ({ data, loading, error, refresh }),
    [data, loading, error, refresh],
  );
}

