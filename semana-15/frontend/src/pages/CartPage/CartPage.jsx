/**
 * Shopping cart page displaying shared cart items, provisional total notice,
 * quantity controls, and order submission to POST /api/orders/.
 */
import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

import { useAuth } from "../../context/AuthContext";
import { useCart } from "../../context/CartContext";
import { extractApiError } from "../../services/apiClient";
import { orderService } from "../../services/orderService";

function formatMoney(value) {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
  }).format(Number(value) || 0);
}

export function CartPage() {
  const { items, totalItems, provisionalTotal, updateQuantity, removeItem, clearCart } =
    useCart();
  const { isAuthenticated } = useAuth();
  const navigate = useNavigate();

  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");

  async function handleConfirmOrder() {
    if (!isAuthenticated) {
      navigate("/login", { state: { from: "/cart" } });
      return;
    }

    setSubmitting(true);
    setError("");
    try {
      const created = await orderService.createOrder(items);
      clearCart();
      navigate("/orders", {
        state: {
          feedback: `Order #${created.id} confirmed! Server-verified total: $${created.total} (Status: ${created.status}).`,
        },
      });
    } catch (err) {
      setError(extractApiError(err));
      setSubmitting(false);
    }
  }

  return (
    <main className="container page">
      <div className="page-header">
        <p className="hero__eyebrow">Shared Persistent Cart (localStorage)</p>
        <h1 className="page-header__title">Shopping Cart ({totalItems} items)</h1>
        <p className="page-header__subtitle">
          Items persist across page reloads. Final prices and stock availability are
          validated by Django when you confirm the order.
        </p>
      </div>

      {error && (
        <div className="status-banner status-banner--error" role="alert">
          <div>
            <strong>Order could not be completed</strong>
            <p>{error}</p>
          </div>
        </div>
      )}

      {items.length === 0 ? (
        <section className="card-panel empty-wrapper">
          <p className="page-header__subtitle" style={{ marginBottom: "16px" }}>
            Your shopping cart is currently empty.
          </p>
          <Link to="/" className="btn btn--primary">
            Browse Technology Catalog
          </Link>
        </section>
      ) : (
        <div className="cart-layout">
          <section className="card-panel cart-items">
            {items.map(({ product, quantity }) => (
              <div key={product.id} className="cart-row" data-testid={`cart-row-${product.id}`}>
                <div className="cart-row__info">
                  <h3>{product.name}</h3>
                  <p className="cart-row__sub">
                    {product.category?.name} · Unit price: {formatMoney(product.price)}
                  </p>
                </div>

                <div className="cart-row__controls">
                  <button
                    type="button"
                    className="btn btn--secondary btn--sm"
                    onClick={() => updateQuantity(product.id, quantity - 1)}
                    aria-label={`Decrease quantity for ${product.name}`}
                  >
                    -
                  </button>
                  <span className="cart-row__qty">{quantity}</span>
                  <button
                    type="button"
                    className="btn btn--secondary btn--sm"
                    onClick={() => updateQuantity(product.id, quantity + 1)}
                    aria-label={`Increase quantity for ${product.name}`}
                  >
                    +
                  </button>
                </div>

                <div className="cart-row__subtotal">
                  {formatMoney(Number(product.price) * quantity)}
                </div>

                <button
                  type="button"
                  className="btn btn--danger btn--sm"
                  onClick={() => removeItem(product.id)}
                >
                  Remove
                </button>
              </div>
            ))}
          </section>

          <aside className="card-panel cart-summary">
            <h2>Order Summary</h2>
            <div className="cart-summary__row">
              <span>Items</span>
              <strong>{totalItems}</strong>
            </div>
            <div className="cart-summary__row cart-summary__total">
              <span>Provisional Total</span>
              <strong>{formatMoney(provisionalTotal)}</strong>
            </div>

            <div className="provisional-notice" role="note">
              <strong>Provisional total:</strong> This amount is estimated in the
              browser. The server calculates the authoritative total from the catalog
              and verifies live stock upon confirmation.
            </div>

            <button
              type="button"
              className="btn btn--primary btn--full"
              onClick={handleConfirmOrder}
              disabled={submitting}
            >
              {submitting
                ? "Confirming order..."
                : isAuthenticated
                  ? "Confirm Order"
                  : "Sign In to Confirm Order"}
            </button>

            <button
              type="button"
              className="btn btn--secondary btn--full"
              onClick={clearCart}
              disabled={submitting}
            >
              Clear Cart
            </button>
          </aside>
        </div>
      )}
    </main>
  );
}
