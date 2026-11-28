/**
 * Shared shopping cart context persisted in localStorage across page reloads.
 * Prices displayed here are provisional until the server confirms the order.
 */
import { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";

const CART_STORAGE_KEY = "techstore_cart_v1";

const CartContext = createContext(null);

function readStoredCart() {
  try {
    const raw = window.localStorage.getItem(CART_STORAGE_KEY);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

export function CartProvider({ children }) {
  const [items, setItems] = useState(() => readStoredCart());

  useEffect(() => {
    window.localStorage.setItem(CART_STORAGE_KEY, JSON.stringify(items));
  }, [items]);

  const addItem = useCallback((product, quantity = 1) => {
    const safeQty = Math.max(1, Number.parseInt(quantity, 10) || 1);
    setItems((current) => {
      const existing = current.find((entry) => entry.product.id === product.id);
      if (existing) {
        return current.map((entry) =>
          entry.product.id === product.id
            ? { ...entry, product, quantity: entry.quantity + safeQty }
            : entry
        );
      }
      return [...current, { product, quantity: safeQty }];
    });
  }, []);

  const updateQuantity = useCallback((productId, nextQuantity) => {
    const parsed = Number.parseInt(nextQuantity, 10);
    if (Number.isNaN(parsed) || parsed <= 0) {
      setItems((current) => current.filter((entry) => entry.product.id !== productId));
      return;
    }
    setItems((current) =>
      current.map((entry) =>
        entry.product.id === productId ? { ...entry, quantity: parsed } : entry
      )
    );
  }, []);

  const removeItem = useCallback((productId) => {
    setItems((current) => current.filter((entry) => entry.product.id !== productId));
  }, []);

  const clearCart = useCallback(() => {
    setItems([]);
  }, []);

  const totalItems = useMemo(
    () => items.reduce((acc, entry) => acc + entry.quantity, 0),
    [items]
  );

  const provisionalTotal = useMemo(
    () =>
      items.reduce(
        (acc, entry) => acc + Number(entry.product.price) * entry.quantity,
        0
      ),
    [items]
  );

  const value = useMemo(
    () => ({
      items,
      totalItems,
      provisionalTotal,
      addItem,
      updateQuantity,
      removeItem,
      clearCart,
    }),
    [items, totalItems, provisionalTotal, addItem, updateQuantity, removeItem, clearCart]
  );

  return <CartContext.Provider value={value}>{children}</CartContext.Provider>;
}

export function useCart() {
  const ctx = useContext(CartContext);
  if (!ctx) {
    throw new Error("useCart must be used inside a CartProvider");
  }
  return ctx;
}
