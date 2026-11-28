"""Generate the formal Lab 15 Word report (Informe_Laboratorio_15_Israel_Huaman.docx)."""

import os
import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor

BASE_DIR = "/home/antigravity/israelhuamanh/projects-dae/semana-15"
CAPT_DIR = os.path.join(BASE_DIR, "docs", "capturas")
DOCX_PATH = os.path.join(BASE_DIR, "Informe_Laboratorio_15_Israel_Huaman.docx")
REPO_URL = "https://github.com/israelhuamanh/projects-dae/tree/main/semana-15"

COLOR_TECSUP_BLUE = RGBColor(0, 51, 102)
COLOR_ACCENT = RGBColor(37, 99, 235)
COLOR_GRAY_DARK = RGBColor(45, 55, 72)
COLOR_MUTED = RGBColor(100, 116, 139)

doc = docx.Document()
for s in doc.sections:
    s.top_margin = Inches(0.9)
    s.bottom_margin = Inches(0.9)
    s.left_margin = Inches(0.9)
    s.right_margin = Inches(0.9)


def set_bg(cell, hex_c):
    cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_c}"/>'))


def set_pad(cell, top=60, bottom=60, left=105, right=105):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        n = OxmlElement(f"w:{m}")
        n.set(qn("w:w"), str(val))
        n.set(qn("w:type"), "dxa")
        tcMar.append(n)
    tcPr.append(tcMar)


def add_h1(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(t)
    r.font.name = "Calibri"
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = COLOR_TECSUP_BLUE


def add_h2(t):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(t)
    r.font.name = "Calibri"
    r.font.size = Pt(12)
    r.font.bold = True
    r.font.color.rgb = COLOR_TECSUP_BLUE


def add_p(t, bold_prefix="", color=COLOR_GRAY_DARK):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4.5)
    p.paragraph_format.line_spacing = 1.14
    if bold_prefix:
        rp = p.add_run(bold_prefix)
        rp.font.name = "Calibri"
        rp.font.size = Pt(10.1)
        rp.font.bold = True
        rp.font.color.rgb = COLOR_GRAY_DARK
    r = p.add_run(t)
    r.font.name = "Calibri"
    r.font.size = Pt(10.1)
    r.font.color.rgb = color


def add_bullet(t, bold_prefix=""):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2.5)
    p.paragraph_format.line_spacing = 1.13
    if bold_prefix:
        rp = p.add_run(bold_prefix)
        rp.font.name = "Calibri"
        rp.font.size = Pt(10.1)
        rp.font.bold = True
        rp.font.color.rgb = COLOR_GRAY_DARK
    r = p.add_run(t)
    r.font.name = "Calibri"
    r.font.size = Pt(10.1)
    r.font.color.rgb = COLOR_GRAY_DARK


def add_table(headers, rows, widths):
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    for j, w in enumerate(widths):
        tbl.columns[j].width = Inches(w)
    for j, h in enumerate(headers):
        c = tbl.rows[0].cells[j]
        c.width = Inches(widths[j])
        set_bg(c, "003366")
        set_pad(c)
        r = c.paragraphs[0].add_run(h)
        r.font.name = "Calibri"
        r.font.size = Pt(9.0)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
    for i, rvals in enumerate(rows):
        bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
        for j, v in enumerate(rvals):
            c = tbl.rows[i + 1].cells[j]
            c.width = Inches(widths[j])
            set_bg(c, bg)
            set_pad(c, 55, 55, 85, 85)
            r = c.paragraphs[0].add_run(str(v))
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


# PORTADA
for txt, sz, bold, sp, col in [
    ("TECSUP — DEPARTAMENTO DE TECNOLOGÍA DIGITAL", 15, True, 4, COLOR_TECSUP_BLUE),
    ("DISEÑO Y DESARROLLO DE SOFTWARE (C24) — CICLO IV", 11, True, 18, COLOR_GRAY_DARK),
    ("―" * 44, 11, False, 20, COLOR_TECSUP_BLUE),
    ("INFORME DE LABORATORIO N° 15\nSEGURIDAD EN UNA APLICACIÓN DE COMERCIO ELECTRÓNICO", 18, True, 10, COLOR_TECSUP_BLUE),
    ("Migración a SimpleJWT (Bearer + Auto-Refresh), permisos por recurso (is_staff), defensa anti-IDOR (404), variables de entorno y auditoría de seguridad", 10.6, False, 24, COLOR_MUTED),
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(sp)
    r = p.add_run(txt)
    r.font.name = "Calibri"
    r.font.size = Pt(sz)
    r.font.bold = bold
    r.font.color.rgb = col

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
    set_bg(row.cells[0], "EBF3FA")
    set_bg(row.cells[1], "FAFAFA")
    set_pad(row.cells[0])
    set_pad(row.cells[1])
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

# 1. JWT, PERMISOS POR RECURSO Y VARIABLES DE ENTORNO
add_h1("1. Autenticación SimpleJWT, Permisos por Recurso y Variables de Entorno (Pasos 1-10)")
add_p("Israel Angel Huaman Huaman", bold_prefix="Alumno responsable: ")
add_p(REPO_URL, bold_prefix="Enlace directo al repositorio (carpeta semana-15): ", color=COLOR_ACCENT)
add_p(
    "Partiendo de semana-14, se instaló djangorestframework-simplejwt y se configuró "
    "JWTAuthentication como autenticador por defecto y IsAuthenticated como permiso global en "
    "config/settings.py, con vida de access token de 15 minutos y refresh token de 1 día "
    "(parametrizados por variables de entorno). En React, apiClient.js concentra tokenStore "
    "(usando sessionStorage sin imprimir tokens en consola), inyecta Authorization: Bearer y ante "
    "un 401 intenta refrescar una vez contra /api/auth/token/refresh/ antes de cerrar sesión."
)

add_h2("1.1 Matriz de permisos por recurso (Paso 5)")
add_table(
    ["Recurso / Ruta", "Sin token", "Cliente autenticado (is_staff=False)", "Personal (is_staff=True)"],
    [
        ["GET /api/catalog/products/ y categories/", "200 OK (Público)", "200 OK", "200 OK"],
        ["POST/PATCH/DELETE /api/catalog/...", "401 Unauthorized", "403 Forbidden (IsStaffOrReadOnly)", "201 / 200 / 204 OK"],
        ["POST /api/auth/token/ y /refresh/", "200 OK / 401", "200 OK", "200 OK"],
        ["GET/POST /api/orders/", "401 Unauthorized", "200 OK (solo suyos) / 201 Created", "200 OK / 201 Created"],
        ["GET /api/orders/<id>/ (ajeno)", "401 Unauthorized", "404 Not Found (anti-IDOR)", "404 Not Found (por dueño)"],
    ],
    [2.1, 1.25, 1.85, 1.5],
)

add_h2("1.2 Evidencias reales en Google Chrome y auditoría HTTP en vivo")
add_img("captura_1_login_jwt.png", "Figura 1. Captura real en Google Chrome de LoginPage autenticando contra SimpleJWT (/api/auth/token/).")
add_img("captura_2_catalogo_jwt_sesion.png", "Figura 2. Captura real en Google Chrome tras iniciar sesión con Bearer JWT: catálogo público y sesión activa en Navbar.")
add_img("captura_3_mis_pedidos_jwt.png", "Figura 3. Captura real en Google Chrome de MyOrdersPage cargando el pedido creado por servidor ($339.00, ignorando total=0.01 manipulado).")
add_img("captura_4_auditoria_seguridad_api.png", "Figura 4. Captura real de auditoría en vivo: JWT obtain/refresh, 401 vs 200 en pedidos, 403 en alta de catálogo por cliente, total recalculado en servidor y 404 anti-IDOR.")

# 2. INFORME DE AUDITORÍA DE SEGURIDAD (PASOS 11-12)
add_h1("2. Informe de Auditoría de Seguridad de la Tienda (Pasos 11 y 12)")
add_table(
    ["#", "Control de Auditoría", "Hallazgo encontrado", "Corrección aplicada", "Pendiente para producción"],
    [
        ["1", "Autenticación con caducidad", "Semana 14 usaba Token estático sin expiración.", "Migrado a SimpleJWT (access 15 min, refresh 1 día) + interceptor de refresco automático.", "Activar rotación/blacklist de refresh tokens y cookies HttpOnly."],
        ["2", "Longitud de clave HMAC (HS256)", "PyJWT emitió InsecureKeyLengthWarning (clave dev < 32 bytes).", "Clave fallback de desarrollo ampliada a >= 32 bytes y SECRET_KEY delegada a env var.", "Inyectar clave aleatoria de 64+ bytes desde Vault/Secrets Manager."],
        ["3", "Permisos en catálogo", "En S13/S14 cualquier usuario anónimo podía hacer POST/DELETE en catálogo.", "Creado IsStaffOrReadOnly en catalog/permissions.py (401 anónimo, 403 cliente, 201 staff).", "Añadir roles granulares (gestor de inventario vs soporte)."],
        ["4", "Integridad del total del pedido", "Riesgo de envío de total=0.01 o price=0.01 desde cliente.", "Verificado y cubierto por prueba: OrderCreateSerializer recalcula desde Product.price ($339.00).", "Añadir Idempotency-Key para pagos reales en Semana 16."],
        ["5", "Control de acceso horizontal (IDOR)", "Faltaba endpoint de detalle filtrado estrictamente por dueño.", "Implementado OrderDetailAPIView con get_object_or_404(Order.objects.filter(user=request.user)).", "Registrar intentos 404 repetidos en logs de auditoría SIEM."],
        ["6", "Secretos y configuración por entorno", "CORS y DEBUG estaban fijos en settings.py.", "Extraídos a variables de entorno + .env.example en backend y frontend (solo VITE_API_ROOT_URL). Verificado 0 secretos en git.", "Desactivar DEBUG=False, activar HTTPS/HSTS y Secure cookies."],
    ],
    [0.3, 1.25, 1.55, 1.85, 1.75],
)

# 3. CONCLUSIONES
add_h1("3. Conclusiones")
add_bullet("Migrar de Token estático a SimpleJWT con caducidad de 15 minutos y refresco transparente en el interceptor de Axios reduce drásticamente la ventana de exposición de credenciales sin degradar la experiencia del usuario.")
add_bullet("Diferenciar explícitamente permisos por recurso (lectura pública de catálogo, escritura exclusiva para is_staff y pedidos protegidos con IsAuthenticated) corrige una vulnerabilidad crítica de escalada de privilegios presente en las versiones previas.")
add_bullet("Responder 404 Not Found cuando un cliente intenta consultar un pedido ajeno (/api/orders/<id>/) previene tanto la fuga de datos (IDOR) como la enumeración de identificadores existentes.")
add_bullet("Externalizar claves y orígenes CORS a variables de entorno y comprobar que en React solo se exponga la URL pública del API garantiza que ningún secreto quede versionado en el repositorio.")

doc.save(DOCX_PATH)
print(f"Successfully generated: {DOCX_PATH} ({os.path.getsize(DOCX_PATH):,} bytes)")
