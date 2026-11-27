/**
 * Custom hook managing the catalog product list, category filtering,
 * the three request states (loading, data, error), and in-place deletion.
 */
import { useCallback, useEffect, useState } from "react";

import { extractApiError } from "../services/apiClient";
import { productService } from "../services/productService";

export function useCatalog(selectedCategoryId = "") {
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [deletingId, setDeletingId] = useState(null);
  const [reloadToken, setReloadToken] = useState(0);

  const retry = useCallback(() => {
    setReloadToken((prev) => prev + 1);
  }, []);

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setError("");

    const params = selectedCategoryId ? { category: selectedCategoryId } : {};

    productService
      .list(params, { signal: controller.signal })
      .then((data) => {
        setProducts(data);
        setLoading(false);
      })
      .catch((err) => {
        const message = extractApiError(err);
        if (message) {
          setError(message);
          setLoading(false);
        }
      });

    return () => controller.abort();
  }, [selectedCategoryId, reloadToken]);

  const deleteProduct = useCallback(async (productId) => {
    setDeletingId(productId);
    setError("");
    try {
      await productService.remove(productId);
      setProducts((current) => current.filter((item) => item.id !== productId));
      return true;
    } catch (err) {
      setError(extractApiError(err));
      return false;
    } finally {
      setDeletingId(null);
    }
  }, []);

  return {
    products,
    loading,
    error,
    deletingId,
    deleteProduct,
    retry,
  };
}
