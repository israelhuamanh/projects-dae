/**
 * Product detail page showing full specifications, stock status, quantity selector, and Add to Cart.
 */
import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";

import { StatusBanner } from "../../components/StatusBanner/StatusBanner";
import { useCart } from "../../context/CartContext";
import { extractApiError } from "../../services/apiClient";
import { productService } from "../../services/productService";

export function ProductDetailPage() {
  const { id } = useParams();
  const { addItem } = useCart();

  const [product, setProduct] = useState(null);
  const [quantity, setQuantity] = useState(1);
  const [addedFeedback, setAddedFeedback] = useState("");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setError("");

    productService
      .getById(id, { signal: controller.signal })
      .then((data) => {
        setProduct(data);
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
  }, [id]);

  function handleAddToCart() {
    if (!product) return;
    addItem(product, quantity);
    setAddedFeedback(`Added ${quantity}x "${product.name}" to your shopping cart.`);
  }

  return (
    <main className="container page">
      <div className="breadcrumb">
        <Link to="/">← Back to Catalog</Link>
      </div>

      {loading && <StatusBanner state="loading" message="Loading product details..." />}
      {!loading && error && <StatusBanner state="error" message={error} />}

      {!loading && !error && product && (
        <section className="detail-card">
          <div className="detail-card__media">
            {product.image ? (
              <img src={product.image} alt={product.name} />
            ) : (
              <div className="product-card__placeholder">No Image</div>
            )}
          </div>

          <div className="detail-card__info">
            <span className="detail-card__category">
              {product.category?.name || "Uncategorized"}
            </span>
            <h1 className="detail-card__title">{product.name}</h1>
            <p className="detail-card__description">{product.description}</p>
            {product.category?.description && (
              <p className="product-card__category-note">
                <strong>Category info:</strong> {product.category.description}
              </p>
            )}

            <div className="detail-card__price-row">
              <span className="detail-card__price">${Number(product.price).toFixed(2)}</span>
              <span
                className={`product-card__stock${
                  product.stock > 0 ? " product-card__stock--in" : " product-card__stock--out"
                }`}
              >
                {product.stock > 0 ? `${product.stock} available` : "Out of stock"}
              </span>
            </div>

            {addedFeedback && (
              <div className="status-banner status-banner--success" role="status">
                <p>{addedFeedback}</p>
                <Link to="/cart" className="btn btn--secondary">
                  View Cart
                </Link>
              </div>
            )}

            <div className="detail-card__buy">
              <label htmlFor="detail-qty" className="form-label">
                Quantity
              </label>
              <input
                id="detail-qty"
                type="number"
                min="1"
                max={Math.max(1, product.stock)}
                value={quantity}
                onChange={(e) => setQuantity(Math.max(1, Number(e.target.value) || 1))}
                className="form-input detail-card__qty-input"
                disabled={product.stock === 0}
              />
              <button
                type="button"
                className="btn btn--primary"
                onClick={handleAddToCart}
                disabled={product.stock === 0}
              >
                {product.stock > 0 ? "Add to Cart" : "Out of Stock"}
              </button>
            </div>
          </div>
        </section>
      )}
    </main>
  );
}
