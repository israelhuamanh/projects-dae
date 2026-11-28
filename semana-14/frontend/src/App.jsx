/**
 * Root React component configuring AuthProvider, CartProvider, and protected store routes.
 */
import { BrowserRouter, Route, Routes } from "react-router-dom";

import { Navbar } from "./components/Navbar/Navbar";
import { ProtectedRoute } from "./components/ProtectedRoute/ProtectedRoute";
import { AuthProvider } from "./context/AuthContext";
import { CartProvider } from "./context/CartContext";
import { CartPage } from "./pages/CartPage/CartPage";
import { CatalogPage } from "./pages/CatalogPage/CatalogPage";
import { LoginPage } from "./pages/LoginPage/LoginPage";
import { MyOrdersPage } from "./pages/MyOrdersPage/MyOrdersPage";
import { ProductCreatePage } from "./pages/ProductCreatePage/ProductCreatePage";
import { ProductDetailPage } from "./pages/ProductDetailPage/ProductDetailPage";
import { ProductEditPage } from "./pages/ProductEditPage/ProductEditPage";

export function AppRoutes() {
  return (
    <AuthProvider>
      <CartProvider>
        <div className="app-shell">
          <Navbar />
          <Routes>
            <Route path="/" element={<CatalogPage />} />
            <Route path="/products/new" element={<ProductCreatePage />} />
            <Route path="/products/:id" element={<ProductDetailPage />} />
            <Route path="/products/:id/edit" element={<ProductEditPage />} />
            <Route path="/cart" element={<CartPage />} />
            <Route path="/login" element={<LoginPage />} />
            <Route
              path="/orders"
              element={
                <ProtectedRoute>
                  <MyOrdersPage />
                </ProtectedRoute>
              }
            />
          </Routes>
          <footer className="footer">
            <div className="container footer__inner">
              <span>TechStore DAE — Lab 14 (Auth Token, Shared Cart & Orders)</span>
              <span>Israel Angel Huaman Huaman · 4-C24-A</span>
            </div>
          </footer>
        </div>
      </CartProvider>
    </AuthProvider>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <AppRoutes />
    </BrowserRouter>
  );
}
