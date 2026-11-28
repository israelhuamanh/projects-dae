import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { AppRoutes } from "../App";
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
  authService: { login: vi.fn(), me: vi.fn(), logout: vi.fn() },
}));
vi.mock("../services/orderService", () => ({
  orderService: { listMyOrders: vi.fn(), createOrder: vi.fn() },
}));

const MOCK_CATEGORIES = [
  { id: 1, name: "Monitors & Components", slug: "monitors-components", description: "GPUs and SSDs", product_count: 1 },
];
const MOCK_PRODUCTS = [
  {
    id: 9,
    name: "NVIDIA GeForce RTX 4070 Super 12GB",
    description: "12GB GDDR6X GPU",
    price: "629.00",
    stock: 1,
    image: "",
    category: MOCK_CATEGORIES[0],
  },
];

describe("TechStore DAE Lab 14 — Auth, Shared Cart & Orders", () => {
  beforeEach(() => {
    vi.clearAllMocks();
    window.localStorage.clear();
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

  it("adds product to shared cart, updates navbar counter, and persists in localStorage", async () => {
    const user = userEvent.setup();
    render(
      <MemoryRouter initialEntries={["/"]}>
        <AppRoutes />
      </MemoryRouter>
    );

    await screen.findByText("NVIDIA GeForce RTX 4070 Super 12GB");
    await user.click(screen.getByRole("button", { name: /Add to Cart/i }));

    expect(screen.getByTestId("cart-counter")).toHaveTextContent("1");
    const saved = JSON.parse(window.localStorage.getItem("techstore_cart_v1"));
    expect(saved).toHaveLength(1);
    expect(saved[0].product.id).toBe(9);
  });

  it("logs in via LoginPage, stores token, and shows user in Navbar", async () => {
    const user = userEvent.setup();
    authService.login.mockResolvedValueOnce({
      token: "test-token-123",
      user: { id: 2, username: "cliente_israel", full_name: "Israel Huaman" },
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
    expect(window.localStorage.getItem("techstore_auth_token")).toBe("test-token-123");
  });

  it("shows provisional total in CartPage and displays server 409 error on out-of-stock", async () => {
    const user = userEvent.setup();
    window.localStorage.setItem("techstore_auth_token", "tok-1");
    window.localStorage.setItem(
      "techstore_auth_user",
      JSON.stringify({ id: 2, username: "cliente_israel", full_name: "Israel Huaman" })
    );
    window.localStorage.setItem(
      "techstore_cart_v1",
      JSON.stringify([{ product: MOCK_PRODUCTS[0], quantity: 1 }])
    );
    orderService.createOrder.mockRejectedValueOnce({
      response: {
        status: 409,
        data: { detail: "Insufficient stock for 'NVIDIA GeForce RTX 4070 Super 12GB': requested 1, available 0." },
      },
    });

    render(
      <MemoryRouter initialEntries={["/cart"]}>
        <AppRoutes />
      </MemoryRouter>
    );

    expect(screen.getByRole("note")).toHaveTextContent(/Provisional total/i);
    await user.click(screen.getByRole("button", { name: /Confirm Order/i }));

    await waitFor(() => {
      expect(screen.getByRole("alert")).toHaveTextContent(/Insufficient stock/i);
    });
  });
});
