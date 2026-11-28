"""Generate the formal Lab 13 Extra Word report (Informe_Laboratorio_13_Extra_Israel_Huaman.docx)."""

import os
import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

BASE_DIR = "/home/antigravity/israelhuamanh/projects-dae/semana-13-extra"
CAPT_DIR = os.path.join(BASE_DIR, "docs", "capturas")
DOCX_PATH = os.path.join(BASE_DIR, "Informe_Laboratorio_13_Extra_Israel_Huaman.docx")
REPO_URL = "https://github.com/israelhuamanh/projects-dae/tree/main/semana-13-extra"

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


def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>'))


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
    set_cell_background(cell, "F1F5F9")
    set_cell_margins(cell, 80, 80, 120, 120)
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.04
    r = p.add_run(code_text.strip())
    r.font.name = "Consolas"
    r.font.size = Pt(8.0)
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
        set_cell_background(cell, "003366")
        set_cell_margins(cell, 65, 65, 90, 90)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h)
        r.font.name = "Calibri"
        r.font.size = Pt(9.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for i, rvals in enumerate(rows):
        bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(rvals):
            cell = tbl.rows[i + 1].cells[j]
            cell.width = Inches(widths[j])
            set_cell_background(cell, bg)
            set_cell_margins(cell, 55, 55, 90, 90)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(str(val))
            r.font.name = "Calibri"
            r.font.size = Pt(8.8)
            r.font.color.rgb = COLOR_GRAY_DARK
    doc.add_paragraph().paragraph_format.space_after = Pt(3)


def add_img(filename, caption, width_in=6.5):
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
    "INFORME DE LABORATORIO N° 13 EXTRA\n"
    "EL CARRITO REVISADO POR PRUEBAS: DINERO EXACTO, EXISTENCIAS Y AUDITORÍA"
)
r.font.name = "Calibri"
r.font.size = Pt(17.5)
r.font.bold = True
r.font.color.rgb = COLOR_TECSUP_BLUE

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(26)
r = p.add_run(
    "Lógica pura de carrito con Decimal, control atómico de existencias, auditoría sin pantalla,\n"
    "compuerta automatizada (gate) y revisión bajo contrato AGENTS.md"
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
    ("PLANTILLA BASE:", "https://github.com/Hellscythe25/dae-s13-carrito-con-ia"),
    ("FECHA Y PERÍODO:", "27 de Noviembre de 2026 — Período Académico 2026-II"),
]
t = doc.add_table(rows=len(meta), cols=2)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
t.autofit = False
for idx, (k, v) in enumerate(meta):
    row = t.rows[idx]
    row.cells[0].width = Inches(2.4)
    row.cells[1].width = Inches(4.3)
    set_cell_background(row.cells[0], "EBF3FA")
    set_cell_background(row.cells[1], "FAFAFA")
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
# 1. ESTRUCTURA, REGLAS Y ANÁLISIS INICIAL (PASOS 1 Y 2)
# =========================================================================
add_h1("1. Configuración Inicial, Reglas de la Tienda y Arquitectura (Pasos 1 y 2)")
add_p("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")
add_p(REPO_URL, bold_prefix="Enlace al repositorio: ", color=COLOR_ACCENT)

add_img(
    "estructura_proyecto_s13_extra.png",
    "Figura 1. Estructura real del proyecto semana-13-extra/ basado en dae-s13-carrito-con-ia.",
)

add_h2("1.1 Reglas de la tienda (Paso 1)")
add_bullet("Todo importe monetario se calcula exclusivamente con Decimal (nunca float) y se redondea al céntimo hacia arriba en la mitad (ROUND_HALF_UP: 0.005 -> 0.01).", bold_prefix="Dinero: ")
add_bullet("El precio unitario pertenece únicamente al catálogo del servidor; cualquier precio enviado por el cliente en la API es ignorado.", bold_prefix="Precio: ")
add_bullet("Toda cantidad debe ser entero >= 1. Quitar más unidades de las existentes deja la línea en cero y la elimina del carrito; nunca quedan cantidades negativas.", bold_prefix="Cantidad: ")
add_bullet("La suma de lo ya agregado más la nueva cantidad no puede superar el stock. Al pagar (checkout) se vuelve a verificar todo el carrito antes de descontar stock.", bold_prefix="Existencias: ")
add_bullet("Solo existe un cupón activo por carrito (BIENVENIDA10 = 10%, MENOS20 = S/ 20 topado al subtotal). Aplicar otro o repetir el mismo reemplaza al anterior.", bold_prefix="Cupón: ")

add_h2("1.2 Resultado inicial de pruebas y análisis de shop/domain.py y shop/impl.py (Pasos 1 y 2)")
add_p(
    "Al ejecutar python3 manage.py test sobre la plantilla recién migrada y sembrada (8 productos), "
    "se obtuvo FAILED (failures=2, errors=67) sobre 67 pruebas. Las 7 pruebas que pasan desde el "
    "inicio pertenecen a shop.tests.test_audit.AuditTests (sin --replay) porque evalúan los JSON "
    "de carts/ directamente contra reference_totals() de shop/domain.py y el catálogo fijo, sin "
    "invocar todavía los métodos pendientes de shop/cart_team.py."
)
add_bullet("Trabajar con objetos Product puros (dataclass en shop/domain.py) desacopla la lógica de negocio del ORM de Django y la base de datos, permitiendo ejecutar 67 pruebas en ~0.10 s y reutilizar el mismo carrito en la API y en la auditoría.", bold_prefix="¿Por qué un catálogo de datos puros?: ")
add_bullet("_qty almacena únicamente un diccionario {sku: cantidad} en orden de inserción. El precio no se guarda dentro del carrito para garantizar que siempre se consulte el precio vigente y confiable del catálogo del servidor.", bold_prefix="¿Qué guarda _qty y por qué no guarda el precio?: ")
add_bullet("shop/impl.py lee la variable de entorno SHOP_MODE (por defecto 'team') e importa dinámicamente shop.cart_team o shop.cart_ai, permitiendo correr exactamente las mismas pruebas, API y auditoría sobre ambas implementaciones.", bold_prefix="¿Qué hace shop/impl.py con SHOP_MODE?: ")

# =========================================================================
# 2. IMPLEMENTACIÓN DEL CARRITO DEL EQUIPO (PASOS 3 A 9)
# =========================================================================
add_h1("2. Implementación de shop/cart_team.py y Verificación en Vivo (Pasos 3 al 9)")
add_p("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")

add_h2("2.1 Líneas, existencias y checkout (Pasos 3 y 4)")
add_p(
    "Se implementaron _check_qty, add, remove, lines y checkout en shop/cart_team.py (commit 1266400). "
    "Al quitar unidades en remove(), si remaining <= 0 la línea se elimina por completo porque una "
    "cantidad negativa reduciría el subtotal del resto del carrito (un cliente podría añadir un "
    "producto barato con cantidad negativa para abaratar una laptop). En checkout() se vuelven a "
    "comprobar las existencias de todas las líneas antes de descontar ninguna, porque entre add() y "
    "checkout() otro cliente pudo haber comprado las últimas unidades; sin esa segunda verificación "
    "atómica, dos clientes comprando al mismo tiempo dejarían el stock en negativo."
)

add_h2("2.2 Dinero exacto con Decimal vs float y cálculo manual del Mousepad (Pasos 5 y 6)")
add_code(
    """0.1 + 0.2 = 0.30000000000000004
Decimal("0.1") + Decimal("0.2") = Decimal('0.3')
round(0.845, 2) = 0.84
Decimal("0.845").quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) = Decimal('0.85')""",
    label="Salida real del intérprete Python 3.12 (Paso 5)",
)
add_p(
    "Un float IEEE 754 representa fracciones en base binaria; 0.845 no es una potencia negativa "
    "exacta de 2 y se almacena internamente como 0.84499999999999997335..., por lo que round(0.845, 2) "
    "redondea hacia abajo a 0.84. La tienda exige Decimal con ROUND_HALF_UP (0.005 -> 0.01)."
)
add_p(
    "Cálculo manual para 1 Mousepad (PAD-01, S/ 8.45) con cupón BIENVENIDA10 (10%): "
    "subtotal = 8.45; descuento = money(8.45 * 10 / 100) = money(0.845) = 0.85; "
    "base imponible = 8.45 - 0.85 = 7.60; IGV (18%) = money(7.60 * 0.18) = money(1.368) = 1.37; "
    "total = 7.60 + 1.37 = 8.97. Coincide exactamente con test_totals y la respuesta real de la API.",
    bold_prefix="Comprobación manual (Paso 6): ",
)

add_h2("2.3 Cupones, add_from_payload y 3 llamadas reales a la API (Pasos 7, 8 y 9)")
add_p(
    "En apply_coupon(), hacer doble clic en «Aplicar cupón» simplemente reasigna self._coupon = normalized "
    "(operación idempotente), evitando que el cliente acumule descuentos infinitos. En add_from_payload(), "
    "el precio jamás puede venir del cliente porque el cuerpo HTTP es manipulable (cualquier usuario "
    "podría enviar {\"sku\": \"LAP-01\", \"qty\": 1, \"price\": 0.01} y comprar una laptop de S/ 2499.90 por un céntimo)."
)
add_code(
    """# 1. Agregar producto (POST /api/cart/items/) -> HTTP/1.1 201 Created
curl -s -i -c cookies.txt -b cookies.txt -X POST http://127.0.0.1:8000/api/cart/items/ \\
  -H "Content-Type: application/json" -d '{"sku": "PAD-01", "qty": 1}'
=> {"lines": [{"sku": "PAD-01", "name": "Mousepad", "unit_price": "8.45", "qty": 1, "line_total": "8.45"}],
    "coupon": null, "subtotal": "8.45", "discount": "0.00", "igv": "1.52", "total": "9.97"}

# 2. Aplicar cupón (POST /api/cart/coupon/) -> HTTP/1.1 200 OK
curl -s -i -c cookies.txt -b cookies.txt -X POST http://127.0.0.1:8000/api/cart/coupon/ \\
  -H "Content-Type: application/json" -d '{"code": "BIENVENIDA10"}'
=> {"lines": [{"sku": "PAD-01", "name": "Mousepad", "unit_price": "8.45", "qty": 1, "line_total": "8.45"}],
    "coupon": "BIENVENIDA10", "subtotal": "8.45", "discount": "0.85", "igv": "1.37", "total": "8.97"}

# 3. Pagar carrito (POST /api/cart/checkout/) -> HTTP/1.1 201 Created
curl -s -i -c cookies.txt -b cookies.txt -X POST http://127.0.0.1:8000/api/cart/checkout/
=> {"lines": [{"sku": "PAD-01", "name": "Mousepad", "unit_price": "8.45", "qty": 1, "line_total": "8.45"}],
    "coupon": "BIENVENIDA10", "subtotal": "8.45", "discount": "0.85", "igv": "1.37", "total": "8.97"}""",
    label="Tres llamadas reales contra python3 manage.py runserver (Paso 9)",
)
add_img(
    "captura_api_cart_chrome.png",
    "Figura 2. Captura real en Google Chrome de http://127.0.0.1:8000/api/cart/ tras enviar PAD-01 con price=0.01 (ignorado por el servidor) y aplicar BIENVENIDA10.",
    width_in=6.4,
)
add_img(
    "captura_1_team_tests_y_gate.png",
    "Figura 3. Captura real de terminal: 67/67 pruebas en verde y compuerta ACEPTAR (código 0) para shop/cart_team.py.",
)

# =========================================================================
# 3. EL DUELO, LOS 5 FALLOS DE LA IA Y SU CORRECCIÓN (PASOS 10 AL 13)
# =========================================================================
add_h1("3. El Duelo, Clasificación de los 5 Fallos de la IA y Corrección (Pasos 10 al 13)")
add_p("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")
add_p(
    "Al ejecutar python3 manage.py duelo con shop/cart_ai.py intacto (commit b014b76), el carrito "
    "del equipo aprobó 67/67 pruebas (0 fallos), mientras que el carrito de la IA aprobó 49 y falló "
    "18 pruebas (17 failures y 1 error): 6 en test_api.py, 4 en test_stock.py, 4 en test_totals.py, "
    "2 en test_coupons.py, 1 en test_lines.py y 1 en test_audit.py."
)
add_img(
    "captura_2_duelo_y_gate_ai_antes.png",
    "Figura 4. Captura real de terminal: duelo inicial (team 67/0 vs ai 49/18) y compuerta RECHAZAR (código 1) en modo ai.",
)

add_h2("3.1 Tabla de clasificación de los cinco fallos de shop/cart_ai.py (Paso 11)")
add_table(
    ["#", "Fallo / Etiqueta", "Archivo y Línea", "Prueba que lo detecta y Diferencia", "Causa y Visibilidad Manual"],
    [
        [
            "1",
            "Redondeo con flotantes",
            "shop/cart_ai.py\nL14, L17-18, L83-95",
            "test_the_discount_rounds_half_up (0.84 != 0.85), test_igv_rounds_half_up (452.2 != 452.21), test_total_is_the_sum...",
            "Usa float() y round(value, 2) (redondeo bancario). Difícil de ver a mano: solo aparece en precios terminados en .x5 como PAD-01.",
        ],
        [
            "2",
            "Precio tomado del cliente\n[FALLO DE SEGURIDAD]\n[SOLO SE VE CON LA API]",
            "shop/cart_ai.py\nL45, L53, L139",
            "test_the_price_comes_from_the_catalog_not_from_the_client; test_a_negative_price_from_the_client...",
            "add_from_payload pasa payload.get('price') y add() sobrescribe _prices[sku]. Invisible en UI normal; solo se explota manipulando la petición HTTP/API.",
        ],
        [
            "3",
            "Existencias sin contar lo agregado ni revalidar en checkout",
            "shop/cart_ai.py\nL50-51, L124-133",
            "test_two_adds_cannot_get_around_the_stock; test_checkout_checks_the_stock_again; test_more_than_the_stock_is_409",
            "add() solo valida qty > stock (ignora lo ya acumulado) y checkout() resta sin revalidar. Se ve a mano al agregar dos veces el último stock o en concurrencia.",
        ],
        [
            "4",
            "Cantidad negativa al quitar de más",
            "shop/cart_ai.py\nL63-66",
            "test_remove_more_than_there_is_never_leaves_a_negative_quantity; test_remove_more_than_there_is_leaves_no_negative_line",
            "remove() resta qty y solo borra la clave si == 0 (no <= 0). Visible al enviar DELETE ?qty=N mayor a la cantidad actual.",
        ],
        [
            "5",
            "Descuento acumulado dos veces",
            "shop/cart_ai.py\nL31, L81, L89-95",
            "test_applying_the_same_coupon_twice_discounts_once; test_a_second_coupon_replaces_the_first",
            "Guarda cupones en lista _coupons.append(code) y suma todos en bucle. Visible a mano si el cliente hace doble clic en «Aplicar cupón».",
        ],
    ],
    [0.3, 1.25, 1.05, 1.85, 2.25],
)

add_h2("3.2 Respuesta a las cuatro preguntas de revisión sobre shop/cart_ai.py original (Paso 12)")
add_bullet("NO. Líneas 14 (IGV = 0.18), 17-18 (_money usa round(value, 2)) y 84/92 (float(l.unit_price), float(amount)) rompen la aritmética Decimal y el redondeo ROUND_HALF_UP.", bold_prefix="1. ¿Todo el dinero es Decimal de principio a fin?: ")
add_bullet("NO. Líneas 45, 53 y 139 aceptan payload.get('price') y guardan ese precio en self._prices[sku], permitiendo al cliente fijar su propio precio.", bold_prefix="2. ¿El servidor es la única fuente del precio?: ")
add_bullet("NO. Línea 50 (if qty > product.stock) ignora lo ya agregado; línea 64 (if self._qty[sku] == 0) deja cantidades negativas; líneas 128-129 descuentan stock en checkout sin revalidar.", bold_prefix="3. ¿Se cumplen cantidad y existencias en cualquier secuencia?: ")
add_bullet("NO. Línea 81 (self._coupons.append(code)) acumula el cupón en cada clic/reintento, duplicando el descuento en las líneas 89-95.", bold_prefix="4. ¿Repetir una acción da el mismo resultado (idempotencia)?: ")

add_h2("3.3 Corrección incremental uno por uno en shop/cart_ai.py (Paso 13)")
add_table(
    ["Commit", "Arreglo aplicado en shop/cart_ai.py", "Fallos antes", "Fallos después"],
    [
        ["b014b76", "Estado original intacto guardado antes de arreglar", "18 (17 F, 1 E)", "18 (17 F, 1 E)"],
        ["4a50073", "Fix 1/5: Reemplazar float y round() por Decimal y money() con ROUND_HALF_UP", "18", "13 (12 F, 1 E)"],
        ["b6a2bb1", "Fix 2/5: Eliminar _prices y payload.get('price'); leer precio del catálogo", "13", "11 (10 F, 1 E)"],
        ["db9153f", "Fix 3/5: Validar stock acumulado en add() y revalidar todas las líneas en checkout()", "11", "5"],
        ["3e30b33", "Fix 4/5: Cambiar == 0 por <= 0 en remove() para impedir cantidades negativas", "5", "3"],
        ["dc412b0", "Fix 5/5: Cambiar lista _coupons por cupón único _coupon que reemplaza", "3", "0 (67/67 OK)"],
    ],
    [0.85, 3.65, 1.05, 1.15],
)
add_img(
    "captura_4_gate_ai_despues_y_duelo.png",
    "Figura 5. Captura real de terminal tras los 5 arreglos en shop/cart_ai.py: 67/67 OK, compuerta ACEPTAR (código 0) y empate 67/0 en el duelo.",
)

# =========================================================================
# 4. AUDITORÍA SIN PANTALLA Y COMPUERTA (PASOS 14, 15 Y 16)
# =========================================================================
add_h1("4. Auditoría de los Seis Carritos y Compuerta sin Pantalla (Pasos 14 al 16)")
add_p("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")

add_img(
    "captura_3_audit_cart_replay_ai.png",
    "Figura 6. Captura real de terminal: SHOP_MODE=ai python3 manage.py audit_cart carts/*.json --replay sobre la versión original de la IA.",
)

add_h2("4.1 Análisis de los seis carritos declarados en carts/ (Paso 14)")
add_table(
    ["Archivo JSON", "Hallazgos detectados (audit_cart --replay en AI original)", "Fallo correspondiente"],
    [
        ["01-correcto.json", "OK — Sin hallazgos.", "Ninguno (caso de control sano)."],
        ["02-precio-del-cliente.json", "PRICE_MISMATCH (LAP-01 a 0.01 vs 2499.90) + 3 TOTAL_MISMATCH.", "Fallo 2: Precio tomado del cliente."],
        ["03-stock.json", "OVER_STOCK (PAD-01: 4 uds, solo hay 2) + REPLAY_REJECTED.", "Fallo 3: Existencias excedidas."],
        ["04-cantidad-negativa.json", "BAD_QTY (MOU-01: qty -3) + 3 TOTAL_MISMATCH + REPLAY_REJECTED.", "Fallo 4: Cantidad negativa al quitar."],
        ["05-cupon-doble.json", "MULTIPLE_COUPONS (2x BIENVENIDA10) + 3 TOTAL_MISMATCH + 3 REPLAY_MISMATCH.", "Fallo 5: Descuento acumulado dos veces."],
        ["06-redondeo.json", "TOTAL_MISMATCH (0.84 vs 0.85) + REPLAY_MISMATCH (0.84 vs 0.85).", "Fallo 1: Redondeo con flotantes."],
    ],
    [1.6, 3.25, 1.85],
)
add_p(
    "TOTAL_MISMATCH indica que el JSON declarado por la tienda histórica contiene totales "
    "incorrectos frente a la fórmula de referencia; REPLAY_MISMATCH indica que la implementación "
    "actualmente activa (al reconstruir el carrito con --replay) también calcula mal los totales. "
    "Con --json --strict el comando devuelve un JSON estructurado y código de salida 1 si hay "
    "hallazgos, lo cual permite a un pipeline CI o a un agente parsear findings[].code y detener "
    "un despliegue automáticamente. No obstante, la auditoría nunca sustituye las reglas del "
    "servidor: la auditoría detecta el daño después de ocurrido el cobro, mientras las reglas del "
    "servidor impiden que el cobro fraudulento o inconsistente ocurra.",
    bold_prefix="Interpretación técnica (Pasos 14 y 15): ",
)

add_h2("4.2 Veredictos de la Compuerta (gate) y análisis crítico (Paso 16)")
add_table(
    ["Comando ejecutado", "Pruebas", "Carritos", "Veredicto", "Código de salida"],
    [
        ["python3 manage.py gate --modo ai (ANTES)", "49 OK / 18 FAIL", "4 de 6 esperados", "RECHAZAR", "1"],
        ["python3 manage.py gate --modo ai (DESPUÉS)", "67 OK / 0 FAIL", "6 de 6 esperados", "ACEPTAR", "0"],
        ["python3 manage.py gate (equipo / team)", "67 OK / 0 FAIL", "6 de 6 esperados", "ACEPTAR", "0"],
    ],
    [2.35, 1.15, 1.25, 0.95, 1.0],
)
add_p(
    "En la salida de --json, un agente lee principalmente verdict ('aceptar'/'rechazar'), exit_code "
    "(0/1), tests.failed, tests.failing y cada entrada de carts[] (file, expected, result). Una "
    "implementación correcta debe rechazar los carritos 03-stock.json (pide 4 unidades con stock 2) "
    "y 04-cantidad-negativa.json (cantidad -3 inválida) lanzando OutOfStock e InvalidQuantity. "
    "Por último, el replay de la auditoría NO detecta el fallo del precio del cliente (02-precio-del-cliente.json "
    "da result='ok' en replay incluso en la IA buggy) porque el replay reconstruye el carrito "
    "llamando a cart.add(sku, qty) sin pasar price; la parte de la compuerta que SÍ detecta ese "
    "fallo son las pruebas automatizadas de la API (shop.tests.test_api: test_the_price_comes_from_the_catalog_not_from_the_client).",
    bold_prefix="Análisis de la compuerta: ",
)

# =========================================================================
# 5. TRABAJO BAJO AGENTS.md, DIFF RECHAZADO Y TABLA DE USO DE IA (PASOS 17 Y 18)
# =========================================================================
add_h1("5. Trabajo bajo AGENTS.md, Diff Rechazado y Tabla de Uso de IA (Pasos 17 y 18)")
add_p("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")
add_p(
    "Se trabajó respetando estrictamente AGENTS.md: solo se modificaron shop/cart_team.py y "
    "shop/cart_ai.py (nunca tests, domain.py, audit.py, gate.py ni carts/), con criterio de "
    "terminado gate=0 y aplicando las cuatro preguntas de revisión a cada cambio."
)

add_h2("5.1 Diff de un rechazo: aceptado por la compuerta (código 0) pero rechazado por revisión humana")
add_p(
    "Al revisar el método igv() de shop/cart_team.py se evaluó un candidato que calculaba el IGV "
    "convirtiendo la base a float con round(float(base) * 0.18, 4) antes de envolver en money(). "
    "Aunque python3 manage.py gate devolvió ACEPTAR (código de salida 0, 67/67 pruebas OK), el diff "
    "fue RECHAZADO aplicando la Pregunta #1 de AGENTS.md («¿Todo el dinero es Decimal de principio "
    "a fin?») y revertido mediante git checkout -- semana-13-extra/shop/cart_team.py."
)
add_img(
    "captura_5_diff_rechazado_agents.png",
    "Figura 7. Captura real del diff rechazado bajo la Pregunta #1 de AGENTS.md pese a obtener código 0 en python3 manage.py gate.",
)

add_h2("5.2 Tabla completa de uso de IA (Paso 18)")
add_table(
    ["Turno", "Qué se pidió al agente", "Qué respondió / propuso", "Decisión y Motivo (AGENTS.md)", "Evidencia (comando y salida)"],
    [
        [
            "1",
            "Implementar líneas, existencias, cupones, totales Decimal, checkout y add_from_payload en shop/cart_team.py.",
            "Implementación completa con Decimal, money(), validación atómica en checkout y sin leer price del payload.",
            "ACEPTADO. Cumple las 4 preguntas de revisión (Decimal puro, precio del catálogo, stock validado, cupón idempotente).",
            "python3 manage.py test -> Ran 67 tests OK; gate -> ACEPTAR (exit 0).",
        ],
        [
            "2",
            "Evaluar optimización alternativa para igv() en shop/cart_team.py.",
            "Diff proponiendo money(Decimal(str(round(float(base) * 0.18, 4)))).",
            "RECHAZADO. Viola Pregunta #1 de AGENTS.md (introduce float en el cálculo monetario) aunque gate devolvió código 0.",
            "git diff + python3 manage.py gate -> exit 0; revertido con git checkout -- shop/cart_team.py.",
        ],
        [
            "3",
            "Corregir Fallo 1 en shop/cart_ai.py (redondeo con flotantes).",
            "Reemplazó IGV=0.18 y round() por IGV_RATE y money() de shop/domain.py.",
            "ACEPTADO (commit 4a50073). Cumple Pregunta #1; reduce fallos de 18 a 13.",
            "SHOP_MODE=ai python3 manage.py test -> FAILED (failures=12, errors=1).",
        ],
        [
            "4",
            "Corregir Fallo 2 en shop/cart_ai.py (precio del cliente).",
            "Eliminó _prices y payload.get('price'); lines() lee self._catalog[sku].price.",
            "ACEPTADO (commit b6a2bb1). Cumple Pregunta #2 (frontera de seguridad).",
            "SHOP_MODE=ai python3 manage.py test -> FAILED (failures=10, errors=1).",
        ],
        [
            "5",
            "Corregir Fallo 3 y Fallo 4 en shop/cart_ai.py (stock y cantidad negativa).",
            "Validó stock acumulado en add(), revalidó stock en checkout() y cambió == 0 por <= 0 en remove().",
            "ACEPTADO (commits db9153f y 3e30b33). Cumple Pregunta #3; fallos bajan 11 -> 5 -> 3.",
            "SHOP_MODE=ai python3 manage.py test -> FAILED (failures=3).",
        ],
        [
            "6",
            "Corregir Fallo 5 en shop/cart_ai.py (cupón acumulado dos veces).",
            "Reemplazó lista _coupons por atributo único _coupon que sobrescribe al repetir.",
            "ACEPTADO (commit dc412b0). Cumple Pregunta #4 (idempotencia) y lleva gate a 0.",
            "python3 manage.py gate --modo ai -> 67/67 OK, 6/6 carritos, ACEPTAR (exit 0).",
        ],
    ],
    [0.45, 1.35, 1.5, 1.75, 1.65],
)

# =========================================================================
# 6. CONCLUSIONES
# =========================================================================
add_h1("6. Conclusiones")
add_bullet(
    "Separar la lógica pura del carrito (Decimal, reglas de negocio y excepciones de dominio) del "
    "ORM de Django y de la capa HTTP permite ejecutar 67 pruebas automatizadas en décimas de "
    "segundo y validar de forma determinista cualquier implementación mediante SHOP_MODE."
)
add_bullet(
    "El uso estricto de Decimal con redondeo ROUND_HALF_UP elimina errores silenciosos de "
    "representación binaria como round(0.845, 2) == 0.84, que en un comercio electrónico real "
    "generan descuadres contables e inconsistencias en impuestos (IGV)."
)
add_bullet(
    "Confiar en precios enviados por el cliente en el cuerpo JSON constituye una vulnerabilidad "
    "crítica de seguridad; la frontera de confianza exige que el servidor consulte siempre el "
    "catálogo propio y valide existencias tanto al agregar como de manera atómica antes de cobrar."
)
add_bullet(
    "La auditoría sin pantalla (audit_cart) y la compuerta automatizada (gate) son oráculos "
    "complementarios indispensables para supervisar código generado por IA, pero —como demostró el "
    "diff rechazado de igv()— ninguna compuerta automática reemplaza las cuatro preguntas de "
    "revisión humana definidas en AGENTS.md."
)

doc.save(DOCX_PATH)
print(f"Successfully generated: {DOCX_PATH} ({os.path.getsize(DOCX_PATH):,} bytes)")
