const DEFAULT_BASE_URL = "http://127.0.0.1:5000";

export function getApiBaseUrl() {
  const saved = localStorage.getItem("apiBaseUrl");
  return saved || DEFAULT_BASE_URL;
}

export function setApiBaseUrl(url) {
  localStorage.setItem("apiBaseUrl", url);
}

export async function apiFetch(path, options = {}) {
  const base = getApiBaseUrl();
  const url = `${base}${path}`;
  const res = await fetch(url, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });

  const contentType = res.headers.get("content-type") || "";
  const body = contentType.includes("application/json") ? await res.json() : await res.text();

  if (!res.ok) {
    const message =
      typeof body === "object" && body && body.error && body.error.message
        ? body.error.message
        : `Request failed (${res.status})`;
    const err = new Error(message);
    err.status = res.status;
    err.body = body;
    throw err;
  }
  return body;
}

