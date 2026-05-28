export type ApiFetcherOptions = Omit<RequestInit, "body"> & {
  body?: unknown;
};

function getBaseUrl() {
  return process.env.NEXT_PUBLIC_ORCHESTRATOR_API_URL ?? "http://localhost:8000";
}

export async function apiFetch<T>(
  path: string,
  options: ApiFetcherOptions = {},
): Promise<T> {
  const url = new URL(path, getBaseUrl());
  const headers = new Headers(options.headers);
  headers.set("accept", "application/json");

  const init: RequestInit = {
    ...options,
    headers,
  };

  if (options.body !== undefined) {
    headers.set("content-type", "application/json");
    init.body = JSON.stringify(options.body);
  }

  const res = await fetch(url.toString(), init);
  if (!res.ok) {
    const text = await res.text().catch(() => "");
    throw new Error(`API ${res.status} ${res.statusText}: ${text}`);
  }
  return (await res.json()) as T;
}

export type OrchestrationControlAction =
  | "play"
  | "pause"
  | "resume"
  | "stop"
  | "retry";

export async function controlExecution(
  executionId: string,
  action: OrchestrationControlAction,
): Promise<{ status: string }> {
  return await apiFetch(`/orchestration/${encodeURIComponent(executionId)}/control`, {
    method: "POST",
    body: { action },
  });
}

export type OrchestrationGraphData = {
  workflow: {
    family: string;
    version: string;
  };
  nodes: Array<{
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
  }>;
  edges: Array<{ id: string; source: string; target: string }>;
};

export async function fetchOrchestrationGraphData(): Promise<OrchestrationGraphData> {
  return await apiFetch("/orchestration/graph-data");
}

