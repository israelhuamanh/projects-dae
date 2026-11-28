/**
 * Product service encapsulating all CRUD calls to /products/.
 * Supports optional category filtering and multipart image uploads.
 */
import { apiClient } from "./apiClient";

const RESOURCE = "/catalog/products/";

/**
 * Convert a product payload into FormData when an image File is attached,
 * or return a clean JSON object otherwise.
 * @param {Record<string, unknown>} payload
 */
function serializeProductPayload(payload) {
  if (payload.image instanceof File) {
    const formData = new FormData();
    Object.entries(payload).forEach(([key, value]) => {
      if (value !== undefined && value !== null && value !== "") {
        formData.append(key, value);
      }
    });
    return formData;
  }

  const jsonPayload = { ...payload };
  if (!(jsonPayload.image instanceof File)) {
    delete jsonPayload.image;
  }
  return jsonPayload;
}

export const productService = {
  /**
   * Fetch products, optionally filtered by category ID or search term.
   * Each product includes its nested category object from the API.
   * @param {{ category?: number|string, search?: string }} [params]
   * @param {{ signal?: AbortSignal }} [options]
   */
  async list(params = {}, options = {}) {
    const cleanParams = {};
    if (params.category) {
      cleanParams.category = params.category;
    }
    if (params.search) {
      cleanParams.search = params.search;
    }

    const { data } = await apiClient.get(RESOURCE, {
      params: cleanParams,
      signal: options.signal,
    });
    return data;
  },

  /**
   * Fetch a single product by primary key.
   * @param {number|string} id
   * @param {{ signal?: AbortSignal }} [options]
   */
  async getById(id, options = {}) {
    const { data } = await apiClient.get(`${RESOURCE}${id}/`, {
      signal: options.signal,
    });
    return data;
  },

  /**
   * Create a new product via POST.
   * @param {Record<string, unknown>} payload
   */
  async create(payload) {
    const body = serializeProductPayload(payload);
    const { data } = await apiClient.post(RESOURCE, body);
    return data;
  },

  /**
   * Update an existing product via PATCH.
   * @param {number|string} id
   * @param {Record<string, unknown>} payload
   */
  async update(id, payload) {
    const body = serializeProductPayload(payload);
    const { data } = await apiClient.patch(`${RESOURCE}${id}/`, body);
    return data;
  },

  /**
   * Delete a product by primary key via DELETE.
   * @param {number|string} id
   */
  async remove(id) {
    await apiClient.delete(`${RESOURCE}${id}/`);
    return id;
  },
};
