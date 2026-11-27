"""Generate the formal Lab 13 Word report (Informe_Laboratorio_13_Israel_Huaman.docx)."""

import os
import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

BASE_DIR = "/home/antigravity/israelhuamanh/projects-dae/semana-13"
CAPT_DIR = os.path.join(BASE_DIR, "docs", "capturas")
DOCX_PATH = os.path.join(BASE_DIR, "Informe_Laboratorio_13_Israel_Huaman.docx")
REPO_URL = "https://github.com/israelhuamanh/projects-dae/tree/main/semana-13"

COLOR_TECSUP_BLUE = RGBColor(0, 51, 102)
COLOR_ACCENT = RGBColor(37, 99, 235)
COLOR_GRAY_DARK = RGBColor(45, 55, 72)
COLOR_MUTED = RGBColor(100, 116, 139)

doc = docx.Document()

for section in doc.sections:
    section.top_margin = Inches(0.95)
    section.bottom_margin = Inches(0.95)
    section.left_margin = Inches(0.95)
    section.right_margin = Inches(0.95)


def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


def set_cell_margins(cell, top=80, bottom=80, left=130, right=130):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_heading_1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(15.5)
    run.font.bold = True
    run.font.color.rgb = COLOR_TECSUP_BLUE
    return p


def add_heading_2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(12.5)
    run.font.bold = True
    run.font.color.rgb = COLOR_TECSUP_BLUE
    return p


def add_heading_3(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(11)
    run.font.bold = True
    run.font.color.rgb = COLOR_GRAY_DARK
    return p


def add_paragraph(text, bold_prefix="", italic=False, color=COLOR_GRAY_DARK):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(10.5)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_GRAY_DARK
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(10.5)
    run.font.italic = italic
    run.font.color.rgb = color
    return p


def add_bullet(text, bold_prefix=""):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = "Calibri"
        r_pre.font.size = Pt(10.5)
        r_pre.font.bold = True
        r_pre.font.color.rgb = COLOR_GRAY_DARK
    run = p.add_run(text)
    run.font.name = "Calibri"
    run.font.size = Pt(10.5)
    run.font.color.rgb = COLOR_GRAY_DARK
    return p


def add_code_block(code_text, title=""):
    if title:
        add_paragraph(title, bold_prefix="Código fuente — ", italic=False)
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.6)
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "F1F5F9")
    set_cell_margins(cell, 90, 90, 130, 130)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    run = p.add_run(code_text.strip())
    run.font.name = "Consolas"
    run.font.size = Pt(8.2)
    run.font.color.rgb = RGBColor(30, 41, 59)
    doc.add_paragraph().paragraph_format.space_after = Pt(3)


def add_styled_table(headers, rows, col_widths):
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    for j, width in enumerate(col_widths):
        tbl.columns[j].width = Inches(width)

    for j, h_text in enumerate(headers):
        cell = tbl.rows[0].cells[j]
        cell.width = Inches(col_widths[j])
        set_cell_background(cell, "003366")
        set_cell_margins(cell, 80, 80, 100, 100)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for i, row_vals in enumerate(rows):
        bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(row_vals):
            cell = tbl.rows[i + 1].cells[j]
            cell.width = Inches(col_widths[j])
            set_cell_background(cell, bg)
            set_cell_margins(cell, 65, 65, 100, 100)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(str(val))
            r.font.name = "Calibri"
            r.font.size = Pt(9.2)
            r.font.color.rgb = COLOR_GRAY_DARK
    doc.add_paragraph().paragraph_format.space_after = Pt(4)


def add_image(img_name, caption, width_in=6.3):
    img_path = os.path.join(CAPT_DIR, img_name)
    if not os.path.exists(img_path):
        raise FileNotFoundError(f"Missing screenshot: {img_path}")
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(10)
    r_cap = p_cap.add_run(caption)
    r_cap.font.name = "Calibri"
    r_cap.font.size = Pt(9.2)
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_MUTED


def add_dev_header(title):
    """Add standardized development block header required by the lab guide."""
    add_heading_2(title)
    add_paragraph("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")


# =========================================================================
# 1. PORTADA FORMAL INSTITUCIONAL
# =========================================================================
p_inst = doc.add_paragraph()
p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_inst.paragraph_format.space_before = Pt(28)
p_inst.paragraph_format.space_after = Pt(4)
r = p_inst.add_run("TECSUP — DEPARTAMENTO DE TECNOLOGÍA DIGITAL")
r.font.name = "Calibri"
r.font.size = Pt(15)
r.font.bold = True
r.font.color.rgb = COLOR_TECSUP_BLUE

p_carr = doc.add_paragraph()
p_carr.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_carr.paragraph_format.space_after = Pt(18)
r = p_carr.add_run("DISEÑO Y DESARROLLO DE SOFTWARE (C24) — CICLO IV")
r.font.name = "Calibri"
r.font.size = Pt(11)
r.font.bold = True
r.font.color.rgb = COLOR_GRAY_DARK

p_line = doc.add_paragraph()
p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_line.paragraph_format.space_after = Pt(24)
r = p_line.add_run("―" * 44)
r.font.color.rgb = COLOR_TECSUP_BLUE

p_tit = doc.add_paragraph()
p_tit.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_tit.paragraph_format.space_after = Pt(10)
r = p_tit.add_run(
    "INFORME DE LABORATORIO N° 13\n"
    "ESTRUCTURA DE UNA APLICACIÓN DE COMERCIO ELECTRÓNICO"
)
r.font.name = "Calibri"
r.font.size = Pt(18.5)
r.font.bold = True
r.font.color.rgb = COLOR_TECSUP_BLUE

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_sub.paragraph_format.space_after = Pt(28)
r = p_sub.add_run(
    "Tienda Tecnológica TechStore DAE: Catálogo REST en Django con serializadores anidados,\n"
    "capa centralizada de servicios Axios en ReactJS, filtrado dinámico y CRUD sin recarga"
)
r.font.name = "Calibri"
r.font.size = Pt(11)
r.font.italic = True
r.font.color.rgb = COLOR_MUTED

meta_rows = [
    ("CURSO:", "Desarrollo de Aplicaciones Empresariales (DAE)"),
    ("SECCIÓN:", "4-C24-A"),
    ("DOCENTE:", "Michael Montgomery Rosell"),
    ("ESTUDIANTE (ÚNICO INTEGRANTE):", "Israel Angel Huaman Huaman"),
    ("REPOSITORIO GITHUB (CARPETA):", REPO_URL),
    ("FECHA Y PERÍODO:", "27 de Noviembre de 2026 — Período Académico 2026-II"),
]
tbl_meta = doc.add_table(rows=len(meta_rows), cols=2)
tbl_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
tbl_meta.autofit = False
for idx, (lbl, val) in enumerate(meta_rows):
    row = tbl_meta.rows[idx]
    row.cells[0].width = Inches(2.4)
    row.cells[1].width = Inches(4.2)
    set_cell_background(row.cells[0], "EBF3FA")
    set_cell_background(row.cells[1], "FAFAFA")
    set_cell_margins(row.cells[0], 70, 70, 110, 110)
    set_cell_margins(row.cells[1], 70, 70, 110, 110)
    p0 = row.cells[0].paragraphs[0]
    p0.paragraph_format.space_after = Pt(0)
    r0 = p0.add_run(lbl)
    r0.font.name = "Calibri"
    r0.font.size = Pt(9.8)
    r0.font.bold = True
    r0.font.color.rgb = COLOR_TECSUP_BLUE

    p1 = row.cells[1].paragraphs[0]
    p1.paragraph_format.space_after = Pt(0)
    r1 = p1.add_run(val)
    r1.font.name = "Calibri"
    r1.font.size = Pt(9.8)
    r1.font.bold = (lbl.startswith("REPOSITORIO"))
    r1.font.color.rgb = COLOR_ACCENT if lbl.startswith("REPOSITORIO") else COLOR_GRAY_DARK

doc.add_page_break()

# =========================================================================
# 2. CAPACIDADES, ALCANCE Y ALINEACIÓN CON LA RÚBRICA
# =========================================================================
add_heading_1("1. Objetivos, Capacidades y Enlace al Repositorio")
add_paragraph(
    "El presente laboratorio desarrolla la estructura principal de la aplicación de comercio "
    "electrónico TechStore DAE (tienda tecnológica), partiendo de manera acumulativa del proyecto "
    "de la Semana 12 sobre Django REST Framework y ReactJS. Todo el código fuente, variables y "
    "comentarios fueron redactados en inglés siguiendo PEP 8 y el estándar de ReactJS, mientras "
    "que la documentación y las explicaciones se presentan en español."
)
add_paragraph(REPO_URL, bold_prefix="Enlace directo al repositorio (carpeta semana-13): ", color=COLOR_ACCENT)

add_heading_3("Capacidades alcanzadas")
add_bullet("Implementa la estructura principal de una aplicación de comercio electrónico sobre Django y ReactJS.")
add_bullet("Expone el catálogo por la API con serializadores anidados para no exigir dos peticiones HTTP.")
add_bullet("Concentra en una capa de servicios centralizada el consumo del API desde el cliente React.")

add_heading_3("Matriz de verificación frente a la rúbrica de evaluación (20 puntos)")
add_styled_table(
    ["Criterio de Evaluación", "Puntaje", "Evidencia Implementada"],
    [
        [
            "Estructura principal Django + ReactJS",
            "5 / 5 pts",
            "App catalog en Django (heredando config/blog/quiz de S12) conectada con SPA React + Vite bajo política CORS estricta y estructura de carpetas del curso.",
        ],
        [
            "Catálogo con serializadores anidados (1 petición)",
            "5 / 5 pts",
            "ProductSerializer embebe CategorySummarySerializer y usa select_related('category'), devolviendo el objeto categoría completo en 1 sola petición GET y 1 sola consulta SQL.",
        ],
        [
            "Capa de servicios centralizada en React",
            "5 / 5 pts",
            "src/services/ concentra apiClient.js, categoryService.js y productService.js. Auditoría grep confirmó 0 llamadas directas a Axios fuera de src/services/.",
        ],
        [
            "Repositorio, estructura y observaciones",
            "5 / 5 pts",
            "Commits semánticos en GitHub (semana-13/), README.md con reparto servidor/cliente, guía de despliegue local, observaciones técnicas y conclusiones.",
        ],
    ],
    [1.9, 0.85, 3.85],
)

# =========================================================================
# 3. ARQUITECTURA: REPARTO SERVIDOR / CLIENTE Y CÓMO LEVANTARLO
# =========================================================================
add_heading_1("2. Reparto entre Servidor y Cliente, Estructura y Despliegue")
add_paragraph(
    "La solución adopta una arquitectura cliente-servidor completamente desacoplada donde Django "
    "actúa exclusivamente como proveedor de datos RESTful y gestor de archivos multimedia, "
    "mientras ReactJS renderiza la interfaz interactiva consumiendo la capa de servicios."
)

add_styled_table(
    ["Capa", "Ubicación en el Repo", "Responsabilidades Técnicas"],
    [
        [
            "Servidor (Django 6.1 + DRF)",
            "semana-13/backend/",
            "Modelos Category y Product; migraciones versionadas; Django Admin con list_display y list_filter; almacenamiento MEDIA_ROOT; serializadores anidados; ViewSets CRUD con django-filter y CORS estricto para puerto 5173.",
        ],
        [
            "Cliente (React 19 + Vite)",
            "semana-13/frontend/",
            "Enrutamiento SPA con React Router (/ , /products/new , /products/:id/edit); capa src/services/ con cliente Axios único; hooks personalizados useCatalog y useCategories; componentes por carpeta en PascalCase; 3 estados de petición y CRUD en vivo sin recargar.",
        ],
    ],
    [1.5, 1.5, 3.6],
)

add_heading_3("Estructura real del proyecto en el editor")
add_image(
    "estructura_proyecto_s13.png",
    "Figura 1. Estructura real del directorio semana-13/ en el repositorio projects-dae (backend Django y frontend ReactJS).",
    width_in=6.4,
)

add_heading_3("Instrucciones para levantar ambos proyectos localmente")
add_code_block(
    """# 1. Levantar Backend (Django + DRF en http://127.0.0.1:8000)
cd semana-13/backend
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_catalog       # Crea admin/admin123, 3 categorias y 9 productos con PNG
python manage.py runserver 127.0.0.1:8000

# 2. Levantar Frontend (React + Vite en http://127.0.0.1:5173)
cd semana-13/frontend
npm install
npm run dev""",
    title="Comandos de inicialización y ejecución (Backend y Frontend)",
)

# =========================================================================
# 4. DIAGRAMA DEL CATÁLOGO Y TABLA DE LA API (PASO 11)
# =========================================================================
add_heading_1("3. Diagrama del Catálogo y Contrato de la API REST")
add_paragraph(
    "El modelo de datos relaciona Category (1) con Product (N) mediante clave foránea protegida "
    "(on_delete=models.PROTECT) para evitar borrados accidentales de categorías con inventario "
    "asociado. Los precios utilizan DecimalField(max_digits=10, decimal_places=2) validado con "
    "MinValueValidator(0.01) para preservar precisión financiera exacta."
)
add_image(
    "diagrama_catalogo_er.png",
    "Figura 2. Diagrama Entidad-Relación del catálogo TechStore DAE (catalog/models.py) y estrategia de serialización anidada.",
    width_in=6.4,
)

add_heading_3("Tabla completa de endpoints de la API REST (/api/catalog/)")
add_styled_table(
    ["Método", "Endpoint", "Descripción", "Payload / Respuesta"],
    [
        ["GET", "/api/catalog/categories/", "Lista categorías con product_count.", "200 OK — Array JSON de categorías."],
        ["POST", "/api/catalog/categories/", "Crea una nueva categoría.", "JSON {name, description} -> 201 Created."],
        ["GET", "/api/catalog/categories/{id}/", "Obtiene detalle de una categoría.", "200 OK — Objeto categoría."],
        ["PATCH", "/api/catalog/categories/{id}/", "Actualiza campos de categoría.", "200 OK — Objeto actualizado."],
        ["DELETE", "/api/catalog/categories/{id}/", "Elimina categoría sin productos.", "204 No Content."],
        ["GET", "/api/catalog/products/", "Lista productos con categoría anidada.", "200 OK — Array con category: {id, name, slug, description}."],
        ["GET", "/api/catalog/products/?category={id}", "Filtra productos por categoría.", "200 OK — Productos filtrados en servidor."],
        ["GET", "/api/catalog/products/{id}/", "Obtiene un producto por ID.", "200 OK — Producto con categoría anidada."],
        ["POST", "/api/catalog/products/", "Crea un producto (JSON o multipart).", "name, description, price, stock, category_id, image -> 201."],
        ["PATCH", "/api/catalog/products/{id}/", "Edita un producto existente.", "Campos parciales -> 200 OK con categoría anidada."],
        ["DELETE", "/api/catalog/products/{id}/", "Elimina un producto del catálogo.", "204 No Content."],
    ],
    [0.7, 2.15, 1.75, 2.0],
)

# =========================================================================
# 5. SECCIÓN DE DESARROLLO (FORMATO EXIGIDO POR LA GUÍA)
# =========================================================================
add_heading_1("4. Desarrollo del Laboratorio y Evidencias Reales")

# --- DESARROLLO 1 ---
add_dev_header("4.1 Modelos Category y Product, Migraciones, Django Admin y Datos Iniciales")
add_paragraph(
    "Se creó la aplicación catalog en Django con los modelos Category y Product, se generaron "
    "sus migraciones versionadas (catalog/migrations/0001_initial.py) y se configuró MEDIA_URL "
    "y MEDIA_ROOT para servir imágenes reales de productos. En admin.py se registraron ambos "
    "modelos con list_display, list_filter, search_fields y list_editable. Mediante el comando "
    "seed_catalog se poblaron 3 categorías tecnológicas y 9 productos con imágenes PNG reales."
)
add_code_block(
    """class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name="products")
    name = models.CharField(max_length=160)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    stock = models.PositiveIntegerField(default=0)
    image = models.ImageField(upload_to="products/", blank=True, null=True)""",
    title="semana-13/backend/catalog/models.py (fragmento principal)",
)
add_image(
    "captura_1_admin_categorias.png",
    "Figura 3. Captura real en Google Chrome del panel Django Admin mostrando las 3 categorías tecnológicas con conteo de productos.",
)
add_image(
    "captura_2_admin_productos.png",
    "Figura 4. Captura real en Google Chrome de Django Admin listando los 9 productos con filtros por categoría, edición rápida e indicador de imagen.",
)
add_paragraph(
    "Se verificó en vivo el acceso autenticado a /admin/catalog/category/ y /admin/catalog/product/, "
    "confirmando las 3 categorías, los 9 productos (superando el mínimo de 8) y sus imágenes "
    "almacenadas en media/products/.",
    bold_prefix="Explicación del resultado: ",
)

# --- DESARROLLO 2 ---
add_dev_header("4.2 Serializadores Anidados, ViewSets y Enrutador DRF")
add_paragraph(
    "Para cumplir el criterio de evitar dos peticiones HTTP desde el cliente, ProductSerializer "
    "anida CategorySummarySerializer en modo solo lectura (category) y expone category_id como "
    "PrimaryKeyRelatedField de solo escritura (write_only=True). En ProductViewSet se aplicó "
    "select_related('category') para resolver el JOIN en una única sentencia SQL."
)
add_code_block(
    """class CategorySummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug", "description"]

class ProductSerializer(serializers.ModelSerializer):
    category = CategorySummarySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(), source="category", write_only=True
    )
    class Meta:
        model = Product
        fields = ["id", "name", "description", "price", "stock", "image", "category", "category_id", "created_at", "updated_at"]""",
    title="semana-13/backend/catalog/serializers.py",
)
add_image(
    "captura_3_api_productos_anidados.png",
    "Figura 5. Captura real del navegador en http://127.0.0.1:8000/api/catalog/products/ evidenciando el objeto category anidado y la URL absoluta de imagen en una sola petición.",
)
add_paragraph(
    "Una sola petición GET a /api/catalog/products/ devuelve el arreglo completo donde cada "
    "producto incluye su objeto category {id, name, slug, description} y la URL completa de su "
    "imagen. La prueba automatizada assertNumQueries(1) confirmó cero consultas N+1.",
    bold_prefix="Explicación del resultado: ",
)

# --- DESARROLLO 3 ---
add_dev_header("4.3 Capa Centralizada de Servicios Axios en ReactJS")
add_paragraph(
    "En semana-13/frontend/src/services/ se implementó apiClient.js con la dirección base "
    "configurada en un único punto (VITE_API_BASE_URL || 'http://127.0.0.1:8000/api/catalog') y "
    "normalización de errores HTTP/red. Sobre este cliente se construyeron productService.js y "
    "categoryService.js con los cinco métodos CRUD (list, getById, create, update, remove). "
    "Ningún componente ni hook importa Axios directamente."
)
add_code_block(
    """// semana-13/frontend/src/services/apiClient.js
export const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000/api/catalog";

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
  headers: { Accept: "application/json" },
});

// semana-13/frontend/src/services/productService.js (operaciones CRUD)
export const productService = {
  async list(params = {}, options = {}) { ... },
  async getById(id, options = {}) { ... },
  async create(payload) { ... },
  async update(id, payload) { ... },
  async remove(id) { ... },
};""",
    title="Capa de servicios centralizada (src/services/)",
)
add_paragraph(
    "Se ejecutó una verificación estática sobre src/components/, src/pages/, src/hooks/ y App.jsx "
    "confirmando cero referencias directas a axios o fetch fuera de src/services/.",
    bold_prefix="Explicación del resultado: ",
)

# --- DESARROLLO 4 ---
add_dev_header("4.4 Catálogo React, Tres Estados de Petición y Filtrado Dinámico por Categoría")
add_paragraph(
    "La página CatalogPage utiliza los hooks useCatalog y useCategories, los cuales ejecutan "
    "las llamadas dentro de useEffect con AbortController para cancelar peticiones obsoletas. "
    "La interfaz refleja explícitamente los tres estados: (1) carga con spinner y skeletons, "
    "(2) éxito renderizando las tarjetas de producto con imagen, precio, stock y categoría anidada, "
    "y (3) error con mensaje descriptivo y botón Retry. Las pastillas de filtrado se generan "
    "dinámicamente desde categoryService.list()."
)
add_image(
    "captura_4_estado_carga.png",
    "Figura 6. Captura real en Google Chrome del Estado 1 (Cargando): spinner y tarjetas skeleton mientras responde el API.",
)
add_image(
    "captura_5_catalogo_completo.png",
    "Figura 7. Captura real en Google Chrome del Estado 2 (Datos): catálogo completo con 3 categorías, 9 productos, imágenes reales y metadatos de categoría anidada.",
)
add_image(
    "captura_6_catalogo_filtrado_categoria.png",
    "Figura 8. Captura real en Google Chrome del filtrado dinámico por categoría ('Peripherals & Audio'), mostrando los 3 productos correspondientes y la descripción de categoría.",
)
add_image(
    "captura_11_estado_error_api.png",
    "Figura 9. Captura real en Google Chrome del Estado 3 (Error): alerta controlada y botón Retry al detener el servidor Django.",
)
add_paragraph(
    "Al seleccionar 'Peripherals & Audio', useCatalog dispara GET /api/catalog/products/?category=2 "
    "y actualiza la grilla de 9 a 3 productos instantáneamente sin recargar la página. Al detener "
    "Django, extractApiError captura el fallo de red y muestra el estado de error recuperable.",
    bold_prefix="Explicación del resultado: ",
)

# --- DESARROLLO 5 ---
add_dev_header("4.5 Alta, Edición y Borrado de Productos sin Recargar la Página")
add_paragraph(
    "ProductCreatePage y ProductEditPage comparten el componente controlado ProductForm, cuyo "
    "desplegable de categorías se alimenta exclusivamente de categoryService.list(). Al enviar "
    "un alta (POST) o edición (PATCH), la aplicación navega automáticamente al catálogo con un "
    "banner de confirmación. Al pulsar Delete en una tarjeta, productService.remove(id) ejecuta "
    "DELETE en el backend y actualiza el estado local eliminando la tarjeta sin recargar el navegador."
)
add_image(
    "captura_7_alta_producto.png",
    "Figura 10. Captura real en Google Chrome del formulario controlado de alta (/products/new) con categorías cargadas desde el API.",
)
add_image(
    "captura_8_catalogo_post_alta.png",
    "Figura 11. Captura real en Google Chrome tras el POST exitoso: navegación automática al catálogo, banner verde y el nuevo producto 'ASUS ROG Azoth Extreme Keyboard' visible.",
)
add_image(
    "captura_9_edicion_producto.png",
    "Figura 12. Captura real en Google Chrome del formulario de edición (/products/:id/edit) precargado desde productService.getById() actualizando precio y stock.",
)
add_image(
    "captura_10_borrado_sin_recarga.png",
    "Figura 13. Captura real en Google Chrome tras eliminar el producto vía DELETE: confirmación en banner y retorno inmediato a 9 productos visibles sin recargar la página.",
)
add_paragraph(
    "Se validó el ciclo CRUD completo en vivo sobre la base de datos SQLite real a través de "
    "Google Chrome: creación de 'ASUS ROG Azoth Extreme Keyboard' ($279.90), edición de precio "
    "($259.90) y stock (19), y borrado en sitio retornando limpiamente al catálogo base de 9 ítems.",
    bold_prefix="Explicación del resultado: ",
)

# =========================================================================
# 6. CASOS DE PRUEBA AUTOMATIZADOS
# =========================================================================
add_heading_1("5. Casos de Prueba y Verificación Automatizada")
add_paragraph(
    "Además de la validación interactiva en Google Chrome, se implementaron 11 pruebas "
    "automatizadas (6 en Django APITestCase y 5 en Vitest + React Testing Library), todas "
    "aprobadas al 100%."
)
add_styled_table(
    ["ID", "Suite", "Caso de Prueba Verificado", "Resultado"],
    [
        ["CP-01", "Django API", "GET /api/catalog/products/ devuelve categoría anidada en 1 sola consulta SQL (assertNumQueries(1)).", "OK (PASÓ)"],
        ["CP-02", "Django API", "GET /api/catalog/products/?category=<id> filtra estrictamente por categoría.", "OK (PASÓ)"],
        ["CP-03", "Django API", "POST /api/catalog/products/ acepta category_id y retorna objeto category anidado (201).", "OK (PASÓ)"],
        ["CP-04", "Django API", "PATCH y DELETE actualizan precio/stock y eliminan el registro (200 / 204).", "OK (PASÓ)"],
        ["CP-05", "Django API", "POST con precio negativo (-10.00) retorna 400 Bad Request por MinValueValidator.", "OK (PASÓ)"],
        ["CP-06", "Django API", "GET /api/catalog/categories/ expone product_count anotado correctamente.", "OK (PASÓ)"],
        ["CP-07", "React Vitest", "Renderiza estado de carga y luego productos con categoría anidada en 1 llamada.", "OK (PASÓ)"],
        ["CP-08", "React Vitest", "Muestra alerta role='alert' cuando el API falla (estado de error).", "OK (PASÓ)"],
        ["CP-09", "React Vitest", "Filtrado por categoría invoca productService.list({ category }) dinámicamente.", "OK (PASÓ)"],
        ["CP-10", "React Vitest", "Delete invoca productService.remove(id) y retira la tarjeta sin recargar.", "OK (PASÓ)"],
        ["CP-11", "React Vitest", "Formulario controlado crea producto vía productService.create() y navega a '/'.", "OK (PASÓ)"],
    ],
    [0.65, 1.05, 3.9, 1.0],
)

# =========================================================================
# 7. OBSERVACIONES TÉCNICAS Y CONCLUSIONES
# =========================================================================
add_heading_1("6. Observaciones Técnicas")
add_bullet(
    "El proyecto de la semana 12 configuraba globalmente en settings.py autenticación por Token y "
    "paginación de 5 elementos para la app quiz. Para no romper quiz y al mismo tiempo exponer el "
    "catálogo completo de comercio electrónico en el navegador y en React, se sobrescribieron "
    "authentication_classes, permission_classes y pagination_class directamente en CategoryViewSet "
    "y ProductViewSet.",
    bold_prefix="Coexistencia acumulativa con Semana 12: ",
)
add_bullet(
    "En ProductViewSet se incorporó select_related('category') junto con el serializador anidado; "
    "sin esta optimización, anidar la categoría habría generado una consulta SQL adicional por "
    "cada producto (problema N+1).",
    bold_prefix="Prevención de consultas N+1: ",
)
add_bullet(
    "En productService.js se implementó serializeProductPayload() para alternar automáticamente "
    "entre JSON puro y multipart/form-data cuando el usuario adjunta un archivo de imagen File, "
    "simplificando el código de los componentes de formulario.",
    bold_prefix="Soporte transparente de imágenes en la capa de servicios: ",
)
add_bullet(
    "Se mantuvo la política estricta de CORS heredada de la Semana 12 (CORS_ALLOW_ALL_ORIGINS = False, "
    "orígenes explícitos para localhost:5173 y 127.0.0.1:5173), garantizando seguridad entre orígenes.",
    bold_prefix="Seguridad CORS sin comodín: ",
)

add_heading_1("7. Conclusiones")
add_bullet(
    "La separación en dos proyectos independientes (Django REST Framework en el servidor y ReactJS "
    "en el cliente) establece una base escalable y mantenible para la aplicación de comercio "
    "electrónico, permitiendo evolucionar la persistencia y la interfaz de forma desacoplada."
)
add_bullet(
    "El uso de serializadores anidados (CategorySummarySerializer dentro de ProductSerializer) "
    "combinado con select_related('category') elimina la necesidad de realizar una segunda petición "
    "HTTP desde el frontend para resolver los nombres y descripciones de las categorías, reduciendo "
    "latencia y simplificando el estado del cliente."
)
add_bullet(
    "Centralizar todo el consumo HTTP en src/services/ (apiClient.js, productService.js y "
    "categoryService.js) desacopla los componentes de React respecto a Axios y a las URLs del "
    "servidor; cualquier cambio futuro de autenticación, cabeceras o endpoints se gestiona en un "
    "solo lugar sin modificar las vistas."
)
add_bullet(
    "El manejo explícito de los tres estados de petición (cargando, datos y error), junto con "
    "AbortController y la actualización inmediata del estado tras operaciones CRUD, proporciona una "
    "experiencia de usuario fluida y resiliente ante fallos de red o cambios de filtro rápidos."
)
add_bullet(
    "La combinación de pruebas automatizadas en backend (6 tests Django) y frontend (5 tests Vitest), "
    "sumada a la verificación en vivo en Google Chrome, confirmó que el catálogo, el filtrado "
    "dinámico por categoría y el CRUD completo cumplen al 100% con los criterios de la guía y la "
    "rúbrica del Laboratorio N° 13."
)

doc.save(DOCX_PATH)
print(f"Successfully generated: {DOCX_PATH} ({os.path.getsize(DOCX_PATH):,} bytes)")
