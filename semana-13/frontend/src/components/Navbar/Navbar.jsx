/**
 * Top navigation bar for the TechStore DAE e-commerce application.
 */
import { Link, NavLink } from "react-router-dom";

export function Navbar() {
  return (
    <header className="navbar">
      <div className="container navbar__inner">
        <Link to="/" className="navbar__brand">
          <span className="navbar__logo">TS</span>
          <div>
            <span className="navbar__title">TechStore DAE</span>
            <span className="navbar__subtitle">Enterprise Tech Catalog</span>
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
            to="/products/new"
            className={({ isActive }) =>
              `navbar__cta${isActive ? " navbar__cta--active" : ""}`
            }
          >
            + Add Product
          </NavLink>
        </nav>
      </div>
    </header>
  );
}
