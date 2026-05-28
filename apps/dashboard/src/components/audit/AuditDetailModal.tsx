"use client";

import * as React from "react";

import { Button } from "@/components/ui/button";
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from "@/components/ui/dialog";

import type { AuditReportRow } from "@/hooks/useAuditData";

function JsonBlock({ value }: { value: unknown }) {
  return (
    <pre className="max-h-[260px] overflow-auto rounded-lg border bg-zinc-50 p-3 text-xs text-zinc-900 dark:bg-zinc-900 dark:text-zinc-50">
      {JSON.stringify(value, null, 2)}
    </pre>
  );
}

export function AuditDetailModal(props: {
  open: boolean;
  onOpenChange: (open: boolean) => void;
  row: AuditReportRow | null;
}) {
  const row = props.row;
  return (
    <Dialog open={props.open} onOpenChange={props.onOpenChange}>
      <DialogContent className="max-w-3xl">
        <DialogHeader>
          <DialogTitle>Audit Details</DialogTitle>
          <DialogDescription>
            Governance inspection view (mock-friendly).
          </DialogDescription>
        </DialogHeader>

        {row ? (
          <div className="grid gap-4 md:grid-cols-2">
            <div className="space-y-2">
              <div className="text-sm font-medium">Finding</div>
              <div className="rounded-lg border p-3">
                <div className="text-sm font-semibold">{row.finding_type}</div>
                <div className="mt-1 text-sm text-zinc-600 dark:text-zinc-400">
                  {row.description}
                </div>
                <div className="mt-2 text-xs text-zinc-500">
                  severity: {row.severity_score} · status: {row.status}
                </div>
              </div>

              <div className="text-sm font-medium">Trace IDs</div>
              <div className="rounded-lg border p-3 text-xs">
                <div>
                  execution_id:{" "}
                  <span className="font-mono">{row.execution_id ?? "-"}</span>
                </div>
                <div className="mt-1">
                  trace_id: <span className="font-mono">{row.trace_id}</span>
                </div>
              </div>

              <div className="text-sm font-medium">Remediation instructions</div>
              <JsonBlock value={row.remediation_instructions} />
            </div>

            <div className="space-y-2">
              <div className="text-sm font-medium">Audit metadata</div>
              <JsonBlock value={row.metadata} />
            </div>
          </div>
        ) : (
          <div className="text-sm text-zinc-500">No row selected.</div>
        )}

        <DialogFooter>
          <Button variant="outline" onClick={() => props.onOpenChange(false)}>
            Close
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

