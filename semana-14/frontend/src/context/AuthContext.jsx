/**
 * Shared authentication context persisting user identity and DRF Token in localStorage.
 */
import { createContext, useCallback, useContext, useMemo, useState } from "react";

import { AUTH_TOKEN_STORAGE_KEY } from "../services/apiClient";
import { authService } from "../services/authService";

const AUTH_USER_STORAGE_KEY = "techstore_auth_user";

const AuthContext = createContext(null);

function readStoredUser() {
  try {
    const raw = window.localStorage.getItem(AUTH_USER_STORAGE_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch {
    return null;
  }
}

export function AuthProvider({ children }) {
  const [token, setToken] = useState(
    () => window.localStorage.getItem(AUTH_TOKEN_STORAGE_KEY) || ""
  );
  const [user, setUser] = useState(() => readStoredUser());

  const login = useCallback(async (credentials) => {
    const response = await authService.login(credentials);
    window.localStorage.setItem(AUTH_TOKEN_STORAGE_KEY, response.token);
    window.localStorage.setItem(
      AUTH_USER_STORAGE_KEY,
      JSON.stringify(response.user)
    );
    setToken(response.token);
    setUser(response.user);
    return response;
  }, []);

  const logout = useCallback(async () => {
    try {
      if (token) {
        await authService.logout();
      }
    } catch {
      // Clear local session even if server token was already invalidated
    } finally {
      window.localStorage.removeItem(AUTH_TOKEN_STORAGE_KEY);
      window.localStorage.removeItem(AUTH_USER_STORAGE_KEY);
      setToken("");
      setUser(null);
    }
  }, [token]);

  const value = useMemo(
    () => ({
      user,
      token,
      isAuthenticated: Boolean(token && user),
      login,
      logout,
    }),
    [user, token, login, logout]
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
