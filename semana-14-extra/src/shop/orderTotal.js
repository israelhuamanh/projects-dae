export const SHIPPING_COST = 1000; // S/ 10.00
export const FREE_SHIPPING_FROM = 20000; // Free shipping from S/ 200.00, inclusive

/**
 * Compute order subtotal, shipping, and total in integer cents using catalog prices only.
 */
export function orderTotal(lines, catalog) {
  let subtotal = 0;

  for (const line of lines) {
    const product = catalog.find((item) => item.id === line.productId);
    if (!product) {
      throw new Error(`Producto desconocido: ${line.productId}`);
    }
    subtotal += product.price * line.qty;
  }

  const shipping =
    subtotal === 0 || subtotal >= FREE_SHIPPING_FROM ? 0 : SHIPPING_COST;

  return {
    subtotal,
    shipping,
    total: subtotal + shipping,
  };
}
