/**
 * Root React component configuring client-side routes for the e-commerce app.
 */
import { BrowserRouter, Route, Routes } from "react-router-dom";

import { Navbar } from "./components/Navbar/Navbar";
import { CatalogPage } from "./pages/CatalogPage/CatalogPage";
import { ProductCreatePage } from "./pages/ProductCreatePage/ProductCreatePage";
import { ProductEditPage } from "./pages/ProductEditPage/ProductEditPage";

export function AppRoutes() {
  return (
    <div className="app-shell">
      <Navbar />
      <Routes>
        <Route path="/" element={<CatalogPage />} />
        <Route path="/products/new" element={<ProductCreatePage />} />
        <Route path="/products/:id/edit" element={<ProductEditPage />} />
      </Routes>
      <footer className="footer">
        <div className="container footer__inner">
          <span>TechStore DAE — Lab 13 (Django REST Framework + ReactJS)</span>
          <span>Israel Angel Huaman Huaman · 4-C24-A</span>
        </div>
      </footer>
    </div>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <AppRoutes />
    </BrowserRouter>
  );
}
