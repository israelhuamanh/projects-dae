/**
 * Order service encapsulating protected /orders/ endpoints.
 */
import { apiClient } from "./apiClient";

export const orderService = {
  async listMyOrders(options = {}) {
    const { data } = await apiClient.get("/orders/", {
      signal: options.signal,
    });
    return data;
  },

  async createOrder(items) {
    const payload = {
      items: items.map((item) => ({
        product_id: item.product.id,
        quantity: item.quantity,
      })),
    };
    const { data } = await apiClient.post("/orders/", payload);
    return data;
  },
};
