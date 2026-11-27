/**
 * Product creation page using ProductForm, categoryService, and productService.
 * Navigates back to the catalog automatically after a successful POST.
 */
import { useState } from "react";
import { useNavigate } from "react-router-dom";

import { ProductForm } from "../../components/ProductForm/ProductForm";
import { useCategories } from "../../hooks/useCategories";
import { extractApiError } from "../../services/apiClient";
import { productService } from "../../services/productService";

export function ProductCreatePage() {
  const navigate = useNavigate();
  const { categories, loading: categoriesLoading } = useCategories();
  const [submitting, setSubmitting] = useState(false);
  const [submitError, setSubmitError] = useState("");

  async function handleCreate(payload) {
    setSubmitting(true);
    setSubmitError("");
    try {
      const created = await productService.create(payload);
      navigate("/", {
        state: {
          feedback: `Product "${created.name}" created in "${created.category?.name}" successfully.`,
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
        <h1 className="page-header__title">Add New Product</h1>
        <p className="page-header__subtitle">
          Fill out the controlled form below to register a new item in the store
          via <code>productService.create()</code>.
        </p>
      </div>

      <section className="card-panel">
        <ProductForm
          categories={categories}
          categoriesLoading={categoriesLoading}
          onSubmit={handleCreate}
          submitting={submitting}
          submitError={submitError}
          submitLabel="Create Product"
        />
      </section>
    </main>
  );
}
