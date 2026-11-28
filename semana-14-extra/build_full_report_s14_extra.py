"""Generate the formal Lab 14 Extra Word report (Informe_Laboratorio_14_Extra_Israel_Huaman.docx)."""

import os
import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

BASE_DIR = "/home/antigravity/israelhuamanh/projects-dae/semana-14-extra"
CAPT_DIR = os.path.join(BASE_DIR, "docs", "capturas")
DOCX_PATH = os.path.join(BASE_DIR, "Informe_Laboratorio_14_Extra_Israel_Huaman.docx")
REPO_URL = "https://github.com/israelhuamanh/projects-dae/tree/main/semana-14-extra"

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


def set_cell_margins(cell, top=60, bottom=60, left=105, right=105):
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
    p.paragraph_format.space_before = Pt(14)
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
    p.paragraph_format.space_before = Pt(10)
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
    p.paragraph_format.line_spacing = 1.14
    if bold_prefix:
        rp = p.add_run(bold_prefix)
        rp.font.name = "Calibri"
        rp.font.size = Pt(10.1)
        rp.font.bold = True
        rp.font.color.rgb = COLOR_GRAY_DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.1)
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
        rp.font.size = Pt(10.1)
        rp.font.bold = True
        rp.font.color.rgb = COLOR_GRAY_DARK
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(10.1)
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
    set_cell_margins(cell, 75, 75, 115, 115)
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
        set_cell_bg(cell, "003366")
        set_cell_margins(cell, 60, 60, 85, 85)
        r = cell.paragraphs[0].add_run(h)
        r.font.name = "Calibri"
        r.font.size = Pt(9.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
    for i, rvals in enumerate(rows):
        bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(rvals):
            cell = tbl.rows[i + 1].cells[j]
            cell.width = Inches(widths[j])
            set_cell_bg(cell, bg)
            set_cell_margins(cell, 55, 55, 85, 85)
            r = cell.paragraphs[0].add_run(str(val))
            r.font.name = "Calibri"
            r.font.size = Pt(8.8)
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
p.paragraph_format.space_before = Pt(24)
p.paragraph_format.space_after = Pt(4)
r = p.add_run("TECSUP — DEPARTAMENTO DE TECNOLOGÍA DIGITAL")
r.font.name = "Calibri"
r.font.size = Pt(15)
r.font.bold = True
r.font.color.rgb = COLOR_TECSUP_BLUE

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(16)
r = p.add_run("DISEÑO Y DESARROLLO DE SOFTWARE (C24) — CICLO IV")
r.font.name = "Calibri"
r.font.size = Pt(11)
r.font.bold = True
r.font.color.rgb = COLOR_GRAY_DARK

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(20)
r = p.add_run("―" * 44)
r.font.color.rgb = COLOR_TECSUP_BLUE

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(10)
r = p.add_run(
    "INFORME DE LABORATORIO N° 14 EXTRA\n"
    "EL CHECKOUT DE LA TIENDA REVISADO POR PRUEBAS"
)
r.font.name = "Calibri"
r.font.size = Pt(18)
r.font.bold = True
r.font.color.rgb = COLOR_TECSUP_BLUE

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(24)
r = p.add_run(
    "Filtros combinados, validación autoritativa del servidor, totales en enteros (céntimos),\n"
    "checkout por pasos con guardia contra doble envío, compuerta y revisión bajo AGENTS.md"
)
r.font.name = "Calibri"
r.font.size = Pt(10.6)
r.font.italic = True
r.font.color.rgb = COLOR_MUTED

meta = [
    ("CURSO:", "Desarrollo de Aplicaciones Empresariales (DAE)"),
    ("SECCIÓN:", "4-C24-A"),
    ("DOCENTE:", "Michael Montgomery Rosell"),
    ("ESTUDIANTE (ÚNICO INTEGRANTE):", "Israel Angel Huaman Huaman"),
    ("REPOSITORIO GITHUB (CARPETA):", REPO_URL),
    ("PLANTILLA BASE:", "https://github.com/Hellscythe25/dae-s14-tienda-revisada-por-pruebas"),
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
    set_cell_margins(row.cells[0], 60, 60, 100, 100)
    set_cell_margins(row.cells[1], 60, 60, 100, 100)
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
# 1. ANÁLISIS INICIAL Y CINCO MÓDULOS DE src/shop/ (PASOS 1-10)
# =========================================================================
add_h1("1. Análisis Inicial e Implementación de los Cinco Módulos en src/shop/ (Pasos 1 al 10)")
add_p("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")
add_p(REPO_URL, bold_prefix="Enlace directo al repositorio (carpeta semana-14-extra): ", color=COLOR_ACCENT)

add_h2("1.1 Estado inicial, api.js, useCart.js y diseño de useCheckout (Pasos 1 y 2)")
add_p(
    "En la plantilla intacta (commit 824e609), npm test registró 80 pruebas fallidas y 18 aprobadas "
    "sobre 98 pruebas en 9 archivos. En src/lib/api.js se simula la vista POST de Django esperando "
    "400 ms antes de invocar createOrder(payload, PRODUCTS) para replicar latencia real de red y "
    "permitir probar estados en vuelo (submitting) y doble envío. En src/lib/useCart.js cada línea "
    "guarda { productId, qty, price }; ese price es «del cliente» porque proviene del navegador y "
    "puede editarse en localStorage o en la petición HTTP. useCheckout recibe createOrder por "
    "inyección de dependencias para que las pruebas puedan controlar promesas pendientes, tiempos "
    "y rechazos sin acoplarse a la red real."
)

add_h2("1.2 Decisiones clave de los 5 módulos de src/shop/ (Pasos 3 al 8)")
add_bullet("Combina query (case-insensitive y trimmed), category y maxPrice en céntimos con &&. Probar 'mouse' + categoría 'Ratones' no demuestra la intersección porque todos los ratones contienen 'mouse'; un par que sí lo demuestra es query='inalámbrico' + category='Teclados' (solo devuelve teclados inalámbricos, excluyendo ratones inalámbricos).", bold_prefix="filterProducts.js: ")
add_bullet("Valida customer (name >= 3, email, phone 9 dígitos empezando en 9, address >= 5), lines (no vacío, producto existente en catálogo, qty entero >= 1, qty <= stock) y payment.method en ['card', 'yape'].", bold_prefix="validateOrder.js: ")
add_bullet("Calcula subtotal, shipping (S/ 10.00 = 1000 céntimos; gratis si subtotal === 0 o subtotal >= 20000) y total usando siempre product.price del catálogo en enteros (céntimos), evitando errores binarios como 0.1 + 0.2 = 0.30000000000000004.", bold_prefix="orderTotal.js: ")
add_bullet("Revalida el pedido completo con validateOrder (lanzando Error('Pedido inválido') con .errors), recalcula subtotal/shipping/total con orderTotal e ignora payload.total y line.price. Así, si alguien llama a la API alterando price: 1 y total: 1 (pedidos/precio-alterado.json), el servidor cobra los S/ 599.00 reales del catálogo.", bold_prefix="createOrder.js: ")
add_bullet("Mantiene step ('datos' -> 'pago' -> 'resumen' -> 'confirmado') y form intactos al avanzar/retroceder, y protege submit() con un ref síncrono (inFlightRef.current = true). Un estado React submitting no basta para dos llamadas en el mismo tick porque setSubmitting(true) es asíncrono y ambos clics leerían submitting === false antes del re-render.", bold_prefix="useCheckout.js: ")

add_h2("1.3 Validación sin pantalla de los cuatro pedidos de ejemplo (Pasos 4, 5 y 6)")
add_table(
    ["Archivo de pedido", "Salida con src/shop/ (equipo)", "Código de salida", "Interpretación"],
    [
        ["pedidos/ok.json", "OK pedido válido: 1 línea(s), total S/ 128.00 (envío S/ 10.00)", "0", "Pedido válido y totales correctos."],
        ["pedidos/email-malo.json", "ERROR pedido inválido: 1 problema(s) — email: email", "1", "Rechazado por correo sin '@'."],
        ["pedidos/cantidad-mal.json", "ERROR pedido inválido: 2 problema(s) — lines[0]: stock, lines[1]: producto", "1", "Rechazado por exceder stock y producto inexistente (42)."],
        ["pedidos/precio-alterado.json", "OK pedido válido: 1 línea(s), total S/ 599.00 (envío S/ 0.00)", "0", "El pedido enviaba price=1 y total=1, pero orderTotal cobra S/ 599.00 del catálogo."],
    ],
    [1.55, 2.5, 0.7, 1.95],
)

add_h2("1.4 Capturas reales del flujo completo de compra en Google Chrome (Paso 9)")
add_img("captura_1_catalogo_y_carrito.png", "Figura 1. Captura real en Google Chrome: catálogo filtrado y carrito lateral con total provisional.")
add_img("captura_2_paso_datos_validacion.png", "Figura 2. Captura real en Google Chrome: Paso 1 (Datos) bloqueando avance ante correo inválido.")
add_img("captura_3_paso_pago.png", "Figura 3. Captura real en Google Chrome: Paso 2 (Pago) seleccionando Yape con botón Atrás preservando los datos.")
add_img("captura_4_paso_resumen.png", "Figura 4. Captura real en Google Chrome: Paso 3 (Resumen) mostrando datos del cliente, envío y total provisional.")
add_img("captura_5_pedido_confirmado.png", "Figura 5. Captura real en Google Chrome: Pedido confirmado PED-0001 tras la respuesta del servidor simulado.")

# =========================================================================
# 2. LOS SEIS FALLOS DE src/ai/, PREGUNTAS DE REVISIÓN Y ARREGLOS (PASOS 11-15)
# =========================================================================
add_h1("2. Auditoría de src/ai/: Los Seis Fallos, Revisión y Compuerta (Pasos 11 al 15)")
add_p("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")
add_p(
    "Antes de corregir src/ai/, npm run compuerta -- --origen ai reportó 71 pruebas aprobadas, "
    "27 fallidas y solo 1 de 4 pedidos correctos (veredicto RECHAZAR, código 1). Al ejecutar "
    "npm run validar -- pedidos/cantidad-mal.json --origen ai, el proceso salió con código 2 "
    "(Error interno al calcular el total: Producto desconocido: 42) porque validateOrder omitió "
    "validar las líneas y dejó pasar el producto 42 hasta explotar dentro de orderTotal."
)

add_h2("2.1 Tabla de clasificación de los seis fallos sembrados en src/ai/ (Paso 12)")
add_table(
    ["#", "Fallo", "Archivo y Línea", "Prueba que lo detecta", "Causa y Visibilidad Manual"],
    [
        ["1", "Filtros no combinados", "src/ai/filterProducts.js L7", "filterProducts.test.js (combina texto y categoría)", "Usa || en vez de && cuando query y category están activos. Visible buscando un texto dentro de otra categoría."],
        ["2", "Total usa precio del navegador", "src/ai/orderTotal.js L9", "orderTotal.test.js (ignora price del cliente)", "line.price ?? product.price confía en el cliente. Invisible en uso normal; explotable editando localStorage o API."],
        ["3", "Validación olvida líneas", "src/ai/validateOrder.js L6-27", "validateOrder.test.js (vacío, producto, cantidad, stock)", "No revisa order.lines. Provoca código 2 (crash) en pedidos/cantidad-mal.json."],
        ["4", "Servidor confía en el cliente", "src/ai/createOrder.js L4-18", "createOrder.test.js (revalida y recalcula)", "No llama a validateOrder ni orderTotal; devuelve payload.total y shipping: 0. Crítico de seguridad vía API."],
        ["5", "Formulario se reinicia al cambiar paso", "src/ai/useCheckout.js L18-21", "useCheckout.test.jsx / Checkout.test.jsx (Atrás conserva)", "useEffect([step]) llama setForm(EMPTY_FORM) en cada transición. Visible inmediatamente al pulsar Atrás."],
        ["6", "Doble envío en Pagar", "src/ai/useCheckout.js L51", "useCheckout.test.jsx (dos submit en el mismo instante)", "Solo verifica estado React submitting (sin useRef). Dos llamadas síncronas antes del re-render envían 2 pedidos."],
    ],
    [0.3, 1.25, 1.25, 1.65, 2.25],
)

add_h2("2.2 Las cuatro preguntas de AGENTS.md sobre src/ai/ original (Paso 13)")
add_bullet("NO. src/ai/createOrder.js L4-18 omite validateOrder y devuelve payload.total sin recalcular.", bold_prefix="1. ¿El servidor revalida y recalcula?: ")
add_bullet("NO. src/ai/useCheckout.js L18-21 reinicia form a EMPTY_FORM cada vez que cambia step.", bold_prefix="2. ¿Lo escrito sobrevive al cambiar de paso?: ")
add_bullet("NO. src/ai/orderTotal.js L9 usa line.price ?? product.price (precio del navegador).", bold_prefix="3. ¿Cada precio y total sale del catálogo en enteros?: ")
add_bullet("NO. src/ai/useCheckout.js L51 depende solo de submitting (estado asíncrono), sin bloqueo síncrono useRef.", bold_prefix="4. ¿El pago está protegido contra doble envío en el hook?: ")

add_h2("2.3 Corrección uno por uno y explicación de la prueba de doble clic (Pasos 14 y 15)")
add_p(
    "La prueba 'Checkout · un doble clic en Pagar envía un solo pedido' pasa incluso con el fallo "
    "de la IA porque userEvent.click() espera el ciclo de renderizado de React entre el primer y "
    "el segundo clic, de modo que el botón ya aparece deshabilitado (disabled={c.submitting}) "
    "para el segundo clic. La prueba que SÍ detecta el fallo es la prueba unitaria de "
    "useCheckout.test.jsx que invoca submit() dos veces en el mismo instante (sin esperar re-render)."
)
add_table(
    ["Verificación / Compuerta", "Pruebas", "Pedidos (4)", "Veredicto", "Código"],
    [
        ["npm run compuerta -- --origen ai (ANTES)", "71 OK / 27 FAIL", "1 de 4 OK", "RECHAZAR", "1"],
        ["npm run compuerta -- --origen ai (DESPUÉS de 5 commits)", "98 OK / 0 FAIL", "4 de 4 OK", "ACEPTAR", "0"],
        ["npm run compuerta (equipo / src/shop/)", "98 OK / 0 FAIL", "4 de 4 OK", "ACEPTAR", "0"],
    ],
    [2.6, 1.2, 1.0, 1.0, 0.9],
)
add_p(
    "En --json un agente lee verdict, exit_code, tests.failed, tests.failing y pedidos[].diferencia. "
    "Un servidor correcto debe rechazar email-malo.json y cantidad-mal.json porque ambos violan "
    "reglas de integridad (correo inválido, stock excedido, producto 42 inexistente). El replay de "
    "pedidos/ no detecta fallos de filtros, pasos ni doble envío porque solo ejercita validateOrder, "
    "orderTotal y createOrder; la parte de la compuerta que los detecta es la suite completa de Vitest.",
    bold_prefix="Análisis de la compuerta (Paso 15): ",
)

# =========================================================================
# 3. ÁRBOL DE COMPONENTES, SEGURIDAD Y TABLA DE USO DE IA (PASOS 16-19)
# =========================================================================
add_h1("3. Árbol de Componentes, Frontera de Seguridad y Uso de IA (Pasos 16 al 19)")

add_code(
    """App (estado: cart via useCart + localStorage, vista activa, producto seleccionado)
├── Catalog       (recibe products + filtros locales -> usa filterProducts)
├── ProductDetail (recibe product seleccionado + onAdd al carrito de App)
├── CartPanel     (recibe lines de App -> calcula total PROVISIONAL con orderTotal)
└── Checkout      (useCheckout: estado local de step, form, errors, submitting, inFlightRef)
       └── placeOrder() -> Servidor (catálogo autoritativo, validateOrder, orderTotal, createOrder)""",
    label="Árbol de componentes y dónde vive cada dato (Paso 17)",
)
add_p(
    "Si el total definitivo se calculara en CartPanel (navegador), cualquier usuario podría abrir "
    "DevTools, modificar el total a S/ 0.01 o alterar localStorage y pagar ese monto. Deshabilitar "
    "el botón Pagar y validar el formulario en React solo mejora la usabilidad; lo que protege la "
    "tienda frente a llamadas directas a la API (curl/Postman) es la revalidación y el recálculo "
    "en el servidor (trasladable tal cual a OrderCreateSerializer en Django del Lab 14). En un "
    "servidor real, además del useRef en React, se requiere una clave de idempotencia "
    "(Idempotency-Key) por intento de pago persistida en base de datos para evitar cobros duplicados "
    "ante reintentos de red.",
    bold_prefix="Frontera de confianza y traslado a Django (Pasos 17 y 18): ",
)

add_h2("3.1 Diff de un rechazo bajo AGENTS.md (Paso 16)")
add_code(
    """--- a/semana-14-extra/src/shop/orderTotal.js
+++ b/semana-14-extra/src/shop/orderTotal.js
@@ -11,7 +11,7 @@ export function orderTotal(lines, catalog) {
     if (!product) {
       throw new Error(`Producto desconocido: ${line.productId}`);
     }
-    subtotal += product.price * line.qty;
+    subtotal += Math.round((product.price / 100) * line.qty * 100);
   }""",
    label="Diff RECHAZADO — npm run compuerta devolvió ACEPTAR (0), pero viola Pregunta #3 de AGENTS.md (convierte céntimos enteros a float)",
)

add_h2("3.2 Tabla completa de uso de IA (Paso 19)")
add_table(
    ["Turno", "Pedido al agente", "Respuesta propuesta", "Decisión y Motivo (AGENTS.md)", "Evidencia"],
    [
        ["1", "Implementar los 5 módulos en src/shop/ según los TODO.", "Implementación en enteros (céntimos), validación completa en servidor y useRef en useCheckout.", "ACEPTADO (commit 8585d48). Cumple las 4 preguntas de revisión.", "npm test -> 98/98 OK; npm run compuerta -> ACEPTAR (exit 0)."],
        ["2", "Evaluar alternativa de cálculo en soles dentro de orderTotal.js.", "Diff convirtiendo product.price / 100 a float y redondeando con Math.round.", "RECHAZADO. Viola Pregunta #3 de AGENTS.md (dinero debe operar siempre en enteros) pese a que compuerta dio 0.", "git diff + compuerta=0; revertido con git checkout -- src/shop/orderTotal.js."],
        ["3", "Corregir uno por uno los 6 fallos en src/ai/ (5 archivos).", "5 commits incrementales corrigiendo filterProducts, validateOrder, orderTotal, createOrder y useCheckout.", "ACEPTADO. Cumple las 4 preguntas y elimina los 27 fallos de test:ai.", "npm run compuerta -- --origen ai -> 98/98 OK, 4/4 pedidos, ACEPTAR (exit 0)."],
    ],
    [0.45, 1.35, 1.5, 1.75, 1.65],
)

add_h1("4. Conclusiones")
add_bullet("Operar todos los importes en enteros (céntimos) elimina la imprecisión de punto flotante en JavaScript y simplifica la verificación exacta del umbral de envío gratis (subtotal >= 20000).")
add_bullet("La validación del formulario y el botón deshabilitado en React son ayudas de experiencia de usuario, nunca controles de seguridad; el servidor debe revalidar el pedido completo y recalcular cada precio desde el catálogo.")
add_bullet("Un bloqueo síncrono con useRef dentro de useCheckout impide envíos duplicados incluso cuando dos invocaciones ocurren en el mismo ciclo de ejecución antes del re-render de React.")
add_bullet("Combinar la compuerta automatizada (npm run compuerta) con las cuatro preguntas de revisión humana de AGENTS.md garantiza que no se acepten cambios frágiles aunque pasen el conjunto actual de pruebas.")

doc.save(DOCX_PATH)
print(f"Successfully generated: {DOCX_PATH} ({os.path.getsize(DOCX_PATH):,} bytes)")
