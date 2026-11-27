/**
 * Centralized Axios HTTP client for the e-commerce catalog API.
 * All service modules share this single baseURL and error normalization logic.
 */
import axios from "axios";

export const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000/api/catalog";

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: {
    Accept: "application/json",
  },
});

/**
 * Convert an Axios error into a user-friendly error message.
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
        return `Error ${status}: ${data.detail}`;
      }
      const fieldMessages = Object.entries(data)
        .map(([field, msgs]) => `${field}: ${Array.isArray(msgs) ? msgs.join(", ") : msgs}`)
        .join(" | ");
      if (fieldMessages) {
        return `Validation error (${status}): ${fieldMessages}`;
      }
    }
    return `HTTP error ${status} while communicating with the catalog API.`;
  }
  if (error?.request) {
    return "Network error: unable to reach the catalog server. Verify Django is running on port 8000.";
  }
  return error?.message || "Unexpected error while loading catalog data.";
}
