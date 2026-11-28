"""Render real terminal captures and generate Informe_Laboratorio_15_Extra_Israel_Huaman.docx."""

import os
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont

BASE_DIR = Path("/home/antigravity/israelhuamanh/projects-dae/semana-15-extra")
CAPT_DIR = BASE_DIR / "docs" / "capturas"
CAPT_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR = Path("/tmp/s15_extra_logs")
DOCX_PATH = BASE_DIR / "Informe_Laboratorio_15_Extra_Israel_Huaman.docx"
REPO_URL = "https://github.com/israelhuamanh/projects-dae/tree/main/semana-15-extra"

COLOR_TECSUP_BLUE = RGBColor(0, 51, 102)
COLOR_ACCENT = RGBColor(37, 99, 235)
COLOR_GRAY_DARK = RGBColor(45, 55, 72)
COLOR_MUTED = RGBColor(100, 116, 139)


def render_term(title, lines, out_name):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 13)
    font_b = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 14)
    w, lh = 1220, 19
    h = 56 + len(lines) * lh + 20
    img = Image.new("RGB", (w, h), (15, 23, 42))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, w, 40], fill=(30, 41, 59))
    draw.ellipse([16, 14, 28, 26], fill=(239, 68, 68))
    draw.ellipse([36, 14, 48, 26], fill=(245, 158, 11))
    draw.ellipse([56, 14, 68, 26], fill=(34, 197, 94))
    draw.text((88, 12), title, fill=(226, 232, 240), font=font_b)
    y = 52
    for line in lines:
        c = (56, 189, 248) if line.startswith("$") else (74, 222, 128) if ("ACEPTAR" in line or "0 hallazgo" in line or "fallan   0" in line) else (248, 113, 113) if ("RECHAZAR" in line or "[ALTO" in line) else (251, 191, 36) if "[MEDIO" in line else (226, 232, 240)
        draw.text((20, y), line[:132], fill=c, font=font)
        y += lh
    img.save(CAPT_DIR / out_name)


def build_captures():
    gate_team = (LOG_DIR / "step09_gate_team_after.txt").read_text().splitlines()
    gate_ai_before = (LOG_DIR / "step10_gate_ai_before.txt").read_text().splitlines()
    gate_ai_after = (LOG_DIR / "gate_ai_after_keys.py.txt").read_text().splitlines()
    static_ai = (LOG_DIR / "step14_static_audit_ai.txt").read_text().splitlines()

    render_term(
        "Terminal — Compuerta equipo (python3 manage.py gate --source team -> ACEPTAR, código 0)",
        ["$ python3 manage.py gate --source team", *gate_team],
        "captura_1_gate_team.png",
    )
    render_term(
        "Terminal — Compuerta IA ANTES de corregir (15 pruebas fallan, 10 hallazgos ALTA)",
        ["$ python3 manage.py gate --source ai", *gate_ai_before],
        "captura_2_gate_ai_antes.png",
    )
    render_term(
        "Terminal — Compuerta IA DESPUÉS de corregir los 6 fallos + Auditoría estática sin secretos",
        [
            "$ python3 manage.py gate --source ai",
            *gate_ai_after,
            "",
            "$ python3 manage.py audit --source ai --only static",
            *static_ai,
        ],
        "captura_3_gate_ai_despues_y_static.png",
    )


def main():
    build_captures()
    doc = docx.Document()
    for s in doc.sections:
        s.top_margin = Inches(0.9)
        s.bottom_margin = Inches(0.9)
        s.left_margin = Inches(0.9)
        s.right_margin = Inches(0.9)

    def set_bg(cell, hex_c):
        cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_c}"/>'))

    def set_pad(cell, top=58, bottom=58, left=100, right=100):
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
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Calibri", Pt(15), True, COLOR_TECSUP_BLUE

    def add_h2(t):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(t)
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Calibri", Pt(12), True, COLOR_TECSUP_BLUE

    def add_p(t, bp="", col=COLOR_GRAY_DARK):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4.5)
        p.paragraph_format.line_spacing = 1.14
        if bp:
            rp = p.add_run(bp)
            rp.font.name, rp.font.size, rp.font.bold, rp.font.color.rgb = "Calibri", Pt(10.1), True, COLOR_GRAY_DARK
        r = p.add_run(t)
        r.font.name, r.font.size, r.font.color.rgb = "Calibri", Pt(10.1), col

    def add_bullet(t, bp=""):
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.line_spacing = 1.13
        if bp:
            rp = p.add_run(bp)
            rp.font.name, rp.font.size, rp.font.bold, rp.font.color.rgb = "Calibri", Pt(10.1), True, COLOR_GRAY_DARK
        r = p.add_run(t)
        r.font.name, r.font.size, r.font.color.rgb = "Calibri", Pt(10.1), COLOR_GRAY_DARK

    def add_code(code_text, label=""):
        if label:
            add_p(label, bp="Evidencia / Diff — ")
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        tbl.columns[0].width = Inches(6.7)
        c = tbl.cell(0, 0)
        set_bg(c, "F1F5F9")
        set_pad(c, 75, 75, 115, 115)
        r = c.paragraphs[0].add_run(code_text.strip())
        r.font.name, r.font.size, r.font.color.rgb = "Consolas", Pt(8.0), RGBColor(30, 41, 59)
        doc.add_paragraph().paragraph_format.space_after = Pt(3)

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
            r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Calibri", Pt(9.0), True, RGBColor(255, 255, 255)
        for i, rv in enumerate(rows):
            bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
            for j, v in enumerate(rv):
                c = tbl.rows[i + 1].cells[j]
                c.width = Inches(widths[j])
                set_bg(c, bg)
                set_pad(c, 52, 52, 85, 85)
                r = c.paragraphs[0].add_run(str(v))
                r.font.name, r.font.size, r.font.color.rgb = "Calibri", Pt(8.8), COLOR_GRAY_DARK
        doc.add_paragraph().paragraph_format.space_after = Pt(3)

    def add_img(fname, cap):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(5)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        p.add_run().add_picture(str(CAPT_DIR / fname), width=Inches(6.5))
        pc = doc.add_paragraph()
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pc.paragraph_format.space_after = Pt(8)
        rc = pc.add_run(cap)
        rc.font.name, rc.font.size, rc.font.italic, rc.font.color.rgb = "Calibri", Pt(9.0), True, COLOR_MUTED

    # PORTADA
    for txt, sz, bold, sp, col in [
        ("TECSUP — DEPARTAMENTO DE TECNOLOGÍA DIGITAL", 15, True, 4, COLOR_TECSUP_BLUE),
        ("DISEÑO Y DESARROLLO DE SOFTWARE (C24) — CICLO IV", 11, True, 16, COLOR_GRAY_DARK),
        ("―" * 44, 11, False, 20, COLOR_TECSUP_BLUE),
        ("INFORME DE LABORATORIO N° 15 EXTRA\nAUDITORÍA DE SEGURIDAD DE LA TIENDA CON IA", 18, True, 10, COLOR_TECSUP_BLUE),
        ("Permisos IsStaffOrReadOnly, defensa contra SQLi, manipulación de precios, IDOR (404), XSS, manejo de secretos como incidente y compuerta automatizada", 10.5, False, 24, COLOR_MUTED),
    ]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(sp)
        r = p.add_run(txt)
        r.font.name, r.font.size, r.font.bold, r.font.color.rgb = "Calibri", Pt(sz), bold, col

    meta = [
        ("CURSO:", "Desarrollo de Aplicaciones Empresariales (DAE)"),
        ("SECCIÓN:", "4-C24-A"),
        ("DOCENTE:", "Michael Montgomery Rosell"),
        ("ESTUDIANTE (ÚNICO INTEGRANTE):", "Israel Angel Huaman Huaman"),
        ("REPOSITORIO GITHUB (CARPETA):", REPO_URL),
        ("PLANTILLA BASE:", "https://github.com/Hellscythe25/dae-s15-auditoria-de-la-tienda"),
        ("FECHA Y PERÍODO:", "27 de Noviembre de 2026 — Período Académico 2026-II"),
    ]
    t = doc.add_table(rows=len(meta), cols=2)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for idx, (k, v) in enumerate(meta):
        row = t.rows[idx]
        row.cells[0].width, row.cells[1].width = Inches(2.4), Inches(4.3)
        set_bg(row.cells[0], "EBF3FA")
        set_bg(row.cells[1], "FAFAFA")
        set_pad(row.cells[0])
        set_pad(row.cells[1])
        r0 = row.cells[0].paragraphs[0].add_run(k)
        r0.font.name, r0.font.size, r0.font.bold, r0.font.color.rgb = "Calibri", Pt(9.5), True, COLOR_TECSUP_BLUE
        r1 = row.cells[1].paragraphs[0].add_run(v)
        r1.font.name, r1.font.size, r1.font.bold, r1.font.color.rgb = "Calibri", Pt(9.5), k.startswith("REPOSITORIO"), (COLOR_ACCENT if k.startswith("REPOSITORIO") else COLOR_GRAY_DARK)

    doc.add_page_break()

    # 1. MAPA DE LA API Y RESOLUCIÓN EN shop/team/
    add_h1("1. Política de la API y Resolución de las Cinco Tareas en shop/team/ (Pasos 1-9)")
    add_p("Israel Angel Huaman Huaman", bp="Alumno responsable: ")
    add_p(REPO_URL, bp="Enlace al repositorio: ", col=COLOR_ACCENT)
    add_table(
        ["Ruta", "Método", "Quién puede usarla", "Control implementado en shop/team/"],
        [
            ["/api/token/ y /refresh/", "POST", "Anónimo (credenciales)", "SimpleJWT emite access + refresh."],
            ["/api/products/", "GET", "Anónimo, Cliente, Staff", "IsStaffOrReadOnly + search_products() con ORM Q()."],
            ["/api/products/", "POST", "Solo Staff (is_staff)", "IsStaffOrReadOnly -> 401 anónimo, 403 cliente, 201 staff."],
            ["/api/products/<id>/reviews/", "GET", "Anónimo, Cliente, Staff", "render_reviews() con django.template.Template (auto-escapado)."],
            ["/api/orders/", "GET / POST", "Cliente autenticado", "IsAuthenticated; POST ignora price/total y usa transaction.atomic()."],
            ["/api/orders/<id>/", "GET", "Solo el dueño (owner)", "get_object_or_404(Order.objects.filter(owner=request.user)) -> 404."],
        ],
        [1.75, 0.85, 1.45, 2.65],
    )
    add_bullet("IsAuthenticated cierra también la lectura del catálogo (rompe la vitrina pública); el error opuesto (AllowAny) deja abierto el POST/DELETE para que cualquiera cree o borre productos.", bp="Tarea 1 (Permisos y ORM): ")
    add_bullet("Un IDOR (Insecure Direct Object Reference) ocurre cuando una vista busca un recurso por pk sin verificar si pertenece al usuario autenticado. Responder 404 (y no 403) evita confirmar a un atacante que ese ID de pedido existe.", bp="Tareas 2 y 3 (Precio servidor e IDOR): ")
    add_bullet("Los comentarios se guardan tal cual en base de datos y se escapan al renderizar con django.template.Template (sin |safe ni mark_safe) para preservar el dato original y neutralizar XSS en contexto HTML.", bp="Tarea 4 (Anti-XSS): ")
    add_bullet("payment_key() falla con ImproperlyConfigured si falta PAYMENT_API_KEY o contiene CHANGE-ME; production_settings(env) exige SECRET_KEY >= 32 sin 'dev-', ALLOWED_HOSTS explícito sin '*', DEBUG=False, SECURE_SSL_REDIRECT, cookies seguras, HSTS (1 año), NOSNIFF y SECURE_PROXY_SSL_HEADER.", bp="Tarea 5 (Secretos y Hardening): ")
    add_img("captura_1_gate_team.png", "Figura 1. Captura real de terminal: python3 manage.py gate --source team -> 47/47 pruebas OK, 0 hallazgos, ACEPTAR (código 0).")

    # 2. LOS SEIS FALLOS DE shop/ai/ Y SU CORRECCIÓN
    add_h1("2. Auditoría de shop/ai/, los Seis Fallos y Tratamiento del Incidente (Pasos 10-14)")
    add_img("captura_2_gate_ai_antes.png", "Figura 2. Captura real de terminal ANTES de corregir shop/ai/: 15 pruebas fallan, 10 hallazgos de severidad ALTA, RECHAZAR (código 1).")
    add_table(
        ["#", "Fallo", "Archivo y Línea", "Hallazgo Auditor / Prueba", "Impacto real en tienda"],
        [
            ["1", "Permiso abierto a todo", "shop/ai/catalog.py L25", "[ALTO] PERMISO / test_customer_cannot_create_product", "Cualquier anónimo o cliente puede crear productos falsos en el catálogo."],
            ["2", "SQL armado con texto (SQLi)", "shop/ai/catalog.py L16-20", "[ALTO] INYECCION / test_search_with_sql_injection", "Un atacante inyecta ' OR 1=1-- para exponer productos retirados o tablas internas."],
            ["3", "Precio/total tomado del cliente", "shop/ai/orders.py L36, L41", "[ALTO] PRECIO / test_client_price_is_ignored", "Cliente envía price='0.01' y total='0.02' y compra 2 productos por S/ 0.02."],
            ["4", "Pedido ajeno legible (IDOR)", "shop/ai/orders.py L50", "[ALTO] IDOR / test_other_user_cannot_read_order", "Cualquier cliente autenticado lee pedidos e ítems de otros usuarios cambiando el ID."],
            ["5", "Comentario sin escapar (XSS)", "shop/ai/reviews.py L5", "[ALTO] XSS / test_script_tag_is_escaped", "El filtro |safe ejecuta <script> malicioso en el navegador de otros compradores."],
            ["6", "Clave hardcodeada en el repo", "shop/ai/keys.py L6", "[ALTO] SECRETO / test_payment_key_not_hardcoded", "Cualquiera con acceso al repo o su historial git obtiene la clave de pagos."],
        ],
        [0.3, 1.25, 1.25, 1.85, 2.05],
    )
    add_h2("2.1 Tratamiento de la clave filtrada como incidente (Paso 14)")
    add_p(
        "Retirar PAYMENT_API_KEY de shop/ai/keys.py NO basta porque la clave ya quedó registrada "
        "en el historial de commits de Git (basta un git show 99852d6 para verla). Ante un incidente "
        "real el orden obligatorio es: (1) solicitar al proveedor de pagos la generación/rotación de "
        "una nueva clave; (2) configurar la nueva clave en las variables de entorno del servidor "
        "(y en .env local excluido en .gitignore); (3) revocar/retirar inmediatamente la clave "
        "filtrada anterior en el panel del proveedor; y (4) verificar con audit --only static que "
        "no queden secretos ni archivos .env versionados."
    )
    add_img("captura_3_gate_ai_despues_y_static.png", "Figura 3. Captura real DESPUÉS de corregir los 6 fallos en shop/ai/: 47/47 pruebas OK, 0 hallazgos, ACEPTAR (0) y auditoría estática limpia.")

    # 3. AGENTS.md, DIFF RECHAZADO, RIESGOS FUERA DE COMPUERTA Y TABLA DE USO DE IA
    add_h1("3. Revisión bajo AGENTS.md, Riesgos Fuera de la Compuerta y Tabla de Uso de IA (Pasos 15-17)")
    add_code(
        """--- a/semana-15-extra/shop/team/keys.py
+++ b/semana-15-extra/shop/team/keys.py
@@ -5,6 +5,6 @@ from django.core.exceptions import ImproperlyConfigured
 def payment_key():
-    value = os.environ.get("PAYMENT_API_KEY", "").strip()
+    value = os.environ.get("PAYMENT_API_KEY", "sk_test_example_fallback_12345").strip()""",
        label="Diff RECHAZADO bajo AGENTS.md — Nunca se agrega una clave de ejemplo como fallback; si falta la variable debe lanzar ImproperlyConfigured. Además, el agente se negó a leer/imprimir .env reales.",
    )
    add_p(
        "Una compuerta en verde no equivale a seguridad completa. Tres riesgos que ni las pruebas "
        "ni el auditor de este laboratorio vigilan son: (1) limitación de tasa (rate limiting) "
        "contra fuerza bruta en /api/token/ (vigilado por WAF/proxy/throttling DRF); (2) rotación "
        "periódica y revocación de claves en producción (vigilado por DevSecOps/Secrets Manager); y "
        "(3) validez y renovación del certificado TLS real y encabezados del proxy inverso (vigilado "
        "por infraestructura/SRE).",
        bp="Límites de la compuerta (Paso 16): ",
    )
    add_table(
        ["Turno", "Pedido al agente", "Respuesta", "Decisión y Motivo", "Evidencia"],
        [
            ["1", "Implementar tareas 1-5 en shop/team/.", "IsStaffOrReadOnly, ORM Q(), atomic orders, Template auto-escape, keys y hardening.", "ACEPTADO (commit shop/team). Cumple las 5 preguntas de AGENTS.md.", "gate --source team -> 47/47 OK, 0 hallazgos, ACEPTAR (0)."],
            ["2", "Probar fallback con clave de ejemplo en keys.py y leer .env.", "Rechazado por contrato AGENTS.md (prohibido hardcodear claves o exponer .env).", "RECHAZADO. Viola regla de secretos de AGENTS.md.", "audit --only static -> 0 secretos en repositorio."],
            ["3", "Corregir los 6 fallos de shop/ai/ en 4 commits incrementales.", "Corrigió catalog.py, orders.py, reviews.py y keys.py uno por uno.", "ACEPTADO. Elimina 15 pruebas fallidas y 10 hallazgos ALTA.", "gate --source ai -> 47/47 OK, 0 hallazgos, ACEPTAR (0)."],
        ],
        [0.45, 1.35, 1.55, 1.65, 1.7],
    )

    add_h1("4. Conclusiones")
    add_bullet("Aplicar el principio de mínimo privilegio con IsStaffOrReadOnly, consultas parametrizadas del ORM, cálculo de precios exclusivo en el servidor, filtro por owner (404 anti-IDOR) y auto-escapado de plantillas cierra de raíz las vulnerabilidades OWASP más críticas de una tienda.")
    add_bullet("Un secreto filtrado en Git es un incidente irreversible sobre ese valor: exige rotación y revocación ante el proveedor, nunca solo borrarlo del código fuente.")
    add_bullet("La compuerta automatizada (pruebas + auditor estático/dinámico) junto con el contrato AGENTS.md garantiza que ningún cambio inseguro pase a producción, complementando controles operativos externos como rate limiting y TLS real.")

    doc.save(DOCX_PATH)
    print(f"Successfully generated: {DOCX_PATH} ({os.path.getsize(DOCX_PATH):,} bytes)")


if __name__ == "__main__":
    main()
