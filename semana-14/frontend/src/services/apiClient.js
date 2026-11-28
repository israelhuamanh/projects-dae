/**
 * Centralized Axios HTTP client for TechStore DAE (Lab 14).
 * Automatically attaches Authorization: Token <key> when a session token is stored.
 */
import axios from "axios";

export const API_ROOT_URL =
  import.meta.env.VITE_API_ROOT_URL || "http://127.0.0.1:8000/api";

export const AUTH_TOKEN_STORAGE_KEY = "techstore_auth_token";

export const apiClient = axios.create({
  baseURL: API_ROOT_URL,
  timeout: 10000,
  headers: {
    Accept: "application/json",
  },
});

apiClient.interceptors.request.use((config) => {
  const token = window.localStorage.getItem(AUTH_TOKEN_STORAGE_KEY);
  if (token) {
    config.headers = config.headers || {};
    config.headers.Authorization = `Token ${token}`;
  }
  return config;
});

/**
 * Convert an Axios error into a readable message for the UI.
 * @param {unknown} error
 * @returns {string}
 */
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
      if (data.detail) {
        return `${data.detail}`;
      }
      const fieldMessages = Object.entries(data)
        .map(([field, msgs]) => `${field}: ${Array.isArray(msgs) ? msgs.join(", ") : msgs}`)
        .join(" | ");
      if (fieldMessages) {
        return `Validation error (${status}): ${fieldMessages}`;
      }
    }
    return `HTTP error ${status} while communicating with the store API.`;
  }
  if (error?.request) {
    return "Network error: unable to reach the Django API on port 8000.";
  }
  return error?.message || "Unexpected error while communicating with the server.";
}
