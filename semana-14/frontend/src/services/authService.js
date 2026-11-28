/**
 * Authentication service encapsulating /auth/login/, /auth/me/, and /auth/logout/.
 */
import { apiClient } from "./apiClient";

export const authService = {
  async login(credentials) {
    const { data } = await apiClient.post("/auth/login/", credentials);
    return data;
  },

  async me(options = {}) {
    const { data } = await apiClient.get("/auth/me/", {
      signal: options.signal,
    });
    return data;
  },

  async logout() {
    await apiClient.post("/auth/logout/");
  },
};
