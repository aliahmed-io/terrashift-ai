import { getMlServiceUrl } from "@/lib/ml-service";
import { NextResponse } from "next/server";

export const runtime = "nodejs";

export async function GET() {
  const mlUrl = getMlServiceUrl();
  if (mlUrl) {
    try {
      const res = await fetch(`${mlUrl}/v1/model/weights`, {
        method: "GET",
        signal: AbortSignal.timeout(30000),
      });

      if (res.ok) {
        const data = await res.arrayBuffer();
        return new NextResponse(data, {
          status: 200,
          headers: {
            "Content-Type": "application/octet-stream",
            "Content-Disposition": "attachment; filename=siamese_unet_checkpoint.pt",
          },
        });
      }
    } catch {
      // Fall through to model manifest fallback
    }
  }

  return NextResponse.json(
    {
      checkpoint: "siamese_unet_checkpoint.pt",
      architecture: "Siamese ResUNet-10ch + AlphaEarth V1 Fusion",
      mode: "manifest-fallback",
      live_weights_available: false,
    },
    { status: 200, headers: { "X-Model-Origin": "manifest-fallback" } },
  );
}
