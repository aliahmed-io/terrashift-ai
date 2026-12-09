import { getMlServiceUrl } from "@/lib/ml-service";
import { CORRIDOR_PROFILES, getTemporalModifier } from "@/lib/corridors";
import { calculatePolygonAreaKm2 } from "@/lib/tiles";
import { type NextRequest } from "next/server";
import { z } from "zod";

export const runtime = "nodejs";
export const dynamic = "force-dynamic";

const bodySchema = z
  .object({
    polygon: z.array(z.tuple([z.number(), z.number()])).min(3, { message: "Polygon must contain at least 3 vertices" }),
    yearT1: z.number().int().min(2017).max(2025),
    yearT2: z.number().int().min(2017).max(2025),
    threshold: z.number().min(0.1).max(0.9).optional().default(0.5),
    minAreaM2: z.number().min(100).max(1000000).optional().default(2000.0),
    modelType: z
      .enum([
        "alphaearth_hybrid",
        "siamese_tuned",
        "siamese_untuned",
        "alphaearth_cosine",
        "alphaearth_dw",
        "dynamic_world_lulc",
        "alphaearth_supervised",
        "multispectral_physical",
      ])
      .optional()
      .default("alphaearth_hybrid"),
  })
  .refine((d) => d.yearT1 < d.yearT2, {
    message: "Year T1 must precede Year T2",
    path: ["yearT2"],
  });

const WINDOW_MS = 60_000;
const LIMIT = 30;
const hits = new Map<string, number[]>();

function isRateLimited(key: string): boolean {
  const now = Date.now();
  const recent = (hits.get(key) ?? []).filter((t) => now - t < WINDOW_MS);
  recent.push(now);
  hits.set(key, recent);
  return recent.length > LIMIT;
}

function findNearestCorridor(polygon: [number, number][]) {
  const lons = polygon.map((p) => p[0]);
  const lats = polygon.map((p) => p[1]);
  const cx = (Math.min(...lons) + Math.max(...lons)) / 2;
  const cy = (Math.min(...lats) + Math.max(...lats)) / 2;

  let best = CORRIDOR_PROFILES.roshn;
  let bestDist = Infinity;
  for (const profile of Object.values(CORRIDOR_PROFILES)) {
    const px = (profile.bbox[0] + profile.bbox[2]) / 2;
    const py = (profile.bbox[1] + profile.bbox[3]) / 2;
    const d = (cx - px) ** 2 + (cy - py) ** 2;
    if (d < bestDist) {
      bestDist = d;
      best = profile;
    }
  }
  return best;
}

function streamBenchmarkFallback(
  polygon: [number, number][],
  yearT2: number,
  threshold: number,
  modelType: string,
): Response {
  const corridor = findNearestCorridor(polygon);
  const tMod = getTemporalModifier(yearT2, "Jul");
  const areaKm2 = Math.max(0.1, calculatePolygonAreaKm2(polygon));
  const changePct = Number((corridor.baseChangePct * tMod * (1 + (0.45 - threshold) * 0.4)).toFixed(2));
  const changedAreaM2 = Math.round(areaKm2 * 1_000_000 * (changePct / 100));

  const encoder = new TextEncoder();
  const stream = new ReadableStream({
    start(controller) {
      const send = (payload: Record<string, unknown>) => {
        controller.enqueue(encoder.encode(`data: ${JSON.stringify(payload)}\n\n`));
      };
      send({ stage: `Resolving Sentinel-2 L2A benchmark (${corridor.shortName})...` });
      send({ stage: `Applying ${modelType} threshold (τ=${threshold.toFixed(2)})...` });
      send({
        stage: "Benchmark fallback active (live ML backend offline).",
        result: {
          change_percentage: changePct,
          changed_area_m2: changedAreaM2,
          mode: "benchmark-fallback",
        },
      });
      controller.close();
    },
  });

  return new Response(stream, {
    status: 200,
    headers: {
      "Content-Type": "text/event-stream",
      "Cache-Control": "no-cache, no-transform",
      "X-Analysis-Origin": "benchmark-fallback",
    },
  });
}

export async function POST(req: NextRequest) {
  const ip = req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ?? "local";
  if (isRateLimited(ip)) {
    return new Response(
      `data: ${JSON.stringify({ error: { code: "RATE_LIMITED", message: "Rate limit exceeded. Please wait a moment." } })}\n\n`,
      {
        status: 429,
        headers: { "Content-Type": "text/event-stream", "Cache-Control": "no-cache" },
      },
    );
  }

  const rawJson = await req.json().catch(() => null);
  const parsed = bodySchema.safeParse(rawJson);
  if (!parsed.success) {
    const msg = parsed.error.issues[0]?.message ?? "Invalid analysis parameters";
    return new Response(`data: ${JSON.stringify({ error: { code: "INVALID_REQUEST", message: msg } })}\n\n`, {
      status: 422,
      headers: { "Content-Type": "text/event-stream", "Cache-Control": "no-cache" },
    });
  }

  const { polygon, yearT1, yearT2, threshold, minAreaM2, modelType } = parsed.data;
  const mlUrl = getMlServiceUrl();

  if (!mlUrl) {
    return streamBenchmarkFallback(polygon, yearT2, threshold, modelType);
  }

  try {
    const mlRes = await fetch(`${mlUrl}/v1/analyze/stream`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        polygon,
        year_t1: yearT1,
        year_t2: yearT2,
        threshold,
        min_area_m2: minAreaM2,
        model_type: modelType,
      }),
      signal: AbortSignal.timeout(30000),
    });

    if (mlRes.ok && mlRes.body) {
      return new Response(mlRes.body, {
        headers: {
          "Content-Type": "text/event-stream",
          "Cache-Control": "no-cache, no-transform",
          Connection: "keep-alive",
          "X-Accel-Buffering": "no",
        },
      });
    }
  } catch {
    // Fall through to deterministic benchmark fallback when ML backend is unreachable.
  }

  return streamBenchmarkFallback(polygon, yearT2, threshold, modelType);
}
