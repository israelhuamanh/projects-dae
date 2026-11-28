"""Generate the formal Lab 14 Word report (Informe_Laboratorio_14_Israel_Huaman.docx)."""

import os
import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

BASE_DIR = "/home/antigravity/israelhuamanh/projects-dae/semana-14"
CAPT_DIR = os.path.join(BASE_DIR, "docs", "capturas")
DOCX_PATH = os.path.join(BASE_DIR, "Informe_Laboratorio_14_Israel_Huaman.docx")
REPO_URL = "https://github.com/israelhuamanh/projects-dae/tree/main/semana-14"

COLOR_TECSUP_BLUE = RGBColor(0, 51, 102)
COLOR_ACCENT = RGBColor(37, 99, 235)
COLOR_GRAY_DARK = RGBColor(45, 55, 72)
COLOR_MUTED = RGBColor(100, 116, 139)

doc = docx.Document()

for section in doc.sections:
    section.top_margin = Inches(0.9)
    section.bottom_margin = Inches(0.9)
    section.left_margin = Inches(0.9)
    section.right_margin = Inches(0.9)


def set_cell_bg(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>'))


def set_cell_margins(cell, top=65, bottom=65, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def add_h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(15)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = COLOR_TECSUP_BLUE
    return p


def add_h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(11)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = COLOR_TECSUP_BLUE
    return p


def add_p(text, bold_prefix="", italic=False, color=COLOR_GRAY_DARK):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4.5)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rp = p.add_run(bold_prefix)
        rp.font.name = "Calibri"
        rp.font.size = Pt(10.2)
        rp.font.bold = True
        rp.font.color.rgb = COLOR_GRAY_DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.2)
    r.font.italic = italic
    r.font.color.rgb = color
    return p


def add_bullet(text, bold_prefix=""):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.13
    if bold_prefix:
        rp = p.add_run(bold_prefix)
        rp.font.name = "Calibri"
        rp.font.size = Pt(10.2)
        rp.font.bold = True
        rp.font.color.rgb = COLOR_GRAY_DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.2)
    r.font.color.rgb = COLOR_GRAY_DARK
    return p


def add_code(code_text, label=""):
    if label:
        add_p(label, bold_prefix="Evidencia / Código — ")
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    tbl.columns[0].width = Inches(6.7)
    cell = tbl.cell(0, 0)
    set_cell_bg(cell, "F1F5F9")
    set_cell_margins(cell, 80, 80, 120, 120)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run(code_text.strip())
    r.font.name = "Consolas"
    r.font.size = Pt(8.1)
    r.font.color.rgb = RGBColor(30, 41, 59)
    doc.add_paragraph().paragraph_format.space_after = Pt(3)


def add_table(headers, rows, widths):
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    for j, w in enumerate(widths):
        tbl.columns[j].width = Inches(w)
    for j, h in enumerate(headers):
        cell = tbl.rows[0].cells[j]
        cell.width = Inches(widths[j])
        set_cell_bg(cell, "003366")
        set_cell_margins(cell, 65, 65, 90, 90)
        r = cell.paragraphs[0].add_run(h)
        r.font.name = "Calibri"
        r.font.size = Pt(9.2)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
    for i, rvals in enumerate(rows):
        bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(rvals):
            cell = tbl.rows[i + 1].cells[j]
            cell.width = Inches(widths[j])
            set_cell_bg(cell, bg)
            set_cell_margins(cell, 55, 55, 90, 90)
            r = cell.paragraphs[0].add_run(str(val))
            r.font.name = "Calibri"
            r.font.size = Pt(9.0)
            r.font.color.rgb = COLOR_GRAY_DARK
    doc.add_paragraph().paragraph_format.space_after = Pt(3)


def add_img(filename, caption, width_in=6.4):
    path = os.path.join(CAPT_DIR, filename)
    if not os.path.exists(path):
        raise FileNotFoundError(path)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(path, width=Inches(width_in))
    pc = doc.add_paragraph()
    pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pc.paragraph_format.space_after = Pt(8)
    rc = pc.add_run(caption)
    rc.font.name = "Calibri"
    rc.font.size = Pt(9.0)
    rc.font.italic = True
    rc.font.color.rgb = COLOR_MUTED


# =========================================================================
# PORTADA INSTITUCIONAL
# =========================================================================
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(26)
p.paragraph_format.space_after = Pt(4)
r = p.add_run("TECSUP — DEPARTAMENTO DE TECNOLOGÍA DIGITAL")
r.font.name = "Calibri"
r.font.size = Pt(15)
r.font.bold = True
r.font.color.rgb = COLOR_TECSUP_BLUE

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(18)
r = p.add_run("DISEÑO Y DESARROLLO DE SOFTWARE (C24) — CICLO IV")
r.font.name = "Calibri"
r.font.size = Pt(11)
r.font.bold = True
r.font.color.rgb = COLOR_GRAY_DARK

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(22)
r = p.add_run("―" * 44)
r.font.color.rgb = COLOR_TECSUP_BLUE

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(10)
r = p.add_run(
    "INFORME DE LABORATORIO N° 14\n"
    "COMPONENTES DE UNA APLICACIÓN DE COMERCIO ELECTRÓNICO"
)
r.font.name = "Calibri"
r.font.size = Pt(18)
r.font.bold = True
r.font.color.rgb = COLOR_TECSUP_BLUE

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(26)
r = p.add_run(
    "TechStore DAE: Autenticación por Token (DRF), Carrito compartido y persistente en React,\n"
    "rutas protegidas en cliente y servidor, gestión atómica de pedidos y caso de la última unidad"
)
r.font.name = "Calibri"
r.font.size = Pt(10.8)
r.font.italic = True
r.font.color.rgb = COLOR_MUTED

meta = [
    ("CURSO:", "Desarrollo de Aplicaciones Empresariales (DAE)"),
    ("SECCIÓN:", "4-C24-A"),
    ("DOCENTE:", "Michael Montgomery Rosell"),
    ("ESTUDIANTE (ÚNICO INTEGRANTE):", "Israel Angel Huaman Huaman"),
    ("REPOSITORIO GITHUB (CARPETA):", REPO_URL),
    ("FECHA Y PERÍODO:", "27 de Noviembre de 2026 — Período Académico 2026-II"),
]
t = doc.add_table(rows=len(meta), cols=2)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.autofit = False
for idx, (k, v) in enumerate(meta):
    row = t.rows[idx]
    row.cells[0].width = Inches(2.4)
    row.cells[1].width = Inches(4.3)
    set_cell_bg(row.cells[0], "EBF3FA")
    set_cell_bg(row.cells[1], "FAFAFA")
    set_cell_margins(row.cells[0], 65, 65, 100, 100)
    set_cell_margins(row.cells[1], 65, 65, 100, 100)
    r0 = row.cells[0].paragraphs[0].add_run(k)
    r0.font.name = "Calibri"
    r0.font.size = Pt(9.5)
    r0.font.bold = True
    r0.font.color.rgb = COLOR_TECSUP_BLUE
    r1 = row.cells[1].paragraphs[0].add_run(v)
    r1.font.name = "Calibri"
    r1.font.size = Pt(9.5)
    r1.font.bold = k.startswith("REPOSITORIO")
    r1.font.color.rgb = COLOR_ACCENT if k.startswith("REPOSITORIO") else COLOR_GRAY_DARK

doc.add_page_break()

# =========================================================================
# 1. TABLA SERVIDOR / CLIENTE Y DÓNDE VIVE EL CARRITO (PASO 12 + RÚBRICA)
# =========================================================================
add_h1("1. Arquitectura Servidor / Cliente y Ubicación del Carrito (Paso 12)")
add_p("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")
add_p(REPO_URL, bold_prefix="Enlace directo al repositorio (carpeta semana-14): ", color=COLOR_ACCENT)

add_table(
    ["Pieza Funcional", "Implementación en Servidor (Django + DRF)", "Implementación en Cliente (React + Vite)"],
    [
        [
            "Base de datos y pedidos",
            "orders/models.py (Order, OrderItem con unit_price congelado) + orders/admin.py (OrderItemInline).",
            "orderService.js envía solo [{product_id, quantity}]; jamás envía precios ni totales finales.",
        ],
        [
            "Autenticación e identidad",
            "POST /api/auth/login/, GET /api/auth/me/, POST /api/auth/logout/ con TokenAuthentication.",
            "AuthContext + useAuth + LoginPage; guarda token y usuario en localStorage e inyecta Authorization: Token.",
        ],
        [
            "Protección de rutas",
            "OrderListCreateAPIView exige permission_classes = [IsAuthenticated] (devuelve 401 sin token).",
            "ProtectedRoute redirige a /login si !isAuthenticated; Navbar muestra usuario y Logout.",
        ],
        [
            "Carrito compartido",
            "No almacena borradores previos al checkout; valida stock y calcula total definitivo al confirmar.",
            "CartContext + useCart + localStorage ('techstore_cart_v1'); contador en Navbar y total provisional en CartPage.",
        ],
        [
            "Mis pedidos y última unidad",
            "GET /api/orders/ filtra Order.objects.filter(user=request.user); POST usa transaction.atomic() + select_for_update() -> 409 Conflict si stock=0.",
            "MyOrdersPage lista solo pedidos propios; CartPage muestra alerta roja clara ante error 409 del servidor.",
        ],
    ],
    [1.4, 2.65, 2.65],
)

add_h2("¿Dónde vive el carrito y por qué ahí? (Criterio de Rúbrica)")
add_p(
    "El carrito vive en el estado global de React (CartContext en src/context/CartContext.jsx) "
    "persistido en localStorage del navegador bajo la clave 'techstore_cart_v1'. Se eligió esta "
    "ubicación porque permite: (1) compartir exactamente el mismo estado entre el Catálogo, el "
    "Detalle del producto, el contador de la cabecera (Navbar) y la pantalla del Carrito sin "
    "duplicar copias; (2) sobrevivir a recargas de página (F5); y (3) permitir armar el carrito "
    "antes de iniciar sesión sin generar carga innecesaria en la base de datos. Al mismo tiempo, "
    "el total en CartPage se etiqueta explícitamente como «Provisional total», ya que el servidor "
    "Django es la única autoridad sobre los precios y el stock al ejecutar POST /api/orders/."
)

# =========================================================================
# 2. DESARROLLO Y CAPTURAS REALES EN GOOGLE CHROME
# =========================================================================
add_h1("2. Desarrollo del Laboratorio y Evidencias Reales en Google Chrome")
add_p("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")

add_h2("2.1 Punto de ingreso (TokenAuthentication), usuarios de prueba y pantalla de Login (Pasos 3-6)")
add_p(
    "Se crearon dos usuarios de prueba mediante seed_store_users (cliente_israel y cliente_demo) "
    "y se probaron las respuestas de éxito (200 OK con token y perfil) y fallo (401 Unauthorized) "
    "tanto con curl como desde LoginPage en Google Chrome."
)
add_code(
    """# Éxito (HTTP 200 OK):
POST http://127.0.0.1:8000/api/auth/login/  {"username": "cliente_israel", "password": "***"}
=> {"token": "<40-char-drf-token>", "user": {"id": 2, "username": "cliente_israel", "full_name": "Israel Huaman"}}

# Fallo (HTTP 401 Unauthorized):
POST http://127.0.0.1:8000/api/auth/login/  {"username": "cliente_israel", "password": "WrongPassword!"}
=> {"detail": "Invalid credentials. Verify username and password."}""",
    label="Pruebas REST reales contra /api/auth/login/ (Paso 4)",
)
add_img(
    "captura_1_login_error.png",
    "Figura 1. Captura real en Google Chrome de LoginPage mostrando el error controlado (401) ante credenciales incorrectas.",
)
add_img(
    "captura_2_catalogo_autenticado.png",
    "Figura 2. Captura real en Google Chrome tras ingresar correctamente: Navbar muestra 'Israel Huaman', botón Logout y contador del carrito.",
)

add_h2("2.2 Detalle de producto, carrito compartido y persistencia tras recargar página (Pasos 7-9)")
add_p(
    "Se agregó el producto 'NVIDIA GeForce RTX 4070 Super 12GB' (configurado con stock=1 para "
    "probar el caso de la última unidad) desde ProductDetailPage, se navegó a /cart y se ejecutó "
    "una recarga completa del navegador (page.reload()), comprobando que la línea, el contador "
    "en el Navbar y el aviso de total provisional se conservan intactos."
)
add_img(
    "captura_3_detalle_ultima_unidad.png",
    "Figura 3. Captura real en Google Chrome de ProductDetailPage (/products/9) mostrando '1 available' antes de agregar al carrito.",
)
add_img(
    "captura_4_carrito_persistente.png",
    "Figura 4. Captura real en Google Chrome de CartPage (/cart) después de recargar la página: el artículo sobrevive en localStorage y muestra el aviso de total provisional.",
)

add_h2("2.3 Creación de pedido, «Mis pedidos», caso de la última unidad y Django Admin (Pasos 10-11)")
add_p(
    "Al pulsar 'Confirm Order', React envía POST /api/orders/ con Authorization: Token <key>. El "
    "servidor Django crea Order #1 en estado PENDING, congela unit_price=$629.00 en OrderItem, "
    "descuenta el stock de 1 a 0 dentro de transaction.atomic() y responde 201 Created. "
    "Inmediatamente después se intentó un segundo pedido por la misma GPU (ya con stock=0): la "
    "API respondió HTTP 409 Conflict y la interfaz React mostró la alerta exacta al usuario sin "
    "permitir stock negativo."
)
add_img(
    "captura_5_mis_pedidos_confirmado.png",
    "Figura 5. Captura real en Google Chrome de MyOrdersPage (/orders): Order #1 confirmado con estado PENDING, total $629.00 y precio congelado.",
)
add_img(
    "captura_6_ultima_unidad_409_error.png",
    "Figura 6. Captura real en Google Chrome del caso de la última unidad: segundo intento de pedido rechazado por la API con 409 Conflict ('requested 1, available 0').",
)
add_img(
    "captura_7_admin_order_inline.png",
    "Figura 7. Captura real en Google Chrome de Django Admin mostrando Order #1 con sus OrderItem renderizados como bloque inline dentro del formulario.",
)

# =========================================================================
# 3. JUSTIFICACIÓN DEL DESCUENTO DE STOCK Y CONCURRENCIA (PASO 12)
# =========================================================================
add_h1("3. Justificación Técnica: Momento del Descuento de Stock y Concurrencia")
add_bullet(
    "En este laboratorio el stock se descuenta al crear el pedido (POST /api/orders/) en estado "
    "PENDING. Su ventaja principal es evitar sobreventa inmediata en productos de última unidad, "
    "garantizando que el inventario mostrado al resto de clientes refleje la disponibilidad real. "
    "En una tienda con pasarela de pago asíncrona (Semana 16), esta estrategia se complementa con "
    "una reserva temporal con expiración (TTL, p. ej. 15 minutos): si el pago no se confirma a "
    "tiempo, un trabajo programado cancela el pedido y libera el stock.",
    bold_prefix="¿Cuándo descontar el stock (al crear el pedido vs al pagarlo)?: ",
)
add_bullet(
    "Si dos peticiones llegan en el mismo milisegundo por la última unidad, leer stock y luego "
    "restarlo sin bloqueo provocaría una condición de carrera (lost update) dejando stock negativo "
    "o vendiendo dos veces la misma unidad. Para evitarlo, OrderCreateSerializer.create() envuelve "
    "toda la operación en transaction.atomic() y bloquea las filas de producto en orden determinista "
    "mediante Product.objects.select_for_update().filter(id__in=...).order_by('id'). En motores "
    "productivos como PostgreSQL, la segunda transacción espera a que la primera confirme y lee "
    "stock=0, devolviendo limpiamente 409 Conflict.",
    bold_prefix="¿Qué hace falta si dos pedidos llegan exactamente a la vez?: ",
)

# =========================================================================
# 4. PRUEBAS AUTOMATIZADAS, OBSERVACIONES Y CONCLUSIONES
# =========================================================================
add_h1("4. Pruebas Automatizadas, Observaciones y Conclusiones")
add_p(
    "Se ejecutaron 14 pruebas automatizadas (10 en Django APITestCase cubriendo catalog y orders, "
    "y 4 en Vitest + React Testing Library cubriendo ProtectedRoute, persistencia del carrito en "
    "localStorage, login y manejo de error 409), todas aprobadas al 100%."
)

add_h2("Observaciones técnicas")
add_bullet("Ocultar /orders mediante ProtectedRoute en React mejora la experiencia de usuario, pero la seguridad real reside en TokenAuthentication + IsAuthenticated en OrderListCreateAPIView (verificado con prueba 401 sin token).")
add_bullet("Guardar unit_price en OrderItem garantiza integridad histórica: futuras modificaciones de precio en el catálogo no alteran el total de pedidos ya emitidos.")

add_h2("Conclusiones")
add_bullet("Se completaron e integraron los cuatro pilares de la tienda electrónica —base de datos relacional (Category, Product, Order, OrderItem), rutas, vistas REST y vistas React— funcionando de punta a punta.")
add_bullet("La autenticación por Token de DRF integrada con AuthContext y un interceptor centralizado en Axios permite que el cliente conozca en todo momento la identidad activa sin consultas redundantes.")
add_bullet("Mantener el carrito como estado compartido en CartContext sincronizado con localStorage garantiza consistencia entre pantallas y supervivencia ante recargas, preservando al servidor como autoridad final de precios y stock.")
add_bullet("La verificación real del caso de la última unidad demostró cómo transaction.atomic() + select_for_update() y la respuesta HTTP 409 Conflict protegen el inventario y comunican el conflicto de forma transparente en la interfaz.")

doc.save(DOCX_PATH)
print(f"Successfully generated: {DOCX_PATH} ({os.path.getsize(DOCX_PATH):,} bytes)")
