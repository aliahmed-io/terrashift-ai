import type { Metadata } from "next";
import { Suspense } from "react";
import { AnalyzeClient } from "@/components/analyze/analyze-client";

export const metadata: Metadata = { title: "Analysis console — TerraShift" };

function AnalyzePageSkeleton() {
  return (
    <div
      aria-busy="true"
      aria-label="Loading analysis console"
      className="flex h-dvh w-full flex-col overflow-hidden bg-white"
    >
      <div className="flex h-[60px] shrink-0 items-center justify-between border-b border-[#f0f2f5] px-5">
        <div className="h-5 w-28 animate-pulse rounded-md bg-[#edeff2]" />
        <div className="h-9 w-full max-w-[760px] animate-pulse rounded-xl bg-[#edeff2]" />
        <div className="h-8 w-32 animate-pulse rounded-xl bg-[#edeff2]" />
      </div>
      <div className="relative flex-1 bg-[#0B0F17]">
        <div className="absolute top-12 right-14 w-[380px] rounded-[22px] bg-white p-7 shadow-[0_16px_48px_rgba(0,0,0,0.14)]">
          <div className="mb-5 h-6 w-48 animate-pulse rounded-md bg-[#edeff2]" />
          <div className="space-y-4">
            {[0, 1, 2, 3, 4].map((i) => (
              <div key={i} className="space-y-2">
                <div className="h-4 w-full animate-pulse rounded bg-[#f4f5f7]" />
                <div className="h-[5px] w-full animate-pulse rounded-full bg-[#edeff2]" />
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

export default function AnalyzePage() {
  return (
    <Suspense fallback={<AnalyzePageSkeleton />}>
      <AnalyzeClient />
    </Suspense>
  );
}
