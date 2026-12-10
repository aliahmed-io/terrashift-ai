"use client";

import React, { useEffect, useState } from "react";

const DISMISS_KEY = "terrashift_demo_notice_dismissed";

export function OfflineDemoModal() {
  const [open, setOpen] = useState<boolean>(false);

  useEffect(() => {
    try {
      if (sessionStorage.getItem(DISMISS_KEY) === "1") return;
    } catch {
      // Ignore storage access errors in private browsing
    }

    const controller = new AbortController();
    fetch("/api/health", { signal: controller.signal, cache: "no-store" })
      .then((res) => (res.ok ? (res.json() as Promise<{ status?: string }>) : null))
      .then((data) => {
        if (data?.status && data.status !== "online") {
          setOpen(true);
        }
      })
      .catch(() => {
        if (!controller.signal.aborted) {
          setOpen(true);
        }
      });

    return () => controller.abort();
  }, []);

  const handleDismiss = () => {
    setOpen(false);
    try {
      sessionStorage.setItem(DISMISS_KEY, "1");
    } catch {
      // Ignore storage access errors
    }
  };

  useEffect(() => {
    if (!open) return;
    const onKeyDown = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        handleDismiss();
      }
    };
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, [open]);

  if (!open) return null;

  return (
    <div
      role="dialog"
      aria-modal="true"
      aria-labelledby="demo-notice-title"
      className="fixed inset-0 z-50 flex items-center justify-center bg-black/45 p-4 backdrop-blur-[2px]"
      onClick={handleDismiss}
    >
      <div
        className="w-full max-w-[440px] rounded-[22px] border border-[#edeff2] bg-white p-7 shadow-[0_24px_64px_rgba(0,0,0,0.22)]"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="mb-3 flex items-center gap-2.5">
          <span className="h-2.5 w-2.5 shrink-0 rounded-full bg-[#e68a17]" aria-hidden="true" />
          <span className="text-[11px] font-semibold tracking-wider text-[#8c929c] uppercase">
            Compute Notice · Seed Data Mode
          </span>
        </div>

        <h2 id="demo-notice-title" className="text-[18px] font-semibold tracking-[-0.01em] text-[#1c1f23]">
          Live ML Inference Unavailable Here
        </h2>

        <p className="mt-2.5 text-[13px] leading-relaxed text-[#636973]">
          The live PyTorch Sentinel-2 inference engine requires dedicated compute beyond Vercel&apos;s serverless limits.
          While no external ML host is connected, this deployment runs in{" "}
          <span className="font-semibold text-[#1c1f23]">seed &amp; verified benchmark mode</span> so you can still
          explore all corridors, rasters, and metrics.
        </p>

        <div className="mt-6 flex items-center justify-end">
          <button
            type="button"
            onClick={handleDismiss}
            autoFocus
            className="cursor-pointer rounded-xl bg-[#1c1f23] px-4 py-2.5 text-[12.5px] font-semibold text-white transition-opacity hover:opacity-90"
          >
            Continue with Seed Data
          </button>
        </div>
      </div>
    </div>
  );
}
