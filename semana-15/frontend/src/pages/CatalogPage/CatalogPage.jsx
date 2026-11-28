/**
 * Main e-commerce catalog page showing category filters, the three request
 * states, product cards with nested categories, and live delete updates.
 */
import { useState } from "react";
import { Link, useLocation } from "react-router-dom";

import { CategoryFilter } from "../../components/CategoryFilter/CategoryFilter";
import { ProductCard } from "../../components/ProductCard/ProductCard";
import { StatusBanner } from "../../components/StatusBanner/StatusBanner";
import { useCatalog } from "../../hooks/useCatalog";
import { useCategories } from "../../hooks/useCategories";

export function CatalogPage() {
  const location = useLocation();
  const [selectedCategoryId, setSelectedCategoryId] = useState("");
  const [feedback, setFeedback] = useState(location.state?.feedback || "");

  const { categories, loading: categoriesLoading } = useCategories();
  const { products, loading, error, deletingId, deleteProduct, retry } =
    useCatalog(selectedCategoryId);

  const selectedCategory = categories.find(
    (item) => String(item.id) === String(selectedCategoryId)
  );

  async function handleDelete(product) {
    const deleted = await deleteProduct(product.id);
    if (deleted) {
      setFeedback(`Product "${product.name}" was removed from the catalog.`);
    }
  }

  return (
    <main className="container page">
      <section className="hero">
        <div>
          <p className="hero__eyebrow">Django REST Framework + ReactJS Services Layer</p>
          <h1 className="hero__title">Technology Store Catalog</h1>
          <p className="hero__subtitle">
            Browse hardware and peripherals loaded in a single API request with
            nested category metadata.
          </p>
        </div>
        <div className="hero__stats">
          <div className="stat-chip">
            <span className="stat-chip__value">{categories.length}</span>
            <span className="stat-chip__label">Categories</span>
          </div>
          <div className="stat-chip">
            <span className="stat-chip__value">{products.length}</span>
            <span className="stat-chip__label">Visible Products</span>
          </div>
        </div>
      </section>

      {feedback && (
        <div className="status-banner status-banner--success" role="status">
          <p>{feedback}</p>
          <button
            type="button"
            className="btn btn--ghost"
            onClick={() => setFeedback("")}
          >
            Dismiss
          </button>
        </div>
      )}

      <CategoryFilter
        categories={categories}
        selectedCategoryId={selectedCategoryId}
        onSelectCategory={setSelectedCategoryId}
        loading={categoriesLoading}
      />

      {selectedCategory && (
        <div className="active-filter-summary">
          <strong>{selectedCategory.name}:</strong> {selectedCategory.description}
        </div>
      )}

      {loading && <StatusBanner state="loading" />}

      {!loading && error && (
        <StatusBanner state="error" message={error} onRetry={retry} />
      )}

      {!loading && !error && products.length === 0 && (
        <div className="empty-wrapper">
          <StatusBanner
            state="empty"
            message="No products match the selected category yet."
          />
          <Link to="/products/new" className="btn btn--primary">
            + Create First Product
          </Link>
        </div>
      )}

      {!loading && !error && products.length > 0 && (
        <section className="product-grid" aria-label="Product catalog grid">
          {products.map((product) => (
            <ProductCard
              key={product.id}
              product={product}
              onDelete={handleDelete}
              isDeleting={deletingId === product.id}
            />
          ))}
        </section>
      )}
    </main>
  );
}
