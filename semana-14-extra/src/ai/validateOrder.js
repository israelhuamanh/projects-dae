const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const PHONE_PATTERN = /^9\d{8}$/;

export const PAYMENT_METHODS = ["card", "yape"];

/**
 * Authoritative server-side order validator returning all errors as [{ field, code }].
 */
export function validateOrder(order, catalog) {
  const errors = [];
  const customer = order?.customer ?? {};

  if (typeof customer.name !== "string" || customer.name.trim().length < 3) {
    errors.push({ field: "name", code: "nombre" });
  }
  if (typeof customer.email !== "string" || !EMAIL_PATTERN.test(customer.email.trim())) {
    errors.push({ field: "email", code: "email" });
  }
  if (typeof customer.phone !== "string" || !PHONE_PATTERN.test(customer.phone.trim())) {
    errors.push({ field: "phone", code: "telefono" });
  }
  if (typeof customer.address !== "string" || customer.address.trim().length < 5) {
    errors.push({ field: "address", code: "direccion" });
  }

  const lines = Array.isArray(order?.lines) ? order.lines : [];
  if (lines.length === 0) {
    errors.push({ field: "lines", code: "vacio" });
  } else {
    lines.forEach((line, index) => {
      const field = `lines[${index}]`;
      const product = Array.isArray(catalog)
        ? catalog.find((item) => item.id === line?.productId)
        : undefined;

      if (!product) {
        errors.push({ field, code: "producto" });
        return;
      }

      const qty = line?.qty;
      if (typeof qty !== "number" || !Number.isInteger(qty) || qty < 1) {
        errors.push({ field, code: "cantidad" });
        return;
      }

      if (qty > product.stock) {
        errors.push({ field, code: "stock" });
      }
    });
  }

  if (!PAYMENT_METHODS.includes(order?.payment?.method)) {
    errors.push({ field: "payment", code: "pago" });
  }

  return errors;
}
