/**
 * Protected "My Orders" page fetching only the authenticated user's orders from GET /api/orders/.
 */
import { useEffect, useState } from "react";
import { Link, useLocation } from "react-router-dom";

import { StatusBanner } from "../../components/StatusBanner/StatusBanner";
import { useAuth } from "../../context/AuthContext";
import { extractApiError } from "../../services/apiClient";
import { orderService } from "../../services/orderService";

export function MyOrdersPage() {
  const { user } = useAuth();
  const location = useLocation();
  const [orders, setOrders] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [feedback, setFeedback] = useState(location.state?.feedback || "");

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setError("");

    orderService
      .listMyOrders({ signal: controller.signal })
      .then((data) => {
        setOrders(data);
        setLoading(false);
      })
      .catch((err) => {
        const msg = extractApiError(err);
        if (msg) {
          setError(msg);
          setLoading(false);
        }
      });

    return () => controller.abort();
  }, []);

  return (
    <main className="container page">
      <div className="page-header">
        <p className="hero__eyebrow">Protected Endpoint · IsAuthenticated</p>
        <h1 className="page-header__title">My Orders ({user?.username})</h1>
        <p className="page-header__subtitle">
          Showing orders confirmed for your authenticated account with prices frozen at
          purchase time.
        </p>
      </div>

      {feedback && (
        <div className="status-banner status-banner--success" role="status">
          <p>{feedback}</p>
          <button type="button" className="btn btn--ghost" onClick={() => setFeedback("")}>
            Dismiss
          </button>
        </div>
      )}

      {loading && <StatusBanner state="loading" message="Loading your orders..." />}
      {!loading && error && <StatusBanner state="error" message={error} />}

      {!loading && !error && orders.length === 0 && (
        <section className="card-panel empty-wrapper">
          <p className="page-header__subtitle" style={{ marginBottom: "16px" }}>
            You have not placed any orders yet.
          </p>
          <Link to="/" className="btn btn--primary">
            Start Shopping
          </Link>
        </section>
      )}

      {!loading && !error && orders.length > 0 && (
        <section className="orders-list">
          {orders.map((order) => (
            <article key={order.id} className="card-panel order-card">
              <div className="order-card__header">
                <div>
                  <h3>Order #{order.id}</h3>
                  <span className="order-card__date">
                    {new Date(order.created_at).toLocaleString()}
                  </span>
                </div>
                <div className="order-card__right">
                  <span className="order-status-badge">{order.status}</span>
                  <strong className="order-card__total">${Number(order.total).toFixed(2)}</strong>
                </div>
              </div>

              <table className="order-items-table">
                <thead>
                  <tr>
                    <th>Product</th>
                    <th>Qty</th>
                    <th>Unit Price (Frozen)</th>
                    <th>Line Total</th>
                  </tr>
                </thead>
                <tbody>
                  {order.items.map((item) => (
                    <tr key={item.id}>
                      <td>{item.product_name}</td>
                      <td>{item.quantity}</td>
                      <td>${Number(item.unit_price).toFixed(2)}</td>
                      <td>${Number(item.line_total).toFixed(2)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </article>
          ))}
        </section>
      )}
    </main>
  );
}
