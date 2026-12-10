import { NextResponse } from "next/server";
import { getMlServiceUrl, isMlServiceConfigured } from "@/lib/ml-service";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

export async function GET() {
  if (!isMlServiceConfigured()) {
    return NextResponse.json({ status: "offline", reason: "ML_SERVICE_URL is not configured" }, { status: 200 });
  }
  try {
    const res = await fetch(`${getMlServiceUrl()}/healthz`, { signal: AbortSignal.timeout(3000), cache: "no-store" });
    return NextResponse.json({ status: res.ok ? "online" : "degraded" }, { status: 200 });
  } catch {
    return NextResponse.json({ status: "offline", reason: "ML service unreachable" }, { status: 200 });
  }
}
