/**
 * Pure catalog filter combining case-insensitive query, category, and maxPrice (in cents).
 */
export function filterProducts(
  products,
  { query = "", category = "all", maxPrice = null } = {}
) {
  const normalizedQuery = typeof query === "string" ? query.trim().toLowerCase() : "";
  const normalizedCategory = typeof category === "string" ? category.trim() : "all";

  return products.filter((product) => {
    const matchesQuery =
      normalizedQuery === "" ||
      product.name.toLowerCase().includes(normalizedQuery);
    const matchesCategory =
      normalizedCategory === "" ||
      normalizedCategory === "all" ||
      product.category === normalizedCategory;
    const matchesPrice =
      maxPrice === null || maxPrice === undefined || product.price <= maxPrice;

    return matchesQuery && matchesCategory && matchesPrice;
  });
}
