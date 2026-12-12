let csrfToken = "";

export class ApiError extends Error {
  constructor(status, payload) {
    const error = payload?.error;
    super(error?.message || "The request could not be completed.");
    this.name = "ApiError";
    this.status = status;
    this.code = error?.code || "request_error";
    this.details = error?.details || {};
  }
}

export async function refreshCsrfToken() {
  const response = await fetch("/api/auth/csrf/", { credentials: "same-origin" });
  const payload = await response.json();
  csrfToken = payload.csrf_token || "";
  return csrfToken;
}

async function request(path, options = {}) {
  const method = (options.method || "GET").toUpperCase();
  const headers = new Headers(options.headers || {});
  const isForm = options.body instanceof FormData;

  if (!isForm && options.body && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  if (!["GET", "HEAD", "OPTIONS"].includes(method)) {
    if (!csrfToken) await refreshCsrfToken();
    headers.set("X-CSRFToken", csrfToken);
  }

  const response = await fetch(path, {
    ...options,
    method,
    headers,
    credentials: "same-origin",
  });
  if (response.status === 204) return null;

  let payload;
  try {
    payload = await response.json();
  } catch {
    payload = null;
  }
  if (!response.ok) throw new ApiError(response.status, payload);
  return payload;
}

export const api = {
  me: () => request("/api/auth/me/"),
  register: (data) => request("/api/auth/register/", { method: "POST", body: JSON.stringify(data) }),
  login: (data) => request("/api/auth/login/", { method: "POST", body: JSON.stringify(data) }),
  logout: () => request("/api/auth/logout/", { method: "POST" }),
  businesses: () => request("/api/businesses/"),
  imports: (businessId, offset = 0) => request(`/api/imports/?business_id=${encodeURIComponent(businessId)}&limit=100&offset=${offset}`),
  summary: (businessId, dateRange = { start: "", end: "" }) => {
    const params = new URLSearchParams({ business_id: businessId });
    if (dateRange.start && dateRange.end) {
      params.set("start_date", dateRange.start);
      params.set("end_date", dateRange.end);
    }
    return request(`/api/analytics/summary/?${params.toString()}`);
  },
  preview: (businessId, file, dataAuthorized) => {
    const body = new FormData();
    body.set("business_id", businessId);
    body.set("file", file);
    body.set("data_authorized", String(dataAuthorized));
    return request("/api/imports/preview/", { method: "POST", body });
  },
  importCsv: (businessId, file, mapping, currencyCode, dataAuthorized, confirmDuplicates = false) => {
    const body = new FormData();
    body.set("business_id", businessId);
    body.set("file", file);
    body.set("mapping", JSON.stringify(mapping));
    body.set("currency_code", currencyCode);
    body.set("data_authorized", String(dataAuthorized));
    body.set("confirm_duplicates", String(confirmDuplicates));
    return request("/api/imports/", { method: "POST", body });
  },
  deleteImport: (businessId, importId) => request(
    `/api/imports/${encodeURIComponent(importId)}/?business_id=${encodeURIComponent(businessId)}`,
    { method: "DELETE" },
  ),
};
