/**
 * Reusable status UI handling the loading, error, and empty states of API requests.
 */
export function StatusBanner({ state, message, onRetry }) {
  if (state === "loading") {
    return (
      <div className="status-loading" role="status" aria-live="polite">
        <div className="spinner" aria-hidden="true" />
        <p className="status-loading__text">
          {message || "Loading catalog products from API..."}
        </p>
        <div className="skeleton-grid" aria-hidden="true">
          {[1, 2, 3].map((slot) => (
            <div key={slot} className="skeleton-card">
              <div className="skeleton-card__img" />
              <div className="skeleton-card__line skeleton-card__line--lg" />
              <div className="skeleton-card__line" />
              <div className="skeleton-card__line skeleton-card__line--sm" />
            </div>
          ))}
        </div>
      </div>
    );
  }

  if (state === "error") {
    return (
      <div className="status-banner status-banner--error" role="alert">
        <div>
          <strong>Could not complete request</strong>
          <p>{message}</p>
        </div>
        {onRetry && (
          <button type="button" className="btn btn--primary" onClick={onRetry}>
            Retry
          </button>
        )}
      </div>
    );
  }

  return (
    <div className="status-banner status-banner--empty" role="status">
      <p>{message || "No products found for this category."}</p>
    </div>
  );
}
