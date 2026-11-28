/**
 * Custom hook that loads categories from the API through categoryService.
 */
import { useEffect, useState } from "react";

import { extractApiError } from "../services/apiClient";
import { categoryService } from "../services/categoryService";

export function useCategories() {
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();
    setLoading(true);
    setError("");

    categoryService
      .list({ signal: controller.signal })
      .then((data) => {
        setCategories(data);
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
  }, []);

  return { categories, loading, error };
}
