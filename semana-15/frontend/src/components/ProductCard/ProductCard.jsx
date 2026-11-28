/**
 * Product card displaying image, nested category, price, stock, Detail link, and Add to Cart.
 */
import { Link } from "react-router-dom";

import { useCart } from "../../context/CartContext";

function formatPrice(value) {
  const numeric = Number(value);
  if (Number.isNaN(numeric)) {
    return `$${value}`;
  }
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
  }).format(numeric);
}

export function ProductCard({ product, onDelete, isDeleting }) {
  const { addItem } = useCart();
  const categoryName = product.category?.name || "Uncategorized";
  const categoryDescription = product.category?.description || "";
  const inStock = product.stock > 0;

  return (
    <article className="product-card" data-testid={`product-card-${product.id}`}>
      <Link to={`/products/${product.id}`} className="product-card__media">
        {product.image ? (
          <img
            src={product.image}
            alt={product.name}
            className="product-card__image"
            loading="lazy"
          />
        ) : (
          <div className="product-card__placeholder">No Image</div>
        )}
        <span
          className="product-card__category-badge"
          title={categoryDescription}
        >
          {categoryName}
        </span>
      </Link>

      <div className="product-card__body">
        <h3 className="product-card__title">
          <Link to={`/products/${product.id}`} className="product-card__title-link">
            {product.name}
          </Link>
        </h3>
        <p className="product-card__description">{product.description}</p>

        <div className="product-card__meta">
          <span className="product-card__price">{formatPrice(product.price)}</span>
          <span
            className={`product-card__stock${
              inStock ? " product-card__stock--in" : " product-card__stock--out"
            }`}
          >
            {inStock ? `${product.stock} in stock` : "Out of stock"}
          </span>
        </div>

        <div className="product-card__actions">
          <button
            type="button"
            className="btn btn--primary"
            onClick={() => addItem(product, 1)}
            disabled={!inStock}
          >
            {inStock ? "Add to Cart" : "Sold Out"}
          </button>
          <Link to={`/products/${product.id}`} className="btn btn--secondary">
            Details
          </Link>
        </div>

        {onDelete && (
          <div className="product-card__admin-links">
            <Link to={`/products/${product.id}/edit`}>Edit</Link>
            <button
              type="button"
              className="link-danger"
              onClick={() => onDelete(product)}
              disabled={isDeleting}
            >
              {isDeleting ? "Deleting..." : "Delete"}
            </button>
          </div>
        )}
      </div>
    </article>
  );
}
