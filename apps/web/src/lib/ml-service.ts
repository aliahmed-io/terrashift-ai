const LOCAL_ML_SERVICE_URL = "http://127.0.0.1:8000";

/**
 * Resolves the base URL of the Python inference service.
 *
 * - Development: falls back to the local uvicorn port.
 * - Production: requires `ML_SERVICE_URL`. When unset, returns an empty string so
 *   every `fetch` fails fast with an invalid-URL error that each route already
 *   handles by serving its non-AI fallback, instead of silently calling the
 *   serverless host's own loopback interface.
 */
export function getMlServiceUrl(): string {
  const configured = process.env["ML_SERVICE_URL"]?.trim();
  if (configured) {
    return configured.replace(/\/+$/, "");
  }
  return process.env.NODE_ENV === "production" ? "" : LOCAL_ML_SERVICE_URL;
}

export function isMlServiceConfigured(): boolean {
  return getMlServiceUrl().length > 0;
}
