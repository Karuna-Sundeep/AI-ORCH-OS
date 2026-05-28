"use client";

import Link from "next/link";
import * as React from "react";
import { CalendarDays, Filter, Search } from "lucide-react";

import { AuditStatusBadge, type AuditStatus } from "@/components/audit/AuditStatusBadge";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { cn } from "@/lib/utils";

import type { AuditReportRow } from "@/hooks/useAuditData";
import { AuditDetailModal } from "./AuditDetailModal";

function severityBadge(sev: number) {
  if (sev <= 3) return "bg-emerald-50 text-emerald-800 border-emerald-200 dark:bg-emerald-950 dark:text-emerald-200 dark:border-emerald-900";
  if (sev <= 7) return "bg-amber-50 text-amber-900 border-amber-200 dark:bg-amber-950 dark:text-amber-200 dark:border-amber-900";
  return "bg-rose-50 text-rose-800 border-rose-200 dark:bg-rose-950 dark:text-rose-200 dark:border-rose-900";
}

function isActionRequired(row: AuditReportRow) {
  return row.status === "AUDIT_REQUIRED" || row.severity_score >= 8;
}

export function AuditConsole({
  rows,
  loading,
  error,
  onRefresh,
}: {
  rows: AuditReportRow[];
  loading: boolean;
  error: string | null;
  onRefresh: () => void;
}) {
  const [status, setStatus] = React.useState<AuditStatus | "ALL">("ALL");
  const [minSeverity, setMinSeverity] = React.useState<string>("1");
  const [maxSeverity, setMaxSeverity] = React.useState<string>("10");
  const [startDate, setStartDate] = React.useState<string>("");
  const [endDate, setEndDate] = React.useState<string>("");
  const [search, setSearch] = React.useState<string>("");

  const [detailOpen, setDetailOpen] = React.useState(false);
  const [selected, setSelected] = React.useState<AuditReportRow | null>(null);

  const filtered = React.useMemo(() => {
    const min = Math.max(1, Math.min(10, Number(minSeverity || 1)));
    const max = Math.max(1, Math.min(10, Number(maxSeverity || 10)));
    const q = search.trim().toLowerCase();

    const start = startDate ? new Date(startDate + "T00:00:00Z").getTime() : null;
    const end = endDate ? new Date(endDate + "T23:59:59Z").getTime() : null;

    return rows.filter((r) => {
      if (status !== "ALL" && r.status !== status) return false;
      if (r.severity_score < min || r.severity_score > max) return false;

      const t = new Date(r.at).getTime();
      if (start !== null && t < start) return false;
      if (end !== null && t > end) return false;

      if (q) {
        const hay = `${r.finding_type} ${r.description}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });
  }, [rows, status, minSeverity, maxSeverity, startDate, endDate, search]);

  function openDetails(row: AuditReportRow) {
    setSelected(row);
    setDetailOpen(true);
  }

  return (
    <div className="space-y-4">
      <div className="flex items-start justify-between gap-4">
        <div className="space-y-1">
          <h1 className="text-2xl font-semibold tracking-tight">Audit Console</h1>
          <p className="text-sm text-zinc-600 dark:text-zinc-400">
            Centralized governance inspection for audit findings.
          </p>
          {error ? (
            <p className="text-xs text-rose-600 dark:text-rose-300">
              Using mock data (API not available): {error}
            </p>
          ) : null}
        </div>

        <Button variant="outline" onClick={onRefresh} disabled={loading}>
          Refresh
        </Button>
      </div>

      <div className="rounded-xl border bg-white p-4 shadow-sm dark:bg-zinc-950">
        <div className="mb-3 flex items-center gap-2 text-sm font-medium">
          <Filter className="size-4 text-zinc-500" />
          Filters
        </div>

        <div className="grid gap-3 md:grid-cols-4">
          <div className="space-y-1">
            <div className="text-xs text-zinc-500">Status</div>
            <Select value={status} onValueChange={(v) => setStatus(v as any)}>
              <SelectTrigger>
                <SelectValue placeholder="Status" />
              </SelectTrigger>
              <SelectContent>
                <SelectItem value="ALL">All</SelectItem>
                <SelectItem value="PASSED">PASSED</SelectItem>
                <SelectItem value="FAILED">FAILED</SelectItem>
                <SelectItem value="AUDIT_REQUIRED">AUDIT_REQUIRED</SelectItem>
                <SelectItem value="PENDING">PENDING</SelectItem>
              </SelectContent>
            </Select>
          </div>

          <div className="space-y-1">
            <div className="text-xs text-zinc-500">Severity (1–10)</div>
            <div className="flex gap-2">
              <Input
                inputMode="numeric"
                value={minSeverity}
                onChange={(e) => setMinSeverity(e.target.value)}
                placeholder="min"
              />
              <Input
                inputMode="numeric"
                value={maxSeverity}
                onChange={(e) => setMaxSeverity(e.target.value)}
                placeholder="max"
              />
            </div>
          </div>

          <div className="space-y-1">
            <div className="text-xs text-zinc-500">Start date</div>
            <div className="relative">
              <CalendarDays className="pointer-events-none absolute left-3 top-2.5 size-4 text-zinc-400" />
              <Input
                type="date"
                className="pl-10"
                value={startDate}
                onChange={(e) => setStartDate(e.target.value)}
              />
            </div>
          </div>

          <div className="space-y-1">
            <div className="text-xs text-zinc-500">End date</div>
            <div className="relative">
              <CalendarDays className="pointer-events-none absolute left-3 top-2.5 size-4 text-zinc-400" />
              <Input
                type="date"
                className="pl-10"
                value={endDate}
                onChange={(e) => setEndDate(e.target.value)}
              />
            </div>
          </div>

          <div className="md:col-span-4">
            <div className="relative">
              <Search className="pointer-events-none absolute left-3 top-2.5 size-4 text-zinc-400" />
              <Input
                className="pl-10"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search finding type or description…"
              />
            </div>
          </div>
        </div>
      </div>

      <div className="rounded-xl border bg-white shadow-sm dark:bg-zinc-950">
        <div className="flex items-center justify-between border-b p-4">
          <div className="text-sm font-medium">Findings</div>
          <div className="text-xs text-zinc-500">
            {filtered.length} / {rows.length}
          </div>
        </div>

        <div className="overflow-auto">
          <table className="w-full text-left text-sm">
            <thead className="border-b bg-zinc-50 text-xs uppercase text-zinc-600 dark:bg-zinc-900 dark:text-zinc-300">
              <tr>
                <th className="px-4 py-3">Type</th>
                <th className="px-4 py-3">Description</th>
                <th className="px-4 py-3">Severity</th>
                <th className="px-4 py-3">Status</th>
                <th className="px-4 py-3">Action</th>
              </tr>
            </thead>
            <tbody>
              {filtered.map((row) => (
                <tr key={row.id} className="border-b last:border-0">
                  <td className="px-4 py-3 font-medium">{row.finding_type}</td>
                  <td className="px-4 py-3 text-zinc-600 dark:text-zinc-400">
                    {row.description}
                    {isActionRequired(row) ? (
                      <div className="mt-1">
                        <span className="inline-flex items-center rounded-full border border-rose-200 bg-rose-50 px-2 py-0.5 text-xs font-medium text-rose-800 dark:border-rose-900 dark:bg-rose-950 dark:text-rose-200">
                          Action Required
                        </span>
                        <Link
                          href={`/orchestration?remediate=${encodeURIComponent(row.id)}`}
                          className="ml-2 text-xs font-medium text-zinc-900 underline underline-offset-4 dark:text-zinc-50"
                        >
                          Go to remediation
                        </Link>
                      </div>
                    ) : null}
                  </td>
                  <td className="px-4 py-3">
                    <span
                      className={cn(
                        "inline-flex items-center rounded-full border px-2 py-0.5 text-xs font-medium",
                        severityBadge(row.severity_score),
                      )}
                    >
                      {row.severity_score}
                    </span>
                  </td>
                  <td className="px-4 py-3">
                    <AuditStatusBadge status={row.status} />
                  </td>
                  <td className="px-4 py-3">
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => openDetails(row)}
                    >
                      View Details
                    </Button>
                  </td>
                </tr>
              ))}

              {filtered.length === 0 ? (
                <tr>
                  <td className="px-4 py-8 text-center text-sm text-zinc-500" colSpan={5}>
                    No findings match the current filters.
                  </td>
                </tr>
              ) : null}
            </tbody>
          </table>
        </div>
      </div>

      <AuditDetailModal
        open={detailOpen}
        onOpenChange={setDetailOpen}
        row={selected}
      />
    </div>
  );
}

