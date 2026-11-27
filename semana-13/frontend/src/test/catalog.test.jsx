import { render, screen, waitFor } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { MemoryRouter } from "react-router-dom";
import { beforeEach, describe, expect, it, vi } from "vitest";

import { AppRoutes } from "../App";
import { categoryService } from "../services/categoryService";
import { productService } from "../services/productService";

vi.mock("../services/categoryService", () => ({
  categoryService: {
    list: vi.fn(),
    getById: vi.fn(),
    create: vi.fn(),
    update: vi.fn(),
    remove: vi.fn(),
  },
}));

vi.mock("../services/productService", () => ({
  productService: {
    list: vi.fn(),
    getById: vi.fn(),
    create: vi.fn(),
    update: vi.fn(),
    remove: vi.fn(),
  },
}));

const MOCK_CATEGORIES = [
  {
    id: 1,
    name: "Laptops & Workstations",
    slug: "laptops-workstations",
    description: "Ultrabooks and workstations.",
    product_count: 1,
  },
  {
    id: 2,
    name: "Peripherals & Audio",
    slug: "peripherals-audio",
    description: "Keyboards and audio gear.",
    product_count: 1,
  },
];

const MOCK_PRODUCTS = [
  {
    id: 10,
    name: "ZenBook Pro 14 OLED",
    description: "OLED developer laptop.",
    price: "1499.00",
    stock: 12,
    image: "http://127.0.0.1:8000/media/products/zenbook_pro_14.png",
    category: MOCK_CATEGORIES[0],
  },
  {
    id: 11,
    name: "Keychron Q1 Pro",
    description: "Aluminum wireless mechanical keyboard.",
    price: "199.00",
    stock: 24,
    image: "http://127.0.0.1:8000/media/products/keychron_q1_pro.png",
    category: MOCK_CATEGORIES[1],
  },
];

describe("TechStore DAE Catalog Frontend", () => {
  beforeEach(() => {
    vi.clearAllMocks();
    categoryService.list.mockResolvedValue(MOCK_CATEGORIES);
    productService.list.mockResolvedValue(MOCK_PRODUCTS);
  });

  it("renders loading state and then displays products with nested categories", async () => {
    render(
      <MemoryRouter initialEntries={["/"]}>
        <AppRoutes />
      </MemoryRouter>
    );

    expect(
      screen.getByText(/Loading catalog products from API/i)
    ).toBeInTheDocument();

    expect(await screen.findByText("ZenBook Pro 14 OLED")).toBeInTheDocument();
    expect(screen.getByText("Keychron Q1 Pro")).toBeInTheDocument();
    expect(screen.getAllByText("Laptops & Workstations").length).toBeGreaterThan(0);
    expect(productService.list).toHaveBeenCalledTimes(1);
  });

  it("shows error state when API request fails", async () => {
    productService.list.mockRejectedValueOnce(new Error("API offline"));

    render(
      <MemoryRouter initialEntries={["/"]}>
        <AppRoutes />
      </MemoryRouter>
    );

    expect(await screen.findByRole("alert")).toHaveTextContent(/API offline/i);
  });

  it("filters products dynamically by category fetched from the API", async () => {
    const user = userEvent.setup();
    productService.list
      .mockResolvedValueOnce(MOCK_PRODUCTS)
      .mockResolvedValueOnce([MOCK_PRODUCTS[1]]);

    render(
      <MemoryRouter initialEntries={["/"]}>
        <AppRoutes />
      </MemoryRouter>
    );

    await screen.findByText("ZenBook Pro 14 OLED");

    const filterBtn = screen.getByRole("button", {
      name: /Peripherals & Audio/i,
    });
    await user.click(filterBtn);

    await waitFor(() => {
      expect(productService.list).toHaveBeenLastCalledWith(
        { category: "2" },
        expect.objectContaining({ signal: expect.any(AbortSignal) })
      );
    });

    expect(screen.queryByText("ZenBook Pro 14 OLED")).not.toBeInTheDocument();
    expect(screen.getByText("Keychron Q1 Pro")).toBeInTheDocument();
  });

  it("deletes a product via productService and updates UI without reloading", async () => {
    const user = userEvent.setup();
    productService.remove.mockResolvedValueOnce(10);

    render(
      <MemoryRouter initialEntries={["/"]}>
        <AppRoutes />
      </MemoryRouter>
    );

    await screen.findByText("ZenBook Pro 14 OLED");
    const deleteButtons = screen.getAllByRole("button", { name: /^Delete$/i });
    await user.click(deleteButtons[0]);

    await waitFor(() => {
      expect(productService.remove).toHaveBeenCalledWith(10);
    });

    expect(screen.queryByText("ZenBook Pro 14 OLED")).not.toBeInTheDocument();
    expect(screen.getByText("Keychron Q1 Pro")).toBeInTheDocument();
  });

  it("creates a new product via controlled form and navigates back to catalog", async () => {
    const user = userEvent.setup();
    productService.create.mockResolvedValueOnce({
      id: 12,
      name: "Sony WH-1000XM5",
      description: "ANC studio headset.",
      price: "349.00",
      stock: 15,
      category: MOCK_CATEGORIES[1],
    });

    render(
      <MemoryRouter initialEntries={["/products/new"]}>
        <AppRoutes />
      </MemoryRouter>
    );

    await screen.findByRole("option", { name: "Peripherals & Audio" });

    await user.type(screen.getByLabelText(/Product Name/i), "Sony WH-1000XM5");
    await user.selectOptions(screen.getByLabelText(/Category/i), "2");
    await user.type(screen.getByLabelText(/Price/i), "349");
    await user.clear(screen.getByLabelText(/Stock Quantity/i));
    await user.type(screen.getByLabelText(/Stock Quantity/i), "15");
    await user.type(
      screen.getByLabelText(/Description/i),
      "ANC studio headset."
    );

    await user.click(screen.getByRole("button", { name: /Create Product/i }));

    await waitFor(() => {
      expect(productService.create).toHaveBeenCalledWith(
        expect.objectContaining({
          name: "Sony WH-1000XM5",
          category_id: 2,
          price: "349.00",
          stock: 15,
        })
      );
    });

    expect(
      await screen.findByText(/Technology Store Catalog/i)
    ).toBeInTheDocument();
  });
});
