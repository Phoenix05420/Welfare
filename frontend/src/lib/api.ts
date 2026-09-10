import { getAuthHeaders } from "./store";

/**
 * API Base Configuration for WelfareIntel
 * Dynamically resolves to the cloud backend URL (e.g., Railway or Render) when deployed,
 * or defaults to http://localhost:8000 for local development.
 */

const getBaseUrl = () => {
  if (typeof import.meta !== "undefined" && import.meta.env && import.meta.env.VITE_API_BASE_URL) {
    return import.meta.env.VITE_API_BASE_URL;
  }
  if (typeof process !== "undefined" && process.env) {
    if (process.env.VITE_API_BASE_URL) return process.env.VITE_API_BASE_URL;
    if (process.env.API_BASE_URL) return process.env.API_BASE_URL;
  }
  if ((typeof import.meta !== "undefined" && import.meta.env && import.meta.env.PROD) || (typeof process !== "undefined" && process.env && process.env.VERCEL)) {
    return "https://welfare-cvv8.onrender.com";
  }
  return "http://localhost:8000";
};

export const API_BASE_URL = getBaseUrl().replace(/\/+$/, "");

/**
 * Authenticated API Fetch Helper
 * Automatically attaches Authorization: Bearer <token> header to outgoing requests.
 */
export async function fetchWithAuth(endpoint: string, options: RequestInit = {}): Promise<Response> {
  const url = endpoint.startsWith("http") ? endpoint : `${API_BASE_URL}${endpoint.startsWith("/") ? "" : "/"}${endpoint}`;
  const authHeaders = getAuthHeaders();
  const headers = {
    ...authHeaders,
    ...(options.headers || {}),
  };
  return fetch(url, { ...options, headers });
}
