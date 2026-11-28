import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { AppRoutes } from "../App";
import { tokenStore } from "../services/apiClient";
import { authService } from "../services/authService";
import { categoryService } from "../services/categoryService";
import { orderService } from "../services/orderService";
import { productService } from "../services/productService";

vi.mock("../services/categoryService", () => ({
  categoryService: { list: vi.fn() },
}));
vi.mock("../services/productService", () => ({
  productService: { list: vi.fn(), getById: vi.fn(), create: vi.fn(), update: vi.fn(), remove: vi.fn() },
}));
vi.mock("../services/authService", () => ({
  authService: { login: vi.fn(), me: vi.fn(), logout: vi.fn(), hasSession: vi.fn() },
}));
vi.mock("../services/orderService", () => ({
  orderService: { listMyOrders: vi.fn(), createOrder: vi.fn() },
}));

const MOCK_CATEGORIES = [
  { id: 1, name: "Monitors & Components", slug: "monitors-components", description: "GPUs", product_count: 1 },
];
const MOCK_PRODUCTS = [
  {
    id: 9,
    name: "NVIDIA GeForce RTX 4070 Super 12GB",
    description: "12GB GDDR6X GPU",
    price: "629.00",
    stock: 2,
    image: "",
    category: MOCK_CATEGORIES[0],
  },
];

describe("TechStore DAE Lab 15 — JWT Security & Centralized Token Store", () => {
  beforeEach(() => {
    vi.clearAllMocks();
    window.localStorage.clear();
    window.sessionStorage.clear();
    tokenStore.clear();
    authService.hasSession.mockReturnValue(false);
    categoryService.list.mockResolvedValue(MOCK_CATEGORIES);
    productService.list.mockResolvedValue(MOCK_PRODUCTS);
  });

  it("redirects unauthenticated user from /orders to /login", async () => {
    render(
      <MemoryRouter initialEntries={["/orders"]}>
        <AppRoutes />
      </MemoryRouter>
    );

    expect(await screen.findByText(/Sign In to TechStore DAE/i)).toBeInTheDocument();
  });

  it("logs in via SimpleJWT authService and shows user in Navbar without exposing token", async () => {
    const user = userEvent.setup();
    authService.login.mockImplementationOnce(async () => {
      authService.hasSession.mockReturnValue(true);
      return { user: { id: 2, username: "cliente_israel", full_name: "Israel Huaman" } };
    });

    render(
      <MemoryRouter initialEntries={["/login"]}>
        <AppRoutes />
      </MemoryRouter>
    );

    await user.type(screen.getByLabelText(/Username/i), "cliente_israel");
    await user.type(screen.getByLabelText(/Password/i), "TechStore2026!");
    await user.click(screen.getByRole("button", { name: /^Sign In$/i }));

    expect(await screen.findByTestId("navbar-user")).toHaveTextContent("Israel Huaman");
  });

  it("centralizes token storage inside apiClient.tokenStore", () => {
    tokenStore.setTokens({ access: "acc-123", refresh: "ref-456" });
    expect(tokenStore.getAccess()).toBe("acc-123");
    expect(tokenStore.getRefresh()).toBe("ref-456");
    tokenStore.clear();
    expect(tokenStore.getAccess()).toBe("");
    expect(tokenStore.getRefresh()).toBe("");
  });
});
