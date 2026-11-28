# Semana 14 — Componentes de una Aplicación de Comercio Electrónico (TechStore DAE)

**Curso:** Desarrollo de Aplicaciones Empresariales (DAE) — Sección `4-C24-A`  
**Docente:** Michael Montgomery Rosell  
**Estudiante:** Israel Angel Huaman Huaman  
**Repositorio:** `https://github.com/israelhuamanh/projects-dae/tree/main/semana-14`

---

## 1. Dónde vive el carrito y por qué ahí
El carrito vive en el **cliente React** mediante `CartContext` (`src/context/CartContext.jsx`) sincronizado con **`localStorage`** (`techstore_cart_v1`).
- **Por qué ahí:** Permite compartir exactamente el mismo estado entre todas las pantallas (Catálogo, Detalle, Cabecera con contador y Carrito) y sobrevivir a recargas (`F5`) sin exigir sesión iniciada ni generar escrituras innecesarias en la base de datos por cada clic antes de confirmar la compra.
- **Frontera de seguridad:** El total mostrado en el carrito es explícitamente **provisional**; al confirmar el pedido (`POST /api/orders/`), el servidor Django recalcula el total con los precios reales del catálogo y valida/descuenta el stock de forma atómica (`transaction.atomic()` + `select_for_update()`).

## 2. Cómo levantar ambos proyectos

```bash
# Backend (Django + DRF en http://127.0.0.1:8000)
cd semana-14/backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_catalog
python manage.py seed_store_users    # Crea cliente_israel y cliente_demo
python manage.py runserver 127.0.0.1:8000

# Frontend (React + Vite en http://127.0.0.1:5173)
cd semana-14/frontend
npm install
npm run dev
```

## 3. Pruebas automatizadas
```bash
cd semana-14/backend && python3 manage.py test catalog orders -v 2
cd semana-14/frontend && npm test
```
