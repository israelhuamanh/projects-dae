# Semana 13 — Estructura de una Aplicación de Comercio Electrónico (TechStore DAE)

**Curso:** Desarrollo de Aplicaciones Empresariales (DAE) — Sección `4-C24-A`  
**Docente:** Michael Montgomery Rosell  
**Estudiante:** Israel Angel Huaman Huaman  
**Repositorio:** `https://github.com/israelhuamanh/projects-dae/tree/main/semana-13`

---

## 1. Reparto entre Servidor (Django) y Cliente (ReactJS)

La aplicación se divide en dos proyectos desacoplados que se comunican exclusivamente mediante JSON/multipart sobre HTTP REST con política CORS estricta:

| Capa | Carpeta | Responsabilidad principal |
| :--- | :--- | :--- |
| **Servidor (Backend)** | `semana-13/backend/` | Persistencia en SQLite (`Category`, `Product`), almacenamiento y servicio de imágenes (`MEDIA_URL`), panel Django Admin con listados/filtros, serialización anidada en una sola petición (`ProductSerializer` + `CategorySummarySerializer`) y endpoints RESTful CRUD (`DefaultRouter`). |
| **Cliente (Frontend)** | `semana-13/frontend/` | Interfaz SPA en React 19 + Vite + React Router. Todo consumo HTTP está encapsulado en `src/services/` (`apiClient.js`, `productService.js`, `categoryService.js`). Ningún componente llama a Axios directamente. Maneja los 3 estados de petición (carga, datos, error), filtrado dinámico por categoría y CRUD sin recargar la página. |

---

## 2. Cómo levantar ambos proyectos

### Paso 1: Levantar el Backend (Django + DRF en puerto `8000`)

```bash
cd semana-13/backend
python3 -m venv .venv
source .venv/bin/activate          # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_catalog      # Crea superusuario admin/admin123, 3 categorías y 9 productos con imagen
python manage.py runserver 127.0.0.1:8000
```

Endpoints principales:
- API Productos (categoría anidada): `http://127.0.0.1:8000/api/catalog/products/`
- API Filtrado por categoría: `http://127.0.0.1:8000/api/catalog/products/?category=1`
- API Categorías: `http://127.0.0.1:8000/api/catalog/categories/`
- Django Admin: `http://127.0.0.1:8000/admin/` (`admin` / `admin123`)

### Paso 2: Levantar el Frontend (React + Vite en puerto `5173`)

En una segunda terminal:

```bash
cd semana-13/frontend
npm install
npm run dev
```

Abrir en el navegador: `http://127.0.0.1:5173`

---

## 3. Ejecución de pruebas automatizadas

```bash
# Backend (Django APITestCase — 6 pruebas, incluye assertNumQueries(1))
cd semana-13/backend && python3 manage.py test catalog -v 2

# Frontend (Vitest + Testing Library — 5 pruebas)
cd semana-13/frontend && npm test
```
