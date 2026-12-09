"use client";

import React, { useEffect, useState } from "react";

type HealthState = "checking" | "online" | "degraded" | "offline";

export function BackendStatusBanner() {
  const [status, setStatus] = useState<HealthState>("checking");
  const [reason, setReason] = useState<string | null>(null);
  const [dismissed, setDismissed] = useState<boolean>(false);

  useEffect(() => {
    const controller = new AbortController();
    fetch("/api/health", { signal: controller.signal, cache: "no-store" })
      .then((res) => (res.ok ? (res.json() as Promise<{ status?: HealthState; reason?: string }>) : null))
      .then((data) => {
        if (!data?.status) return;
        setStatus(data.status);
        setReason(data.reason ?? null);
      })
      .catch(() => {
        if (!controller.signal.aborted) {
          setStatus("offline");
          setReason("Health probe failed");
        }
      });

    return () => controller.abort();
  }, []);

  if (dismissed || status === "checking" || status === "online") {
    return null;
  }

  return (
    <div
      role="status"
      aria-live="polite"
      className="flex shrink-0 items-center justify-between gap-4 border-b border-[#f3dfc1] bg-[#fef7ec] px-5 py-1.5 text-[12px] text-[#7a4b0c]"
    >
      <div className="flex items-center gap-2 truncate">
        <span className="h-2 w-2 shrink-0 rounded-full bg-[#e68a17]" aria-hidden="true" />
        <span className="font-semibold">
          {status === "degraded" ? "ML backend degraded" : "Live ML backend offline"}
        </span>
        <span className="text-[#8f5b14]">
          — displaying verified Sentinel-2 benchmark &amp; sample data{reason ? ` (${reason})` : ""}.
        </span>
      </div>
      <button
        type="button"
        onClick={() => setDismissed(true)}
        aria-label="Dismiss backend status notice"
        className="shrink-0 cursor-pointer rounded-md px-2 py-0.5 text-[11px] font-medium text-[#7a4b0c] transition-colors hover:bg-[#fae9cf]"
      >
        Dismiss
      </button>
    </div>
  );
}
