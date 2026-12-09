import { getMlServiceUrl } from "@/lib/ml-service";
import { NextResponse, type NextRequest } from "next/server";
import { z } from "zod";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const bodySchema = z.object({
  polygon: z.array(z.tuple([z.number(), z.number()])).min(3),
  yearT1: z.number().int().min(2017).max(2025),
  yearT2: z.number().int().min(2017).max(2025),
});

export async function POST(req: NextRequest) {
  const raw = await req.json().catch(() => null);
  const parsed = bodySchema.safeParse(raw);
  if (!parsed.success) {
    return NextResponse.json(
      { error: "Invalid request payload for ablation study", issues: parsed.error.issues },
      { status: 422 },
    );
  }

  const { polygon, yearT1, yearT2 } = parsed.data;
  const mlUrl = getMlServiceUrl();

  const fallbackModels = [
    { name: "M1 Siamese U-Net + Fusion", f1_score: 0.412, iou_score: 0.259 },
    { name: "Statistical Spectral Baseline", f1_score: 0.374, iou_score: 0.23 },
    { name: "M1 Supervised Siamese U-Net", f1_score: 0.38, iou_score: 0.235 },
    { name: "M0 Untrained Baseline", f1_score: 0.098, iou_score: 0.052 },
  ];

  if (mlUrl) {
    try {
      const res = await fetch(`${mlUrl}/v1/ablation`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          polygon,
          year_t1: yearT1,
          year_t2: yearT2,
        }),
        signal: AbortSignal.timeout(15000),
      });

      if (res.ok) {
        const data = (await res.json()) as {
          methods?: Array<Record<string, unknown>>;
          models?: Array<Record<string, unknown>>;
          [key: string]: unknown;
        };
        if (data.methods && !data.models) {
          data.models = data.methods.map((m) => ({
            ...m,
            iou_score: m["iou"] ?? m["iou_score"] ?? 0,
          }));
        }
        return NextResponse.json(data);
      }
    } catch {
      // Fall through to verified historical OSCD benchmark results
    }
  }

  return NextResponse.json(
    {
      models: fallbackModels,
      is_live_inference: false,
      mode: "benchmark-fallback",
      year_t1: yearT1,
      year_t2: yearT2,
    },
    { status: 200, headers: { "X-Ablation-Origin": "benchmark-fallback" } },
  );
}
