/**
 * Controlled login page authenticating against POST /api/auth/login/ via authService.
 */
import { useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";

import { useAuth } from "../../context/AuthContext";
import { extractApiError } from "../../services/apiClient";

export function LoginPage() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const location = useLocation();
  const redirectTo = location.state?.from || "/";

  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();
    if (!username.trim() || !password) {
      setError("Please enter both username and password.");
      return;
    }
    setSubmitting(true);
    setError("");
    try {
      await login({ username: username.trim(), password });
      navigate(redirectTo, { replace: true });
    } catch (err) {
      setError(extractApiError(err));
      setSubmitting(false);
    }
  }

  return (
    <main className="container page page--narrow">
      <div className="page-header">
        <p className="hero__eyebrow">TokenAuthentication · Django REST Framework</p>
        <h1 className="page-header__title">Sign In to TechStore DAE</h1>
        <p className="page-header__subtitle">
          Sign in to confirm orders and access your personal order history.
        </p>
      </div>

      <section className="card-panel">
        <form className="product-form" onSubmit={handleSubmit} noValidate>
          {error && (
            <div className="status-banner status-banner--error" role="alert">
              <p>{error}</p>
            </div>
          )}

          <div className="form-group">
            <label htmlFor="login-username" className="form-label">
              Username
            </label>
            <input
              id="login-username"
              name="username"
              type="text"
              className="form-input"
              placeholder="e.g., cliente_israel"
              value={username}
              onChange={(e) => setUsername(e.target.value)}
              autoComplete="username"
              required
            />
          </div>

          <div className="form-group">
            <label htmlFor="login-password" className="form-label">
              Password
            </label>
            <input
              id="login-password"
              name="password"
              type="password"
              className="form-input"
              placeholder="Enter your password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              autoComplete="current-password"
              required
            />
          </div>

          <div className="form-actions">
            <button type="submit" className="btn btn--primary" disabled={submitting}>
              {submitting ? "Signing in..." : "Sign In"}
            </button>
          </div>
        </form>
      </section>
    </main>
  );
}
