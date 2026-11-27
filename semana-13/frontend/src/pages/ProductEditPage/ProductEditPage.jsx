/**
 * Product edit page loading existing product data through productService.getById
 * and submitting updates through productService.update.
 */
import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";

import { ProductForm } from "../../components/ProductForm/ProductForm";
import { StatusBanner } from "../../components/StatusBanner/StatusBanner";
import { useCategories } from "../../hooks/useCategories";
import { extractApiError } from "../../services/apiClient";
import { productService } from "../../services/productService";

export function ProductEditPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const { categories, loading: categoriesLoading } = useCategories();

  const [product, setProduct] = useState(null);
  const [loading, setLoading] = useState(true);
  const [loadError, setLoadError] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState("");

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setLoadError("");

    productService
      .getById(id, { signal: controller.signal })
      .then((data) => {
        setProduct(data);
        setLoading(false);
      })
      .catch((err) => {
        const message = extractApiError(err);
        if (message) {
          setLoadError(message);
          setLoading(false);
        }
      });

    return () => controller.abort();
  }, [id]);

  async function handleUpdate(payload) {
    setSubmitting(true);
    setSubmitError("");
    try {
      const updated = await productService.update(id, payload);
      navigate("/", {
        state: {
          feedback: `Product "${updated.name}" updated ($${updated.price}, stock: ${updated.stock}).`,
        },
      });
    } catch (err) {
      setSubmitError(extractApiError(err));
      setSubmitting(false);
    }
  }

  return (
    <main className="container page page--narrow">
      <div className="page-header">
        <p className="hero__eyebrow">Catalog Administration</p>
        <h1 className="page-header__title">Edit Product #{id}</h1>
        <p className="page-header__subtitle">
          Changes are persisted via <code>productService.update()</code> and
          reflected in the catalog immediately without a page reload.
        </p>
      </div>

      {loading && (
        <StatusBanner state="loading" message="Loading product details..." />
      )}

      {!loading && loadError && (
        <StatusBanner state="error" message={loadError} />
      )}

      {!loading && !loadError && product && (
        <section className="card-panel">
          <ProductForm
            categories={categories}
            categoriesLoading={categoriesLoading}
            initialValues={product}
            onSubmit={handleUpdate}
            submitting={submitting}
            submitError={submitError}
            submitLabel="Update Product"
          />
        </section>
      )}
    </main>
  );
}
