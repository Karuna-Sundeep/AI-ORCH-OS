"use client";

import { AuditConsole } from "@/components/audit/AuditConsole";
import { useAuditData } from "@/hooks/useAuditData";

export default function AuditsPage() {
  const { data, loading, error, refresh } = useAuditData({ pollMs: 20_000 });

  return (
    <AuditConsole
      rows={data.findings}
      loading={loading}
      error={error}
      onRefresh={refresh}
    />
  );
}

