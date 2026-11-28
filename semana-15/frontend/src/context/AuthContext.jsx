/**
 * Shared authentication context delegating JWT storage exclusively to apiClient/tokenStore.
 */
import { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";

import { tokenStore } from "../services/apiClient";
import { authService } from "../services/authService";

const AUTH_USER_KEY = "techstore_jwt_user";

const AuthContext = createContext(null);

function readStoredUser() {
  try {
    const raw = window.sessionStorage.getItem(AUTH_USER_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}

export function AuthProvider({ children }) {
  const [user, setUser] = useState(() => (authService.hasSession() ? readStoredUser() : null));

  const clearSession = useCallback(() => {
    window.sessionStorage.removeItem(AUTH_USER_KEY);
    tokenStore.clear();
    setUser(null);
  }, []);

  useEffect(() => {
    tokenStore.setOnSessionExpired(() => {
      clearSession();
    });
    return () => tokenStore.setOnSessionExpired(null);
  }, [clearSession]);

  const login = useCallback(async (credentials) => {
    const response = await authService.login(credentials);
    window.sessionStorage.setItem(AUTH_USER_KEY, JSON.stringify(response.user));
    setUser(response.user);
    return response;
  }, []);

  const logout = useCallback(async () => {
    await authService.logout();
    clearSession();
  }, [clearSession]);

  const value = useMemo(
    () => ({
      user,
      isAuthenticated: Boolean(user && authService.hasSession()),
      login,
      logout,
    }),
    [user, login, logout]
  );

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
}

export function useAuth() {
  const ctx = useContext(AuthContext);
  if (!ctx) {
    throw new Error("useAuth must be used inside an AuthProvider");
  }
  return ctx;
}
