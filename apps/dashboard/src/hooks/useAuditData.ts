"use client";

import { useCallback, useEffect, useMemo, useState } from "react";

export type AuditStatus = "PASSED" | "FAILED" | "AUDIT_REQUIRED" | "PENDING";

// Aligns with audit-engine models (AuditFinding) + governance metadata commonly needed in UI.
export type AuditReportRow = {
  id: string;
  at: string; // ISO timestamp
  status: AuditStatus;
  finding_type: string;
  description: string;
  severity_score: number; // 1-10

  execution_id?: string;
  trace_id: string;

  metadata: Record<string, unknown>;
  remediation_instructions: Array<Record<string, unknown>>;
};

export type AuditConsoleData = {
  findings: AuditReportRow[];
};

function getAuditEngineBaseUrl() {
  return process.env.NEXT_PUBLIC_AUDIT_ENGINE_URL ?? "http://localhost:8001";
}

const MOCK: AuditConsoleData = {
  findings: [
    {
      id: "af_1",
      at: new Date().toISOString(),
      status: "PASSED",
      finding_type: "compatibility",
      description: "No compatibility issues detected.",
      severity_score: 2,
      execution_id: "exec_2026_05_28_0002",
      trace_id: "trace_0001",
      metadata: { source: "audit-engine", auditor: "CompatibilityAuditor" },
      remediation_instructions: [],
    },
    {
      id: "af_2",
      at: new Date(Date.now() - 1000 * 60 * 60).toISOString(),
      status: "AUDIT_REQUIRED",
      finding_type: "drift",
      description: "Potential architectural drift: new module boundary not documented.",
      severity_score: 8,
      execution_id: "exec_2026_05_28_0003",
      trace_id: "trace_0002",
      metadata: { source: "audit-engine", auditor: "DriftAuditor", changed_paths: ["packages/*"] },
      remediation_instructions: [
        { title: "Review critical findings and propose fixes", finding_count: 1 },
      ],
    },
    {
      id: "af_3",
      at: new Date(Date.now() - 1000 * 60 * 90).toISOString(),
      status: "FAILED",
      finding_type: "security",
      description: "Detected placeholder secret committed risk (mock).",
      severity_score: 9,
      trace_id: "trace_0003",
      metadata: { source: "audit-engine", auditor: "SecurityAuditor" },
      remediation_instructions: [
        { title: "Review critical findings and propose fixes", finding_count: 1 },
      ],
    },
  ],
};

export function useAuditData(opts?: { pollMs?: number }) {
  const pollMs = opts?.pollMs ?? 15_000;

  const [data, setData] = useState<AuditConsoleData>(MOCK);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const refresh = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const base = getAuditEngineBaseUrl();
      const url = new URL("/audit-engine/get-reports", base);
      const res = await fetch(url.toString(), { method: "GET" });
      if (!res.ok) {
        const text = await res.text().catch(() => "");
        throw new Error(`Audit API ${res.status} ${res.statusText}: ${text}`);
      }
      const json = (await res.json()) as AuditConsoleData;
      setData(json);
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

  return useMemo(() => ({ data, loading, error, refresh }), [data, loading, error, refresh]);
}

