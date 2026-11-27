/**
 * Dynamic category filter bar populated exclusively from the Django REST API.
 */
export function CategoryFilter({
  categories,
  selectedCategoryId,
  onSelectCategory,
  loading,
}) {
  return (
    <section className="filter-bar" aria-label="Filter products by category">
      <div className="filter-bar__header">
        <span className="filter-bar__label">Filter by category:</span>
        {loading && <span className="filter-bar__hint">Loading categories...</span>}
      </div>

      <div className="filter-bar__pills" role="group" aria-label="Category options">
        <button
          type="button"
          className={`filter-pill${selectedCategoryId === "" ? " filter-pill--active" : ""}`}
          onClick={() => onSelectCategory("")}
        >
          All Categories
        </button>

        {categories.map((category) => {
          const isSelected = String(selectedCategoryId) === String(category.id);
          return (
            <button
              key={category.id}
              type="button"
              className={`filter-pill${isSelected ? " filter-pill--active" : ""}`}
              onClick={() => onSelectCategory(String(category.id))}
              title={category.description}
            >
              <span>{category.name}</span>
              {typeof category.product_count === "number" && (
                <span className="filter-pill__count">{category.product_count}</span>
              )}
            </button>
          );
        })}
      </div>
    </section>
  );
}
