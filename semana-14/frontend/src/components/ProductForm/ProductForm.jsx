/**
 * Controlled form component shared by ProductCreatePage and ProductEditPage.
 * Categories are loaded dynamically from the API via categoryService.
 */
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";

const INITIAL_FORM = {
  name: "",
  description: "",
  price: "",
  stock: "0",
  category_id: "",
  image: null,
};

export function ProductForm({
  categories,
  categoriesLoading,
  initialValues,
  onSubmit,
  submitting,
  submitError,
  submitLabel = "Save Product",
}) {
  const [formData, setFormData] = useState(INITIAL_FORM);
  const [validationError, setValidationError] = useState("");
  const [imagePreview, setImagePreview] = useState("");

  useEffect(() => {
    if (initialValues) {
      setFormData({
        name: initialValues.name ?? "",
        description: initialValues.description ?? "",
        price: initialValues.price !== undefined ? String(initialValues.price) : "",
        stock: initialValues.stock !== undefined ? String(initialValues.stock) : "0",
        category_id: initialValues.category?.id
          ? String(initialValues.category.id)
          : initialValues.category_id
            ? String(initialValues.category_id)
            : "",
        image: null,
      });
      setImagePreview(initialValues.image || "");
    }
  }, [initialValues]);

  function handleChange(event) {
    const { name, value } = event.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
    setValidationError("");
  }

  function handleFileChange(event) {
    const file = event.target.files?.[0] || null;
    setFormData((prev) => ({ ...prev, image: file }));
    if (file) {
      setImagePreview(URL.createObjectURL(file));
    }
  }

  async function handleSubmit(event) {
    event.preventDefault();
    if (!formData.name.trim()) {
      setValidationError("Product name is required.");
      return;
    }
    if (!formData.description.trim()) {
      setValidationError("Product description is required.");
      return;
    }
    if (!formData.category_id) {
      setValidationError("Please select a category.");
      return;
    }
    if (!formData.price || Number(formData.price) <= 0) {
      setValidationError("Price must be greater than 0.");
      return;
    }
    if (Number(formData.stock) < 0) {
      setValidationError("Stock cannot be negative.");
      return;
    }

    await onSubmit({
      name: formData.name.trim(),
      description: formData.description.trim(),
      price: Number(formData.price).toFixed(2),
      stock: Number.parseInt(formData.stock, 10) || 0,
      category_id: Number.parseInt(formData.category_id, 10),
      image: formData.image,
    });
  }

  return (
    <form className="product-form" onSubmit={handleSubmit} noValidate>
      {(validationError || submitError) && (
        <div className="status-banner status-banner--error" role="alert">
          <p>{validationError || submitError}</p>
        </div>
      )}

      <div className="form-group">
        <label htmlFor="product-name" className="form-label">
          Product Name *
        </label>
        <input
          id="product-name"
          name="name"
          type="text"
          className="form-input"
          placeholder="e.g., ASUS ROG Strix 16 OLED"
          value={formData.name}
          onChange={handleChange}
          required
        />
      </div>

      <div className="form-group">
        <label htmlFor="product-category" className="form-label">
          Category *
        </label>
        <select
          id="product-category"
          name="category_id"
          className="form-input"
          value={formData.category_id}
          onChange={handleChange}
          disabled={categoriesLoading}
          required
        >
          <option value="">
            {categoriesLoading ? "Loading categories..." : "-- Select a category --"}
          </option>
          {categories.map((cat) => (
            <option key={cat.id} value={cat.id}>
              {cat.name}
            </option>
          ))}
        </select>
      </div>

      <div className="form-row">
        <div className="form-group">
          <label htmlFor="product-price" className="form-label">
            Price (USD) *
          </label>
          <input
            id="product-price"
            name="price"
            type="number"
            step="0.01"
            min="0.01"
            className="form-input"
            placeholder="299.99"
            value={formData.price}
            onChange={handleChange}
            required
          />
        </div>

        <div className="form-group">
          <label htmlFor="product-stock" className="form-label">
            Stock Quantity *
          </label>
          <input
            id="product-stock"
            name="stock"
            type="number"
            min="0"
            className="form-input"
            placeholder="10"
            value={formData.stock}
            onChange={handleChange}
            required
          />
        </div>
      </div>

      <div className="form-group">
        <label htmlFor="product-description" className="form-label">
          Description *
        </label>
        <textarea
          id="product-description"
          name="description"
          rows="4"
          className="form-input form-textarea"
          placeholder="Technical specifications, warranty, and highlights..."
          value={formData.description}
          onChange={handleChange}
          required
        />
      </div>

      <div className="form-group">
        <label htmlFor="product-image" className="form-label">
          Product Image (PNG / JPG)
        </label>
        <input
          id="product-image"
          name="image"
          type="file"
          accept="image/*"
          className="form-input"
          onChange={handleFileChange}
        />
        {imagePreview && (
          <div className="form-preview">
            <img src={imagePreview} alt="Product preview" />
          </div>
        )}
      </div>

      <div className="form-actions">
        <Link to="/" className="btn btn--secondary">
          Cancel
        </Link>
        <button type="submit" className="btn btn--primary" disabled={submitting}>
          {submitting ? "Saving..." : submitLabel}
        </button>
      </div>
    </form>
  );
}
