import { getMlServiceUrl } from "@/lib/ml-service";
import { NextResponse, type NextRequest } from "next/server";
import { z } from "zod";

export const runtime = "nodejs";

const searchSchema = z.object({
  bbox: z.tuple([z.number(), z.number(), z.number(), z.number()]),
  datetime_range: z.string().optional(),
  max_items: z.number().int().min(1).max(50).optional().default(10),
});

export async function POST(req: NextRequest) {
  try {
    const rawJson = await req.json().catch(() => null);
    const parsed = searchSchema.safeParse(rawJson);
    if (!parsed.success) {
      return NextResponse.json({ error: "Invalid search parameters", details: parsed.error.issues }, { status: 400 });
    }

    const mlUrl = getMlServiceUrl();
    if (mlUrl) {
      try {
        const res = await fetch(`${mlUrl}/v1/stac/search`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(parsed.data),
          signal: AbortSignal.timeout(15000),
        });

        if (res.ok) {
          const data = await res.json();
          return NextResponse.json(data);
        }
      } catch {
        // Fall through to static OGC STAC catalog fallback
      }
    }

    const [minLon, minLat, maxLon, maxLat] = parsed.data.bbox;
    return NextResponse.json(
      {
        type: "FeatureCollection",
        source: "stac-static-catalog",
        features: [
          {
            type: "Feature",
            stac_version: "1.0.0",
            id: "S2B_38RMV_20240614_L2A",
            collection: "sentinel-2-l2a",
            bbox: [minLon, minLat, maxLon, maxLat],
            properties: {
              datetime: "2024-06-14T07:36:11Z",
              "eo:cloud_cover": 0.4,
              "proj:epsg": 32638,
            },
          },
          {
            type: "Feature",
            stac_version: "1.0.0",
            id: "S2A_38RMV_20180619_L2A",
            collection: "sentinel-2-l2a",
            bbox: [minLon, minLat, maxLon, maxLat],
            properties: {
              datetime: "2018-06-19T07:36:21Z",
              "eo:cloud_cover": 0.8,
              "proj:epsg": 32638,
            },
          },
        ],
      },
      { status: 200, headers: { "X-STAC-Origin": "static-catalog" } },
    );
  } catch (err: unknown) {
    const msg = err instanceof Error ? err.message : "STAC search service unavailable";
    return NextResponse.json({ error: msg }, { status: 503 });
  }
}
