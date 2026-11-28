/**
 * Category service encapsulating all CRUD calls to /categories/.
 * Components never invoke Axios directly.
 */
import { apiClient } from "./apiClient";

const RESOURCE = "/catalog/categories/";

export const categoryService = {
  /**
   * Fetch all categories from the catalog API.
   * @param {{ signal?: AbortSignal }} [options]
   */
  async list(options = {}) {
    const { data } = await apiClient.get(RESOURCE, {
      signal: options.signal,
    });
    return data;
  },

  /**
   * Fetch a single category by primary key.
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
   * Create a new category.
   * @param {{ name: string, description?: string }} payload
   */
  async create(payload) {
    const { data } = await apiClient.post(RESOURCE, payload);
    return data;
  },

  /**
   * Update an existing category.
   * @param {number|string} id
   * @param {{ name?: string, description?: string }} payload
   */
  async update(id, payload) {
    const { data } = await apiClient.patch(`${RESOURCE}${id}/`, payload);
    return data;
  },

  /**
   * Delete a category by primary key.
   * @param {number|string} id
   */
  async remove(id) {
    await apiClient.delete(`${RESOURCE}${id}/`);
    return id;
  },
};
