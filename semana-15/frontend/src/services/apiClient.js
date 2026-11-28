/**
 * Centralized Axios HTTP client and JWT token manager for TechStore DAE (Lab 15).
 * Tokens are managed exclusively inside this module — never scattered in components
 * and never printed to the browser console.
 */
import axios from "axios";

export const API_ROOT_URL =
  import.meta.env.VITE_API_ROOT_URL || "http://127.0.0.1:8000/api";

const ACCESS_KEY = "techstore_jwt_access";
const REFRESH_KEY = "techstore_jwt_refresh";

let sessionExpiredHandler = null;
let refreshPromise = null;

export const tokenStore = {
  getAccess() {
    return window.sessionStorage.getItem(ACCESS_KEY) || "";
  },
  getRefresh() {
    return window.sessionStorage.getItem(REFRESH_KEY) || "";
  },
  setTokens({ access, refresh }) {
    if (access) window.sessionStorage.setItem(ACCESS_KEY, access);
    if (refresh) window.sessionStorage.setItem(REFRESH_KEY, refresh);
  },
  clear() {
    window.sessionStorage.removeItem(ACCESS_KEY);
    window.sessionStorage.removeItem(REFRESH_KEY);
  },
  setOnSessionExpired(callback) {
    sessionExpiredHandler = callback;
  },
};

export const apiClient = axios.create({
  baseURL: API_ROOT_URL,
  timeout: 10000,
  headers: {
    Accept: "application/json",
  },
});

apiClient.interceptors.request.use((config) => {
  const access = tokenStore.getAccess();
  if (access) {
    config.headers = config.headers || {};
    config.headers.Authorization = `Bearer ${access}`;
  }
  return config;
});

apiClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error?.config;
    const status = error?.response?.status;
    const url = originalRequest?.url || "";

    const isAuthEndpoint =
      url.includes("/auth/token/") || url.includes("/auth/token/refresh/");

    if (status === 401 && originalRequest && !originalRequest._retry && !isAuthEndpoint) {
      const refresh = tokenStore.getRefresh();
      if (!refresh) {
        tokenStore.clear();
        sessionExpiredHandler?.();
        return Promise.reject(error);
      }

      originalRequest._retry = true;
      try {
        if (!refreshPromise) {
          refreshPromise = axios
            .post(`${API_ROOT_URL}/auth/token/refresh/`, { refresh })
            .then((res) => res.data.access)
            .finally(() => {
              refreshPromise = null;
            });
        }
        const newAccess = await refreshPromise;
        tokenStore.setTokens({ access: newAccess });
        originalRequest.headers = originalRequest.headers || {};
        originalRequest.headers.Authorization = `Bearer ${newAccess}`;
        return apiClient(originalRequest);
      } catch (refreshError) {
        tokenStore.clear();
        sessionExpiredHandler?.();
        return Promise.reject(refreshError);
      }
    }

    return Promise.reject(error);
  }
);

export function extractApiError(error) {
  if (axios.isCancel(error) || error?.name === "CanceledError") {
    return "";
  }
  if (error?.response) {
    const { status, data } = error.response;
    if (typeof data === "string" && data.trim()) {
      return `Server error (${status}): ${data}`;
    }
    if (data && typeof data === "object") {
      if (data.detail) return `${data.detail}`;
      const fieldMessages = Object.entries(data)
        .map(([field, msgs]) => `${field}: ${Array.isArray(msgs) ? msgs.join(", ") : msgs}`)
        .join(" | ");
      if (fieldMessages) return `Validation error (${status}): ${fieldMessages}`;
    }
    return `HTTP error ${status} while communicating with the store API.`;
  }
  if (error?.request) {
    return "Network error: unable to reach the Django API on port 8000.";
  }
  return error?.message || "Unexpected error while communicating with the server.";
}
