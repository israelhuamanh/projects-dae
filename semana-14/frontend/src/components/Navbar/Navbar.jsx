/**
 * Top navigation bar showing store links, live cart counter, and authenticated user state.
 */
import { Link, NavLink, useNavigate } from "react-router-dom";

import { useAuth } from "../../context/AuthContext";
import { useCart } from "../../context/CartContext";

export function Navbar() {
  const { user, isAuthenticated, logout } = useAuth();
  const { totalItems } = useCart();
  const navigate = useNavigate();

  async function handleLogout() {
    await logout();
    navigate("/");
  }

  return (
    <header className="navbar">
      <div className="container navbar__inner">
        <Link to="/" className="navbar__brand">
          <span className="navbar__logo">TS</span>
          <div>
            <span className="navbar__title">TechStore DAE</span>
            <span className="navbar__subtitle">E-Commerce Platform · S14</span>
          </div>
        </Link>

        <nav className="navbar__links" aria-label="Main navigation">
          <NavLink
            to="/"
            end
            className={({ isActive }) =>
              `navbar__link${isActive ? " navbar__link--active" : ""}`
            }
          >
            Catalog
          </NavLink>

          <NavLink
            to="/cart"
            className={({ isActive }) =>
              `navbar__link navbar__cart-link${isActive ? " navbar__link--active" : ""}`
            }
          >
            Cart
            <span className="cart-badge" data-testid="cart-counter">
              {totalItems}
            </span>
          </NavLink>

          <NavLink
            to="/orders"
            className={({ isActive }) =>
              `navbar__link${isActive ? " navbar__link--active" : ""}`
            }
          >
            My Orders
          </NavLink>

          {isAuthenticated ? (
            <div className="navbar__user">
              <span className="navbar__username" data-testid="navbar-user">
                {user.full_name || user.username}
              </span>
              <button
                type="button"
                className="navbar__logout"
                onClick={handleLogout}
              >
                Logout
              </button>
            </div>
          ) : (
            <NavLink
              to="/login"
              className={({ isActive }) =>
                `navbar__cta${isActive ? " navbar__cta--active" : ""}`
              }
            >
              Sign In
            </NavLink>
          )}
        </nav>
      </div>
    </header>
  );
}
