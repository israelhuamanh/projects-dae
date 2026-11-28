/**
 * Authentication service consuming SimpleJWT /auth/token/ and /auth/me/.
 */
import { apiClient, tokenStore } from "./apiClient";

export const authService = {
  async login(credentials) {
    const { data } = await apiClient.post("/auth/token/", credentials);
    tokenStore.setTokens({ access: data.access, refresh: data.refresh });
    return { user: data.user };
  },

  async me(options = {}) {
    const { data } = await apiClient.get("/auth/me/", {
      signal: options.signal,
    });
    return data;
  },

  async logout() {
    tokenStore.clear();
  },

  hasSession() {
    return Boolean(tokenStore.getAccess());
  },
};
