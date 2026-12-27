#!/usr/bin/env python3
"""Build the static site into ./dist (then synced to the repo root layout).

Pages come from three sources:
  1. mockups/  - approved design-system mockups (home, docs hub, install, mcp)
  2. content.py - written pages (docs, legal, about, tier-1)
  3. generated - changelog, tool catalogue, sitemap, feeds
Run: python3 build/build.py
"""
import json, os, re, sys, html as htmlmod
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "build"))
import shell as SH
import content as C
import cases as K
from shell import BASE, DATA

MOCK = os.path.join(ROOT, "build", "mockups")
TOOLS = json.load(open(os.path.join(ROOT, "build", "tools.json")))
RELEASES = json.load(open(os.path.join(ROOT, "build", "releases.json")))
TODAY = "2026-12-04"

PAGES_CSS = """
.form-status { padding: var(--s-3) var(--s-4); border-radius: var(--r-md); font-size: .875rem; margin-top: var(--s-3); }
.form-status--ok { background: var(--green-50); color: var(--green-700, #166534); border: 1px solid var(--green-200, #bbf7d0); }
.form-status--err { background: var(--red-50, #fef2f2); color: var(--red-700, #b91c1c); border: 1px solid var(--red-200, #fecaca); }
.select { appearance: none; background: var(--paper) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='10' height='6'%3E%3Cpath d='M1 1l4 4 4-4' stroke='%236b7280' fill='none' stroke-width='1.5'/%3E%3C/svg%3E") no-repeat right 12px center; }
.doc-side__current { color: var(--violet-700); font-weight: 600; }
.pop { list-style: none; padding: 0; margin: var(--s-5) 0 0; }
.pop li { border-bottom: 1px solid var(--ink-100, #eee); }
.pop li a { display: flex; justify-content: space-between; align-items: center; gap: var(--s-4); padding: var(--s-4) 0; color: var(--ink-900); text-decoration: none; }
.pop li a:hover { color: var(--violet-700); }
.pop li a svg { flex: none; color: var(--ink-400); }
.faq__item summary { cursor: pointer; font-weight: 600; }
#docs-search [data-search-results] a { display: block; padding: var(--s-3) var(--s-4); border-bottom: 1px solid var(--ink-100, #eee); color: var(--ink-900); text-decoration: none; }
#docs-search [data-search-results] a:hover { background: var(--violet-50); }
@media (max-width: 1023px) { .chat-frame::after { display: none; } }
.pop li { flex-wrap: wrap; }
.pop li code { overflow-wrap: anywhere; }
.code pre, .doc-content pre, main pre { overflow-x: auto; max-width: 100%; }
.code { min-width: 0; }
.final__grid > * { min-width: 0; }
.grid > *, .split > * { min-width: 0; }
.final__grid { grid-template-columns: minmax(0, 1fr); }
table.table { overflow-wrap: anywhere; }
"""

OUT = {}          # path -> html
GENERATED = {}    # non-html artifacts

# ------------------------------------------------------------------ helpers
def extract(html):
    style = "\n".join(re.findall(r"<style>\n?(.*?)</style>", html, re.S))
    m = re.search(r"<main id=\"main\">.*?</main>", html, re.S)
    return m.group(0), style

def rd(p): return open(os.path.join(MOCK, p), encoding="utf-8").read()

def add(path, page, body, css=""):
    if not path.startswith("/"):
        import traceback; traceback.print_stack()
        print("BAD ADD:", repr(path))
    full = SH.render(page, DATA, body, PAGES_CSS + "\n" + css)
    OUT[path] = full

def ld(*objs):
    return json.dumps({"@context": "https://schema.org",
                       "@graph": list(objs)}, ensure_ascii=False)

def esc(s): return htmlmod.escape(s, quote=True)

# ------------------------------------------------------------------ doc nav
def doc_nav(locale, active):
    if locale == "en":
        groups = [
            ("Get started", [("Install", "/docs/install/"), ("Quickstart", "/docs/quickstart/"), ("Upgrade", "/docs/upgrade/")]),
            ("Concepts", [("Architecture", "/docs/architecture/"), ("Inside Odoo", "/docs/inside-odoo/"), ("The Tower", "/docs/tower/"), ("Models", "/docs/models/"), ("Agents and routing", "/docs/agents/"), ("Security", "/docs/security/"), ("Memory", "/docs/memory/"), ("Proactive assistance", "/docs/proactive/")]),
            ("Tools", [("Tool catalogue", "/docs/tools/"), ("Accounting", "/docs/tools/accounting/"), ("Inventory", "/docs/tools/inventory/"), ("Workforce", "/docs/tools/workforce/"), ("Views and reports", "/docs/tools/views-reports/")]),
            ("Documents", [("Invoice OCR", "/docs/ocr/")]),
            ("Integrations", [("Channels", "/docs/channels/"), ("Skills", "/docs/skills/"), ("MCP server", "/docs/mcp/"), ("Voice", "/docs/voice/"), ("Browser copilot", "/docs/browser-copilot/")]),
            ("Operating", [("Configuration", "/docs/configuration/"), ("Configuration reference", "/docs/config-reference/"), ("Commands", "/docs/commands/"), ("Operations", "/docs/operations/"), ("Scheduling", "/docs/scheduling/"), ("Tools configuration", "/docs/tools-config/"), ("Launcher", "/docs/launcher/")]),
            ("Help", [("Troubleshooting", "/docs/troubleshooting/"), ("FAQ", "/faq/"), ("Contributing", "/contributing/")]),
        ]
    else:
        groups = [
            ("Empezar", [("Instalación", "/es/docs/install/"), ("Primeros pasos", "/es/docs/quickstart/"), ("Upgrade", "/docs/upgrade/")]),
            ("Conceptos", [("Arquitectura", "/es/docs/architecture/"), ("Dentro de Odoo", "/es/docs/inside-odoo/"), ("La Torre", "/es/docs/tower/"), ("Modelos", "/es/docs/models/"), ("Seguridad", "/es/docs/security/"), ("Memoria", "/docs/memory/"), ("Asistencia proactiva", "/docs/proactive/")]),
            ("Integraciones", [("Canales", "/es/docs/channels/"), ("Servidor MCP", "/docs/mcp/"), ("Voz", "/docs/voice/")]),
            ("Ejecución", [("Comandos", "/es/docs/commands/"), ("Operación", "/es/docs/operations/")]),
            ("Referencia (inglés)", [("Configuración completa", "/docs/config-reference/"), ("Agentes y enrutado", "/docs/agents/"), ("Skills", "/docs/skills/"), ("Programación", "/docs/scheduling/"), ("Herramientas", "/docs/tools-config/"), ("Launcher", "/docs/launcher/")]),
            ("Documentos", [("OCR de facturas", "/es/docs/ocr/")]),
            ("Ayuda", [("Solución de problemas", "/docs/troubleshooting/"), ("FAQ", "/es/faq/")]),
        ]
    side = "\n".join(
        '  <div class="doc-side__group">\n    <div class="doc-side__label">%s</div>\n    <ul>\n%s\n    </ul>\n  </div>' % (
            g, "\n".join('      <li><a href="%s"%s>%s</a></li>' % (href, ' class="doc-side__current" aria-current="page"' if href == active else "", lbl) for lbl, href in items))
        for g, items in groups)
    top = "\n".join('    <a href="%s">%s</a>' % (href, lbl) for g, items in groups for lbl, href in items[:6])
    nav_details = ('<details class="doc-nav">\n  <summary>\n    <svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2.5 4.5h11M2.5 8h11M2.5 11.5h11" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>\n    %s\n  </summary>\n  <div class="doc-nav__body">\n%s\n  </div>\n</details>'
                   % ("Menú de documentación" if locale == "es" else "Documentation menu", top))
    return side, nav_details

def doc_page(locale, active, crumb, h1, lead, main, toc=None, narrow=False):
    side, nav_details = doc_nav(locale, active)
    home = "/es/" if locale == "es" else "/"
    docs = "/es/docs/" if locale == "es" else "/docs/"
    crumb_html = '<p class="breadcrumb"><a href="%s">%s</a> <span>/</span> <a href="%s">%s</a> <span>/</span> %s</p>' % (
        home, "Inicio" if locale == "es" else "Home", docs, "Docs", crumb)
    toc_html = ""
    if toc:
        toc_html = ('<aside class="doc-toc" aria-label="%s"><div class="doc-toc__label">%s</div>%s</aside>' % (
            "En esta página" if locale == "es" else "On this page",
            "En esta página" if locale == "es" else "On this page",
            "".join('<a href="#%s">%s</a>' % (i, l) for i, l in toc)))
    return f'''
<section class="section" style="padding-top:40px">
  <div class="doc-shell">
    <aside class="doc-side" aria-label="Documentation">
{side}
    </aside>
    <main id="main" class="doc-main">
      <div class="doc-content">
        {nav_details}
        {crumb_html}
        <h1 style="margin-top:var(--s-4)">{h1}</h1>
        <p class="lead" style="margin-top:var(--s-5)">{lead}</p>
{main}
      </div>
    </main>
    {toc_html}
  </div>
</section>'''

def bc(names):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p}
        for i, (n, p) in enumerate(names)]}

def techarticle(kind="TechArticle"):
    return {"@type": kind, "dateModified": TODAY}

# ------------------------------------------------------------------ FAQ data
FAQ = [
 ("Does it work with Odoo 16, 17, 18 and 19?", "Yes. Each version has its own branch of the bot module, `mail_bot_odooclaw`, with the channel model that version uses; installing it pulls `odooclaw_mcp`, its dependency. Install them from odoo-addons. `odooclaw_evolution` is an optional add-on.",
  "¿Funciona con Odoo 16, 17, 18 y 19?", "Sí. Cada versión tiene su propia rama del módulo del bot, `mail_bot_odooclaw`, con el modelo de canal que usa esa versión; al instalarlo arrastra `odooclaw_mcp`, su dependencia. Se instalan desde odoo-addons. `odooclaw_evolution` es un módulo opcional."),
 ("Do I need a GPU?", "No. It runs on CPU: 20 tokens per second on a 1 vCPU VPS, 72 on an N100. A GPU makes it faster, not possible.",
  "¿Necesito una GPU?", "No. Funciona en CPU: 20 tokens por segundo en un VPS de 1 vCPU y 72 en un N100. Una GPU lo hace más rápido, no posible."),
 ("Does any data leave my server?", "Not when you run a local model. The installer needs no API keys, and the runtime makes no outbound calls for inference. You only download the models once.",
  "¿Sale algún dato de mi servidor?", "No si usas un modelo local. El instalador no pide claves de API y el entorno no hace llamadas de inferencia hacia fuera. Solo descargas los modelos una vez."),
 ("Can it create and modify records, or only read?", "Both, with the permissions of the user who asked. Destructive operations stop until someone confirms, and ToolGuard validates every call.",
  "¿Puede crear y modificar registros o solo leer?", "Las dos cosas, con los permisos del usuario que pregunta. Las operaciones destructivas se detienen hasta que alguien confirma, y ToolGuard valida cada llamada."),
 ("What happens when the OCR is not sure?", "It sends the invoice to review with what it did read. It does not invent a total or a supplier. In our benchmark, 15 of 31 real invoices went through end to end.",
  "¿Qué pasa cuando el OCR no está seguro?", "Manda la factura a revisión con lo que sí ha leído. No inventa un total ni un proveedor. En nuestra prueba, 15 de 31 facturas reales pasaron de principio a fin."),
 ("Which model should I use?", "OdooClaw Light 1.2B for chat and tool calls, OdooClaw Vision for PDFs. If you already run a model, point the gateway at it.",
  "¿Qué modelo debería usar?", "OdooClaw Light 1.2B para chat y llamadas a herramientas, OdooClaw Vision para PDFs. Si ya tienes un modelo, apunta la pasarela a él."),
 ("What does it cost?", "The runtime is MIT and free. You pay for the server you run it on and the time to install it. If you want it deployed for you, that is a service.",
  "¿Cuánto cuesta?", "El entorno es MIT y gratis. Pagas el servidor donde lo ejecutas y el tiempo de instalarlo. Si quieres que te lo instalemos, es un servicio."),
 ("How do I upgrade?", "Pull the new tag, rebuild the runtime and restart the gateway. Every release page lists breaking changes and the rollback.",
  "¿Cómo se actualiza?", "Traes la etiqueta nueva, reconstruyes el entorno y reinicias la pasarela. Cada página de versión lista los cambios que rompen y cómo volver atrás."),
 ("Who is behind OdooClaw and what if they stop?", "Nicolás Ramos maintains it. The runtime and the MCP server are MIT; the Odoo modules are AGPL-3 and LGPL-3. All of it is on GitHub, and the models are on Hugging Face. If development stopped tomorrow, your installation keeps working and you keep the source.",
  "¿Quién está detrás de OdooClaw y qué pasa si lo deja?", "Lo mantiene Nicolás Ramos. El entorno y el servidor MCP son MIT; los módulos de Odoo son AGPL-3 y LGPL-3. Todo está en GitHub y los modelos en Hugging Face. Si mañana se parase el desarrollo, tu instalación sigue funcionando y el código sigue siendo tuyo."),
 ("Can it run air gapped?", "Once the models are on the machine, yes. Inference stays local. Getting the models there is a one time download, which you can do on another machine and copy over.",
  "¿Funciona en una red aislada?", "Con los modelos ya en la máquina, sí. La inferencia es local. Llevarlos allí es una descarga puntual, que puedes hacer en otro equipo y copiar."),
]

def faq_body(locale, n=10, h2=None):
    items = []
    for q_en, a_en, q_es, a_es in FAQ[:n]:
        q, a = (q_en, a_en) if locale == "en" else (q_es, a_es)
        items.append('<details class="faq__item"><summary>%s</summary><div class="faq__answer"><p>%s</p></div></details>' % (esc(q), esc(a)))
    head = h2 or ("Before you install" if locale == "en" else "Antes de instalar")
    return f'''
<section class="section">
  <div class="container container--narrow">
    <h2>{head}</h2>
    <div class="faq" style="margin-top:var(--s-6)">
{chr(10).join(items)}
    </div>
  </div>
</section>'''

def faq_schema_for(locale, n=10):
    qs = [{"@type": "Question", "name": (q[0] if locale == "en" else q[2]),
           "acceptedAnswer": {"@type": "Answer", "text": (q[1] if locale == "en" else q[3])}}
          for q in FAQ[:n]]
    return {"@type": "FAQPage", "mainEntity": qs}

# ============================================================ mockup pages
home_html = rd("home.html")
home_es_html = rd("home-es.html")
hub_html = rd("docs-hub.html")
install_html = rd("docs-install.html")
mcp_html = rd("mcp.html")
services_html = rd("services.html")
changelog_html = rd("changelog.html")

def fix_video(body):
    body = re.sub(r'<div class="video-frame">[\s\S]*?</div>\s*(<div class="evidence__caption">)',
        '''<div class="video-frame">
        <video data-demo controls preload="metadata" poster="/assets/video/poster.jpg" playsinline
               style="position:absolute;inset:0;width:100%;height:100%;object-fit:contain;z-index:2;background:#0A0A0C">
          <source src="/assets/video/odoclaw-demo.webm" type="video/webm">
          <source src="/assets/video/odoclaw-demo.mp4" type="video/mp4">
          <track kind="captions" src="/assets/video/captions.vtt" srclang="en" label="English" default>
          Your browser cannot play the video.
        </video>
        <div class="video-frame__label"><span class="rec"></span>Screen recording · 1440 × 900 · captions</div>
      </div>
      \1''', body, count=1)
    for t in ("12", "28", "41"):
        body = body.replace('href="#"><b>00:%s</b>' % t, 'href="#" data-seek="%s"><b>00:%s</b>' % (t, t))
    return body

LINK_MAP_EN = [
    ('href="#">Read the architecture', 'href="/docs/architecture/">Read the architecture'),
    ('href="#">Read the security model', 'href="/docs/security/">Read the security model'),
    ('href="#">See the benchmarks', 'href="/benchmarks/">See the benchmarks'),
    ('href="#">Browse the models on Hugging Face', 'href="https://huggingface.co/nicolasramos" data-outbound>Browse the models on Hugging Face'),
    ('href="#">Have it deployed for me', 'href="/services/">Have it deployed for me'),
    ('href="#">Read the licence', 'href="/licence/">Read the licence'),
    ('href="#">Browse the 134 tools', 'href="/docs/tools/">Browse the 134 tools'),
    ('href="#">Invoice OCR', 'href="/docs/ocr/">Invoice OCR'),
    ('href="#">Accounting tools', 'href="/docs/tools/accounting/">Accounting tools'),
    ('href="#">Inventory tools', 'href="/docs/tools/inventory/">Inventory tools'),
    ('href="#">Workforce tools', 'href="/docs/tools/workforce/">Workforce tools'),
    ('href="#">Proactive assistance', 'href="/docs/proactive/">Proactive assistance'),
    ('href="#">Voice features', 'href="/docs/voice/">Voice features'),
    ('href="#">benchmarks page', 'href="/benchmarks/">benchmarks page'),
    ('href="#">Model card on Hugging Face', 'href="https://huggingface.co/nicolasramos" data-outbound>Model card on Hugging Face'),
    ('href="#">Component licences', 'href="/licence/">Component licences'),
    ('href="#" style="margin-top:var(--s-5)">Have it deployed for me', 'href="/services/" style="margin-top:var(--s-5)">Have it deployed for me'),
]
LINK_MAP_ES = [
    ('href="#">Leer la arquitectura', 'href="/es/docs/architecture/">Leer la arquitectura'),
    ('href="#">Leer el modelo de seguridad', 'href="/es/docs/security/">Leer el modelo de seguridad'),
    ('href="#">Ver el rendimiento', 'href="/benchmarks/">Ver el rendimiento'),
    ('href="#">Ver los modelos en Hugging Face', 'href="https://huggingface.co/nicolasramos" data-outbound>Ver los modelos en Hugging Face'),
    ('href="#">¿Prefieres que te lo instalemos?', 'href="/es/services/">¿Prefieres que te lo instalemos?'),
    ('href="#">Ver las 134 herramientas', 'href="/docs/tools/">Ver las 134 herramientas'),
    ('href="#">OCR de facturas', 'href="/es/docs/ocr/">OCR de facturas'),
    ('href="#">Herramientas de contabilidad', 'href="/docs/tools/accounting/">Herramientas de contabilidad'),
    ('href="#">Herramientas de inventario', 'href="/docs/tools/inventory/">Herramientas de inventario'),
    ('href="#">Herramientas de personal', 'href="/docs/tools/workforce/">Herramientas de personal'),
    ('href="#">Asistencia proactiva', 'href="/docs/proactive/">Asistencia proactiva'),
    ('href="#">Funciones de voz', 'href="/docs/voice/">Funciones de voz'),
    ('href="#">página de rendimiento', 'href="/benchmarks/">página de rendimiento'),
    ('href="#">Ficha del modelo en Hugging Face', 'href="https://huggingface.co/nicolasramos" data-outbound>Ficha del modelo en Hugging Face'),
    ('href="#">Licencias por componente', 'href="/licence/">Licencias por componente'),
    ('href="#" style="margin-top:var(--s-5)">Que me lo instalen', 'href="/es/services/" style="margin-top:var(--s-5)">Que me lo instalen'),
]

def apply_map(body, pairs):
    for a, b in pairs:
        body = body.replace(a, b)
    return body

# ---- home EN / ES
hb, hcss = extract(home_html)
hb = fix_video(hb)
hb = apply_map(hb, LINK_MAP_EN)
hb = hb.replace('href="#">Install OdooClaw', 'href="/docs/install/">Install OdooClaw')
hb = hb.replace('href="#">Watch the 45 second demo', 'href="#demo">Watch the 45 second demo')
hb = hb.replace('<section class="section" id="evidence"', '<section class="section" id="demo"')
add("/", dict(path="/", locale="en", title="OdooClaw: local AI assistant for Odoo, no cloud",
    desc="Open source AI assistant for Odoo 16, 17, 18 and 19. Ask in Discuss, create vendor bills from PDFs and keep every record on your own hardware. No subscription.",
    hreflang_pair="/es/", active=None,
    schema=ld({"@type": "SoftwareApplication", "name": "OdooClaw", "applicationCategory": "BusinessApplication",
               "operatingSystem": "Linux, macOS", "softwareVersion": DATA["version"],
               "license": "https://opensource.org/licenses/MIT", "url": BASE + "/",
               "codeRepository": DATA["github_repo"],
               "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}},
              {"@type": "Organization", "name": "OdooClaw", "url": BASE + "/",
               "sameAs": [DATA["github_repo"], DATA["huggingface"]],
               "contactPoint": {"@type": "ContactPoint", "email": "hola@nicolasramos.es", "contactType": "customer support"}},
              faq_schema_for("en", 8)),
    ), hb, hcss)

eb, ecss = extract(home_es_html)
eb = fix_video(eb)
eb = apply_map(eb, LINK_MAP_ES)
eb = eb.replace('href="#">Instalar OdooClaw', 'href="/es/docs/install/">Instalar OdooClaw')
eb = eb.replace('href="#">Ver la demo de 45 segundos', 'href="#demo">Ver la demo de 45 segundos')
eb = eb.replace('<section class="section" id="evidence"', '<section class="section" id="demo"')
add("/es/", dict(path="/es/", locale="es", title="OdooClaw: asistente de IA local para Odoo, sin nube",
    desc="Asistente de IA de código abierto para Odoo 16, 17, 18 y 19. Pregunta en el chat, crea facturas de proveedor desde PDF y tus datos no salen de tu servidor.",
    hreflang_pair="/", active=None,
    schema=ld({"@type": "SoftwareApplication", "name": "OdooClaw", "applicationCategory": "BusinessApplication",
               "operatingSystem": "Linux, macOS", "softwareVersion": DATA["version"],
               "license": "https://opensource.org/licenses/MIT", "url": BASE + "/es/"},
              faq_schema_for("es", 8)),
    ), eb, ecss)

# ---- docs hub (EN + ES)
hub_b, hub_css = extract(hub_html)
side_en, nav_en = doc_nav("en", "/docs/")
hub_b = re.sub(r'<aside class="doc-side"[\s\S]*?</aside>', '<aside class="doc-side" aria-label="Documentation">\n%s\n    </aside>' % side_en, hub_b, count=1)
hub_b = re.sub(r'<details class="doc-nav">[\s\S]*?</details>', nav_en, hub_b, count=1)
hub_b = hub_b.replace('href="docs-install.html"', 'href="/docs/install/"').replace('href="docs-hub.html"', 'href="/docs/"')
HUB_LINKS = [
    ('<a href="#">Quickstart</a>', '<a href="/docs/quickstart/">Quickstart</a>'),
    ('<a href="#">Upgrade</a>', '<a href="/docs/upgrade/">Upgrade</a>'),
    ('<a href="#">Architecture</a>', '<a href="/docs/architecture/">Architecture</a>'),
    ('<a href="#">Security</a>', '<a href="/docs/security/">Security</a>'),
    ('<a href="#">Memory</a>', '<a href="/docs/memory/">Memory</a>'),
    ('<a href="#">Proactive assistance</a>', '<a href="/docs/proactive/">Proactive assistance</a>'),
    ('<a href="#">Tool catalogue</a>', '<a href="/docs/tools/">Tool catalogue</a>'),
    ('<a href="#">Accounting</a>', '<a href="/docs/tools/accounting/">Accounting</a>'),
    ('<a href="#">Inventory</a>', '<a href="/docs/tools/inventory/">Inventory</a>'),
    ('<a href="#">Workforce</a>', '<a href="/docs/tools/workforce/">Workforce</a>'),
    ('<a href="#">Views and reports</a>', '<a href="/docs/tools/views-reports/">Views and reports</a>'),
    ('<a href="#">Invoice OCR</a>', '<a href="/docs/ocr/">Invoice OCR</a>'),
    ('<a href="#">MCP server</a>', '<a href="/docs/mcp/">MCP server</a>'),
    ('<a href="#">Voice</a>', '<a href="/docs/voice/">Voice</a>'),
    ('<a href="#">Browser copilot</a>', '<a href="/docs/browser-copilot/">Browser copilot</a>'),
    ('<a href="#">Multi agent</a>', ''),
    ('<a href="#">Troubleshooting</a>', '<a href="/docs/troubleshooting/">Troubleshooting</a>'),
    ('<a href="#">FAQ</a>', '<a href="/faq/">FAQ</a>'),
    ('<a href="#">Contributing</a>', '<a href="/contributing/">Contributing</a>'),
    ('<a href="#">Install and first conversation</a>', '<a href="/docs/install/">Install and first conversation</a>'),
    ('<a href="#">Your first conversation', '<a href="/docs/quickstart/">Your first conversation'),
    ('<a href="#">Tool catalogue: 134 tools by domain', '<a href="/docs/tools/">Tool catalogue: 134 tools by domain'),
    ('<a href="#">Invoice OCR and the review path', '<a href="/docs/ocr/">Invoice OCR and the review path'),
    ('<a href="#">Troubleshooting the failures people actually hit', '<a href="/docs/troubleshooting/">Troubleshooting the failures people actually hit'),
    ('class="task-card" href="#"', 'class="task-card" href="/docs/architecture/"'),
    ('class="task-card" href="#"', 'class="task-card" href="/docs/tools/"'),
]
hub_b = apply_map(hub_b, HUB_LINKS)
hub_b = hub_b.replace('<p class="breadcrumb">Docs</p>', '<p class="breadcrumb"><a href="/">Home</a> <span>/</span> Docs</p>')
DOCS_INDEX = []  # filled later, injected into hub + 404
add("/docs/", dict(path="/docs/", locale="en", title="OdooClaw documentation",
    desc="Install, configure and operate OdooClaw: architecture, permissions, {{tool_count}} MCP tools, invoice OCR, models and troubleshooting.",
    hreflang_pair="/es/docs/", active="docs", og="/assets/img/og-docs.png",
    schema=ld(bc([("Home", "/"), ("Docs", "/docs/")]))), hub_b, hub_css)

# ES docs hub
hub_es = hub_b
for a, b in [("/docs/install/", "/es/docs/install/"), ("/docs/quickstart/", "/es/docs/quickstart/"),
             ("/docs/architecture/", "/es/docs/architecture/"), ("/docs/security/", "/es/docs/security/"),
             ("/docs/ocr/", "/es/docs/ocr/"), ("/faq/", "/es/faq/"),
             ('<p class="breadcrumb"><a href="/">Home</a> <span>/</span> Docs</p>',
              '<p class="breadcrumb"><a href="/es/">Inicio</a> <span>/</span> Docs</p>'),
             ("<h1>OdooClaw documentation</h1>", "<h1>Documentación de OdooClaw</h1>"),
             ("Install, configure and operate the assistant on Odoo 16, 17 or 18. Written for the person who has to run it on Monday.",
              "Instala, configura y opera el asistente en Odoo 16, 17 u 18. Escrita para quien tiene que mantenerlo el lunes."),
             ("Three ways in", "Tres entradas"),
             ("I want to install it", "Quiero instalarlo"),
             ("Install and first conversation", "Instalación y primera conversación"),
             ("One command for the runtime, one module for Odoo, then a real answer in Discuss.",
              "Un comando para el entorno, un módulo para Odoo y una respuesta real en el chat."),
             ("Install</span><span>Quickstart", "Instalación</span><span>Primeros pasos"),
             ("I want to understand it", "Quiero entenderlo"),
             ("Architecture and security", "Arquitectura y seguridad"),
             ("How the pieces connect, who the assistant acts as, and where your data stays.",
              "Cómo encajan las piezas, a quién representa el asistente y dónde quedan tus datos."),
             ("I want a feature", "Quiero una función"),
             ("Tools, invoices, memory, voice", "Herramientas, facturas, memoria, voz"),
             ("The 134 tools by domain, the invoice review path, and the extras behind flags.",
              "Las 134 herramientas por dominio, el camino de revisión de facturas y los extras tras una bandera."),
             ("Before you start", "Antes de empezar"),
             ("One module branch per version", "Una rama de módulo por versión"),
             ("Server or Mac", "Servidor o Mac"),
             ("CPU only is enough", "Solo CPU es suficiente"),
             ("To a first answer", "Hasta la primera respuesta"),
             ("Popular pages", "Páginas populares"),
             ("Your first conversation", "Tu primera conversación"),
             ("The Tower: your Odoo as a 3D office", "La Torre: tu Odoo como oficina en 3D"),
             ("Artifacts, sessions and scheduled tasks inside Odoo", "Artefactos, sesiones y tareas programadas dentro de Odoo"),
             ("Tool catalogue: 134 tools by domain", "Catálogo de herramientas: 134 por dominio"),
             ("Invoice OCR and the review path", "OCR de facturas y el camino de revisión"),
             ("Troubleshooting the failures people actually hit", "Solución de problemas reales"),
             ("Stuck?</strong> GitHub issues get an answer, and the troubleshooting page covers the four failures that account for most reports. Security issues go to the disclosure address, never a public issue.",
              "¿Atascado?</strong> Los issues de GitHub reciben respuesta, y la página de solución de problemas cubre los cuatro fallos que explican la mayoría de avisos. Los fallos de seguridad van a la dirección de divulgación, nunca a un issue público."),
             ("Documentation menu", "Menú de documentación"),
             ("All documentation", "Toda la documentación"),
             (">Install<", ">Instalación<"),
             (">Quickstart<", ">Primeros pasos<"),
             (">Architecture<", ">Arquitectura<"),
             (">The Tower<", ">La Torre<"),
             (">Inside Odoo<", ">Dentro de Odoo<"),
             (">Security<", ">Seguridad<"),
             (">Invoice OCR<", ">OCR de facturas<"),
             (">Troubleshooting<", ">Solución de problemas<"),
             ]:
    hub_es = hub_es.replace(a, b)
add("/es/docs/", dict(path="/es/docs/", locale="es", title="Documentación de OdooClaw",
    desc="Instala, configura y opera OdooClaw: arquitectura, permisos, {{tool_count}} herramientas MCP, OCR de facturas, modelos y solución de problemas.",
    hreflang_pair="/docs/", active="docs", og="/assets/img/og-docs.png",
    schema=ld(bc([("Inicio", "/es/"), ("Docs", "/es/docs/")]))), hub_es, hub_css)

# ---- docs install (EN + ES)
ins_full = install_html
ins_css = "\n".join(re.findall(r"<style>\n?(.*?)</style>", ins_full, re.S))
m = re.search(r"(<h1>[\s\S]*?)<aside class=\"doc-toc\"", ins_full)
ins_inner = m.group(1)
ins_inner = re.sub(r"(\s*</div>)+\s*$", "", ins_inner)
ins_inner = re.sub(r"<details class=\"doc-nav\">[\s\S]*?</details>\s*", "", ins_inner)
ins_inner = re.sub(r"<h1>Install OdooClaw</h1>\s*<p class=\"lead\">[^<]*</p>", "", ins_inner, count=1)
ins_inner = ins_inner.replace('href="docs-hub.html"', 'href="/docs/"').replace('href="docs-install.html"', 'href="/docs/install/"')
ins_inner = ins_inner.replace('<a href="#"><span>Next</span><b>Your first conversation</b></a>', '<a href="/docs/quickstart/"><span>Next</span><b>Your first conversation</b></a>')
ins_inner = apply_map(ins_inner, [
    ('href="#">Quickstart', 'href="/docs/quickstart/">Quickstart'),
    ('href="#">full configuration', 'href="/docs/configuration/">full configuration'),
    ('href="#">configuration', 'href="/docs/configuration/">configuration'),
])
ins_toc = [("run", "Run the installer"), ("module", "Add the Odoo module"), ("channel", "Point the module at the gateway"), ("verify", "Verify")]
ins_body = doc_page("en", "/docs/install/", "Install", "Install OdooClaw",
    "One command for the runtime, then the Odoo module. Fifteen minutes on a clean server.",
    ins_inner, toc=ins_toc)
HOWTO = {"@type": "HowTo", "name": "Install OdooClaw", "step": [
    {"@type": "HowToStep", "name": "Run the installer"},
    {"@type": "HowToStep", "name": "Add the Odoo module"},
    {"@type": "HowToStep", "name": "Point the module at the gateway"},
    {"@type": "HowToStep", "name": "Verify"}]}
add("/docs/install/", dict(path="/docs/install/", locale="en",
    title="Install OdooClaw on Linux, macOS or Doodba",
    desc="Install the OdooClaw runtime with one command, add the Odoo module and send your first message in Discuss. Odoo 16, 17, 18 and 19.",
    hreflang_pair="/es/docs/install/", active="docs", og="/assets/img/og-docs.png",
    schema=ld(HOWTO, bc([("Home", "/"), ("Docs", "/docs/"), ("Install", "/docs/install/")]))), ins_body, ins_css)

ins_es = ins_inner
for a, b in [("/docs/install/", "/es/docs/install/"), ("/docs/quickstart/", "/es/docs/quickstart/"),
             ("/docs/configuration/", "/es/docs/configuration/")]:
    ins_es = ins_es.replace(a, b)
ins_es = re.sub(r"<h1>Install OdooClaw</h1>", "<h1>Instalar OdooClaw</h1>", ins_es)
ins_es = ins_es.replace("One command for the runtime, then the Odoo module. Fifteen minutes on a clean server.",
                        "Un comando para el entorno y luego el módulo de Odoo. Quince minutos en un servidor limpio.")
ins_body_es = doc_page("es", "/es/docs/install/", "Instalación", "Instalar OdooClaw",
    "Un comando para el entorno y luego el módulo de Odoo. Quince minutos en un servidor limpio.",
    ins_es, toc=[("run", "Ejecuta el instalador"), ("module", "Añade el módulo de Odoo"), ("channel", "Apunta el módulo a la pasarela"), ("verify", "Comprueba")])
add("/es/docs/install/", dict(path="/es/docs/install/", locale="es",
    title="Instalar OdooClaw en Linux, macOS o Doodba",
    desc="Instala el entorno con un comando, añade el módulo de Odoo y envía tu primer mensaje en el chat. Odoo 16, 17, 18 y 19.",
    hreflang_pair="/docs/install/", active="docs", og="/assets/img/og-docs.png",
    schema=ld(bc([("Inicio", "/es/"), ("Docs", "/es/docs/"), ("Instalación", "/es/docs/install/")]))), ins_body_es, ins_css)

# ---- MCP page
mb, mcss = extract(mcp_html)
mb = apply_map(mb, [
    ('href="#">pip install', 'href="https://pypi.org/project/odooclaw-mcp/">pip install'),
    ('href="#">docs', 'href="/docs/mcp/">docs'),
    ('href="#">the gateway', 'href="/">the gateway'),
    ('href="#">changelog', 'href="/changelog/">changelog'),
    ('href="#">Open the full tool catalogue', 'href="/docs/tools/">Open the full tool catalogue'),
    ('href="#">Read the security model', 'href="/docs/security/">Read the security model'),
])
add("/mcp/", dict(path="/mcp/", locale="en",
    title="Odoo MCP server: {{tool_count}} tools for Claude and Cursor",
    desc="Connect Odoo to any MCP client with odooclaw-mcp: permission aware tools for accounting, stock, sales and projects. pip install.",
    active=None, og="/assets/img/og-mcp.png",
    schema=ld({"@type": "SoftwareApplication", "name": "odooclaw-mcp", "applicationCategory": "DeveloperApplication",
               "softwareVersion": DATA["version"], "license": "https://opensource.org/licenses/MIT",
               "codeRepository": DATA["github_mcp"]},
              bc([("Home", "/"), ("MCP server", "/mcp/")]))), mb, mcss)

# ---- Services (rebuilt body, mockup CSS)
_, svc_css = extract(services_html)
def services_body(locale):
    en = locale == "en"
    t = {
        "eyebrow": "Services" if en else "Servicios",
        "h1": "Deployment and support" if en else "Implantación y soporte",
        "lead": ("We install OdooClaw on your server, connect your database, configure the model and hand it over working. Fixed scope after a 30 minute call."
                 if en else "Instalamos OdooClaw en tu servidor, conectamos tu base de datos, configuramos el modelo y lo entregamos funcionando. Alcance cerrado tras una llamada de 30 minutos."),
        "items": ([("Install and configure", "Gateway, models, TLS and the Odoo module on your infrastructure."),
                   ("Connect your database", "Multi database routing, user mapping and the permission model checked against your record rules."),
                   ("Train your team", "One session with the people who will use it, in Spanish or English, with the flows they actually do."),
                   ("One month of support", "Fixes and questions while the install settles, with the same reply promise as the support page.")]
                  if en else
                  [("Instalar y configurar", "Pasarela, modelos, TLS y el módulo de Odoo en tu infraestructura."),
                   ("Conectar tu base de datos", "Enrutado multi base, mapeo de usuarios y el modelo de permisos comprobado contra tus reglas de registro."),
                   ("Formar a tu equipo", "Una sesión con las personas que lo van a usar, en español o inglés, con los flujos que hacen de verdad."),
                   ("Un mes de soporte", "Correcciones y dudas mientras la instalación se asienta, con la misma promesa de respuesta que la página de soporte.")]),
        "not_h": "What this is not" if en else "Qué no es",
        "not_p": ("We do not host your data and we do not take over your Odoo. You keep the server, the database and the ability to remove us by deleting a user."
                  if en else "No alojamos tus datos ni nos hacemos cargo de tu Odoo. El servidor, la base de datos y la capacidad de quitarnos borrando un usuario siguen siendo tuyos."),
        "who": ("Done by <a href=\"/about/\">Nicolás Ramos</a>, Odoo architect. Remote, in your timezone or ours."
                if en else "Lo hace <a href=\"/about/\">Nicolás Ramos</a>, arquitecto de Odoo. En remoto, en tu zona horaria o en la nuestra."),
        "form_h": "Ask about a deployment" if en else "Pregunta por una implantación",
        "form_p": ("We answer within two working days, with a scope and a date or a reason why not."
                   if en else "Respondemos en dos días laborables, con un alcance y una fecha o un motivo para no."),
        "name": "Name" if en else "Nombre", "company": "Company" if en else "Empresa",
        "email": "Work email" if en else "Correo de trabajo",
        "version": "Odoo version" if en else "Versión de Odoo",
        "v_unsure": "Not sure" if en else "No lo sé",
        "need": "What do you need" if en else "¿Qué necesitas",
        "ph": "Invoices, stock, a first install to try it..." if en else "Facturas, stock, una primera instalación para probarlo...",
        "consent": ("I have read the <a href=\"/privacy/\">privacy policy</a> and agree to be contacted about this enquiry."
                    if en else "He leído la <a href=\"/es/privacy/\">política de privacidad</a> y acepto que me contacten sobre esta consulta."),
        "send": "Send enquiry" if en else "Enviar consulta",
        "micro": "No newsletter, no tracking, no third party form service." if en else "Sin newsletter, sin seguimiento, sin servicios de formularios de terceros.",
        "odoo": "Odoo 18/17/16",
    }
    items = "\n".join(
        '          <li><svg viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="m3 8.5 3.2 3.2L13 5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><div><b>%s</b>%s</div></li>' % (b, d)
        for b, d in t["items"])
    return f'''
<main id="main">
<section class="svc-hero">
  <div class="container">
    <div class="svc-grid">
      <div>
        <p class="eyebrow">{t["eyebrow"]}</p>
        <h1 style="margin-top:16px">{t["h1"]}</h1>
        <p class="lead" style="margin-top:var(--s-5)">{t["lead"]}</p>
        <ul class="svc-list">
{items}
        </ul>
        <div class="not">
          <h3>{t["not_h"]}</h3>
          <p class="small" style="max-width:52ch">{t["not_p"]}</p>
          <p class="small" style="margin-top:var(--s-4)">{t["who"]}</p>
        </div>
      </div>
      <div class="form-card" id="contact">
        <h2 style="font-size:1.25rem">{t["form_h"]}</h2>
        <p class="small" style="margin-top:var(--s-2)">{t["form_p"]}</p>
        <form id="enquiry-form" data-locale="{locale}" action="mailto:hola@nicolasramos.es" method="post" novalidate>
          <div class="form-row">
            <div class="field"><label for="f-name">{t["name"]}</label><input class="input" id="f-name" name="name" type="text" autocomplete="name" required></div>
            <div class="field"><label for="f-company">{t["company"]}</label><input class="input" id="f-company" name="company" type="text" autocomplete="organization"></div>
          </div>
          <div class="field"><label for="f-email">{t["email"]}</label><input class="input" id="f-email" name="email" type="email" autocomplete="email" required></div>
          <div class="field"><label for="f-version">{t["version"]}</label>
            <select class="select" id="f-version" name="version"><option>Odoo 18</option><option>Odoo 17</option><option>Odoo 16</option><option>{t["v_unsure"]}</option></select>
          </div>
          <div class="field"><label for="f-need">{t["need"]}</label><textarea class="textarea" id="f-need" name="need" placeholder="{t["ph"]}"></textarea></div>
          <input type="text" name="company_website" tabindex="-1" autocomplete="off" style="position:absolute;left:-9999px" aria-hidden="true">
          <label class="checkbox"><input type="checkbox" name="consent" required> <span>{t["consent"]}</span></label>
          <p class="form-status" data-form-status hidden></p>
          <button class="btn btn--primary btn--block" type="submit">{t["send"]}</button>
          <p class="micro" style="text-align:center">{t["micro"]}</p>
        </form>
      </div>
    </div>
  </div>
</section>
</main>'''

add("/services/", dict(path="/services/", locale="en", title="OdooClaw deployment and support",
    desc="Have OdooClaw installed, configured and handed over on your own server. Remote deployment, training and support for Odoo 16, 17, 18 and 19.",
    hreflang_pair="/es/services/", active="services", og="/assets/img/og-services.png",
    schema=ld(bc([("Home", "/"), ("Services", "/services/")]))), services_body("en"), svc_css)
add("/es/services/", dict(path="/es/services/", locale="es", title="Implantación y soporte de OdooClaw",
    desc="Instalamos, configuramos y entregamos OdooClaw en tu propio servidor. Implantación remota, formación y soporte para Odoo 16, 17, 18 y 19.",
    hreflang_pair="/services/", active="services", og="/assets/img/og-services.png",
    schema=ld(bc([("Inicio", "/es/"), ("Servicios", "/es/services/")]))), services_body("es"), svc_css)

# ---- Changelog (index + entries) + RSS
_, log_css = extract(changelog_html)
def ver_slug(v): return "v" + v.replace(".", "-")
def entry_html(r, latest):
    secs = r["sections"]
    bullets = []
    for kind in ("added", "changed", "fixed", "removed"):
        for b in secs.get(kind, []):
            bullets.append("<li><b>%s:</b> %s</li>" % (kind.capitalize(), esc(b)))
    if not bullets:
        bullets.append("<li>No detailed notes were written for this release. See the commit history on GitHub.</li>")
    badge = '<div style="margin-top:12px"><span class="badge badge--pass"><span class="badge__dot"></span>Latest</span></div>' if latest else ""
    d = date.fromisoformat(r["date"]).strftime("%d %b %Y")
    return '<article class="entry%s">\n        <div>\n          <div class="entry__ver">v%s</div>\n          <div class="entry__date">%s</div>\n          %s\n        </div>\n        <div>\n          <h2>v%s</h2>\n          <ul>\n            %s\n          </ul>\n          <div class="entry__links">\n            <a class="link-arrow" href="/changelog/%s/">Full entry</a>\n            <a class="link-arrow" href="%s/releases/tag/v%s" data-outbound>Release on GitHub</a>\n            <a class="link-arrow" href="/docs/upgrade/">Upgrade guide</a>\n          </div>\n        </div>\n      </article>' % (
        "" if latest else " entry--compact", r["version"], d, badge, r["version"], "\n            ".join(bullets),
        ver_slug(r["version"]), DATA["github_repo"], r["version"])

log_body = f'''
<main id="main">
<section class="section">
  <div class="container">
    <p class="eyebrow">Releases</p>
    <h1 style="margin-top:16px">Changelog</h1>
    <p class="lead" style="margin-top:var(--s-5)">Every release, generated from the git tags at build time. If the build cannot read the tags, it fails instead of publishing a stale page.</p>
    <p style="margin-top:var(--s-5)"><a class="link-arrow" href="/feed.xml">RSS feed</a></p>
    <div class="log">
      {chr(10).join(entry_html(r, i == 0) for i, r in enumerate(RELEASES))}
    </div>
  </div>
</section>
</main>'''
add("/changelog/", dict(path="/changelog/", locale="en", title="OdooClaw changelog and releases",
    desc="Every OdooClaw release with what changed, upgrade notes and links, from {{version}} back to the first tag.",
    active="changelog", schema=ld(bc([("Home", "/"), ("Changelog", "/changelog/")]))), log_body, log_css)

for i, r in enumerate(RELEASES):
    secs = r["sections"]
    parts = []
    for kind in ("added", "changed", "fixed", "removed"):
        if secs.get(kind):
            parts.append('<h2 id="%s">%s</h2>\n    <ul>%s</ul>' % (kind, kind.capitalize(), "".join("<li>%s</li>" % esc(b) for b in secs[kind])))
    if not parts:
        parts.append('<p>No detailed notes were written for this release; the <a href="%s/releases/tag/v%s" data-outbound>GitHub release page</a> holds the commits.</p>' % (DATA["github_repo"], r["version"]))
    breaking = "None known. Read the bullets above and the GitHub release page before a production upgrade."
    body = doc_page("en", None, "Changelog", "v%s" % r["version"], "%s. %s" % (date.fromisoformat(r["date"]).strftime("%d %b %Y"), "Latest release." if i == 0 else "Release"),
                    "\n    ".join(parts) + f'''
    <h2 id="breaking">Breaking changes</h2>
    <p>{breaking}</p>
    <h2 id="upgrade">Upgrade</h2>
    <p>See the <a href="/docs/upgrade/">upgrade guide</a>. Rollback is checking out the previous tag and re-running the installer.</p>
    <p style="margin-top:var(--s-8)"><a class="btn btn--primary" href="{DATA["github_repo"]}/releases/tag/v{r["version"]}" data-outbound>Release on GitHub</a></p>''',
                    toc=[("breaking", "Breaking changes"), ("upgrade", "Upgrade")])
    add("/changelog/%s/" % ver_slug(r["version"]), dict(path="/changelog/%s/" % ver_slug(r["version"]), locale="en",
        title="OdooClaw v%s" % r["version"],
        desc="OdooClaw release v%s, %s: what changed, breaking changes and the upgrade path." % (r["version"], r["date"]),
        active="changelog", schema=ld(techarticle(), bc([("Home", "/"), ("Changelog", "/changelog/"), ("v%s" % r["version"], "/changelog/%s/" % ver_slug(r["version"]))]))), body, log_css)

GENERATED["feed.xml"] = '''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>OdooClaw releases</title><link>%s/</link>
<description>OdooClaw release notes</description><language>en</language>
%s
</channel></rss>''' % (BASE, "".join(
    '<item><title>OdooClaw v%s</title><link>%s/changelog/%s/</link><guid>%s/changelog/%s/</guid><pubDate>%s</pubDate><description>%s</description></item>' % (
        r["version"], BASE, ver_slug(r["version"]), BASE, ver_slug(r["version"]),
        date.fromisoformat(r["date"]).strftime("%a, %d %b %Y 09:00:00 +0000"),
        esc("; ".join(b for k in ("added", "changed", "fixed") for b in r["sections"].get(k, []))[:400] or "Release"))
    for r in RELEASES))

# ============================================================ written pages
def doc_entry(path, d, locale, crumb, active, og="/assets/img/og-docs.png"):
    add(path, dict(path=path, locale=locale, title=d["title"], desc=d["desc"],
                   hreflang_pair=d.get("hreflang"), active="docs", og=og,
                   schema=ld(techarticle(), bc([("Home", "/"), ("Docs", "/docs/"), (crumb, path)]))),
        doc_page(locale, active, crumb, d["h1"], d["lead"], d["main"], toc=d.get("toc")), DOC_CSS)

# quickstart / architecture / security from content module
add("/docs/quickstart/", dict(path="/docs/quickstart/", locale="en", title=C.QS["en"]["title"], desc=C.QS["en"]["desc"],
    hreflang_pair="/es/docs/quickstart/", active="docs", og="/assets/img/og-docs.png",
    schema=ld({"@type": "HowTo", "name": "Your first OdooClaw conversation"}, bc([("Home", "/"), ("Docs", "/docs/"), ("Quickstart", "/docs/quickstart/")]))),
    C.QS["en"]["body"], DOC_CSS := "")
add("/es/docs/quickstart/", dict(path="/es/docs/quickstart/", locale="es", title=C.QS["es"]["title"], desc=C.QS["es"]["desc"],
    hreflang_pair="/docs/quickstart/", active="docs", og="/assets/img/og-docs.png",
    schema=ld(bc([("Inicio", "/es/"), ("Docs", "/es/docs/"), ("Primeros pasos", "/es/docs/quickstart/")]))),
    C.QS["es"]["body"])
for path, mod, crumb, crumb_es, pair in [
    ("/docs/architecture/", C.ARCH, "Architecture", "Arquitectura", "/es/docs/architecture/"),
    ("/docs/security/", C.SEC, "Security", "Seguridad", "/es/docs/security/"),
]:
    d = mod["en"]
    add(path, dict(path=path, locale="en", title=d["title"], desc=d["desc"], hreflang_pair=pair, active="docs",
                   og="/assets/img/og-docs.png", schema=ld(techarticle(), bc([("Home", "/"), ("Docs", "/docs/"), (crumb, path)]))),
        doc_page("en", path, crumb, d["h1"], d["lead"], d["main"]), "")
    d = mod["es"]
    add(pair, dict(path=pair, locale="es", title=d["title"], desc=d["desc"], hreflang_pair=path, active="docs",
                   og="/assets/img/og-docs.png", schema=ld(techarticle(), bc([("Inicio", "/es/"), ("Docs", "/es/docs/"), (crumb_es, pair)]))),
        doc_page("es", pair, crumb_es, d["h1"], d["lead"], d["main"]), "")

for base, mod, crumb_en, crumb_es in [
    ("channels", C.CHN, "Channels", "Canales"),
    ("models", C.MDL, "Models", "Modelos"),
    ("commands", C.CMD, "Commands", "Comandos"),
    ("operations", C.OPS, "Operations", "Operación"),
]:
    p_en, p_es = "/docs/%s/" % base, "/es/docs/%s/" % base
    d = mod["en"]
    add(p_en, dict(path=p_en, locale="en", title=d["title"], desc=d["desc"], hreflang_pair=p_es, active="docs",
                   og="/assets/img/og-docs.png", schema=ld(techarticle(), bc([("Home", "/"), ("Docs", "/docs/"), (crumb_en, p_en)]))),
        doc_page("en", p_en, crumb_en, d["h1"], d["lead"], d["main"]), "")
    d = mod["es"]
    add(p_es, dict(path=p_es, locale="es", title=d["title"], desc=d["desc"], hreflang_pair=p_en, active="docs",
                   og="/assets/img/og-docs.png", schema=ld(techarticle(), bc([("Inicio", "/es/"), ("Docs", "/es/docs/"), (crumb_es, p_es)]))),
        doc_page("es", p_es, crumb_es, d["h1"], d["lead"], d["main"]), "")

for base, mod, crumb in [
    ("config-reference", C.CFR, "Configuration reference"),
    ("agents", C.AGT, "Agents and routing"),
    ("skills", C.SKL, "Skills"),
    ("scheduling", C.SCH, "Scheduling"),
    ("tools-config", C.TCF, "Tools configuration"),
    ("launcher", C.LCH, "Launcher"),
]:
    p_en = "/docs/%s/" % base
    d = mod["en"]
    add(p_en, dict(path=p_en, locale="en", title=d["title"], desc=d["desc"], active="docs",
                   og="/assets/img/og-docs.png", schema=ld(techarticle(), bc([("Home", "/"), ("Docs", "/docs/"), (crumb, p_en)]))),
        doc_page("en", p_en, crumb, d["h1"], d["lead"], d["main"]), "")

add("/docs/configuration/", dict(path="/docs/configuration/", locale="en", title=C.CFG["title"], desc=C.CFG["desc"],
    active="docs", schema=ld(techarticle(), bc([("Home", "/"), ("Docs", "/docs/"), ("Configuration", "/docs/configuration/")]))),
    doc_page("en", "/docs/configuration/", "Configuration", C.CFG["h1"], C.CFG["lead"], C.CFG["main"],
             toc=[("model", "Which model answers"), ("ports", "Ports and placement"), ("allowlist", "What tools may touch"), ("features", "Feature flags"), ("limits", "Limits")]), "")
add("/docs/troubleshooting/", dict(path="/docs/troubleshooting/", locale="en", title=C.TRS["title"], desc=C.TRS["desc"],
    active="docs", schema=ld(techarticle(), bc([("Home", "/"), ("Docs", "/docs/"), ("Troubleshooting", "/docs/troubleshooting/")]))),
    doc_page("en", "/docs/troubleshooting/", "Troubleshooting", C.TRS["h1"], C.TRS["lead"], C.TRS["main"]), "")
# ES troubleshooting: honest English-only note
trs_es = C.TRS["main"].replace('href="/docs/security/disclosure/"', 'href="/docs/security/disclosure/"')
add("/es/docs/troubleshooting/", dict(path="/es/docs/troubleshooting/", locale="en", title="OdooClaw troubleshooting (English only)",
    desc="Troubleshooting in English: the failures people actually hit after an install, from no reply in Discuss to the model that will not load.",
    active="docs", noindex=False),
    doc_page("en", "/docs/troubleshooting/", "Troubleshooting", C.TRS["h1"], C.TRS["lead"], C.TRS["main"]), "")

for path, d in C.SHORT.items():
    dd = d["en"]
    add(path, dict(path=path, locale="en", title=dd["title"], desc=dd["desc"], active="docs",
                   schema=ld(techarticle(), bc([("Home", "/"), ("Docs", "/docs/"), (dd["h1"], path)]))),
        doc_page("en", path, dd["h1"], dd["h1"], dd["lead"], dd["main"]), "")

for path, loc in [("/docs/ocr/", "en"), ("/es/docs/ocr/", "es")]:
    dd = C.OCR[loc]
    pair = "/es/docs/ocr/" if loc == "en" else "/docs/ocr/"
    crumb = "Invoice OCR" if loc == "en" else "OCR de facturas"
    add(path, dict(path=path, locale=loc, title=dd["title"], desc=dd["desc"], hreflang_pair=pair, active="docs",
                   schema=ld({"@type": "HowTo", "name": dd["h1"]}, techarticle(), bc([("Home" if loc == "en" else "Inicio", "/" if loc == "en" else "/es/"), ("Docs", path.rsplit("/", 2)[0] + "/"), (crumb, path)]))),
        doc_page(loc, path, crumb, dd["h1"], dd["lead"], dd["main"],
                 toc=[("review", "When it is not sure" if loc == "en" else "Cuando no está seguro"), ("path", "The review path" if loc == "en" else "El camino de revisión"), ("why", "Why it works" if loc == "en" else "Por qué funciona")]), "")

# ---- the Tower (EN + ES)
for _loc, _path, _crumb in [("en", "/docs/tower/", "The Tower"), ("es", "/es/docs/tower/", "La Torre")]:
    _d = C.TOWER[_loc]
    _pair = "/es/docs/tower/" if _loc == "en" else "/docs/tower/"
    add(_path, dict(path=_path, locale=_loc, title=_d["title"], desc=_d["desc"], hreflang_pair=_pair, active="docs",
                    og="/assets/img/tower.png",
                    schema=ld(techarticle(), bc([("Home" if _loc == "en" else "Inicio", "/" if _loc == "en" else "/es/"),
                                                 ("Docs", "/docs/" if _loc == "en" else "/es/docs/"),
                                                 (_crumb, _path)]))),
        doc_page(_loc, _path, _crumb, _d["h1"], _d["lead"], _d["main"], toc=_d["toc"]), "")

# ---- inside Odoo: artifacts, sessions, scheduled tasks (EN + ES)
for _loc, _path, _crumb in [("en", "/docs/inside-odoo/", "Inside Odoo"), ("es", "/es/docs/inside-odoo/", "Dentro de Odoo")]:
    _d = C.INSIDE[_loc]
    _pair = "/es/docs/inside-odoo/" if _loc == "en" else "/docs/inside-odoo/"
    add(_path, dict(path=_path, locale=_loc, title=_d["title"], desc=_d["desc"], hreflang_pair=_pair, active="docs",
                    og="/assets/img/og-docs.png",
                    schema=ld(techarticle(), bc([("Home" if _loc == "en" else "Inicio", "/" if _loc == "en" else "/es/"),
                                                 ("Docs", "/docs/" if _loc == "en" else "/es/docs/"),
                                                 (_crumb, _path)]))),
        doc_page(_loc, _path, _crumb, _d["h1"], _d["lead"], _d["main"], toc=_d["toc"]), "")

# ---- tool catalogue from tools.json
def tools_index():
    cards = "\n".join(
        '      <div class="card"><div class="card__body"><h3 class="card__title"><a href="/docs/tools/%s/">%s</a></h3><p class="small"><span class="num">%d</span> tools</p></div></div>'
        % ("views-reports" if d["key"] == "views" else d["key"], d["label"], d["count"]) for d in TOOLS["domains"] if d["key"] not in ("other",))
    other = next((d for d in TOOLS["domains"] if d["key"] == "other"), None)
    other_html = ('<p class="small">Plus <span class="num">%d</span> more tools listed under <a href="/docs/tools/other/">More tools</a>.</p>' % other["count"]) if other else ""
    return '''
    <p>The catalogue is generated from the MCP registry at build time: %s unique tools. Descriptions are being written per domain; the names are the contract.</p>
    <div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(240px,1fr))">
%s
    </div>
    %s
    <h2>Using the tools outside OdooClaw</h2>
    <p>All of them ship in the <code>odooclaw-mcp</code> package and work in any MCP client: see <a href="/mcp/">the MCP server page</a>.</p>''' % (TOOLS["count"], cards, other_html)

add("/docs/tools/", dict(path="/docs/tools/", locale="en", title="OdooClaw tool catalogue",
    desc="The %s MCP tools for Odoo grouped by domain: accounting, inventory, purchasing, sales, projects, workforce, views and reports." % TOOLS["count"],
    active="docs", schema=ld({"@type": "ItemList", "numberOfItems": TOOLS["count"]}, techarticle(), bc([("Home", "/"), ("Docs", "/docs/"), ("Tools", "/docs/tools/")]))),
    doc_page("en", "/docs/tools/", "Tool catalogue", "Tool catalogue", "%s tools, by domain." % TOOLS["count"], tools_index()), "")

def dom_slug(k): return "views-reports" if k == "views" else k
DOMAIN_LABEL = {d["key"]: d["label"] for d in TOOLS["domains"]}
for d in TOOLS["domains"]:
    if d["key"] == "other":
        continue
    names = "\n".join("<li><code>%s</code></li>" % t["name"] for t in d["tools"])
    add("/docs/tools/%s/" % dom_slug(d["key"]), dict(path="/docs/tools/%s/" % dom_slug(d["key"]), locale="en",
        title="%s tools (%d)" % (d["label"], d["count"]),
        desc="The %d OdooClaw MCP tools for %s, generated from the registry." % (d["count"], d["label"].lower()),
        active="docs", schema=ld(techarticle(), bc([("Home", "/"), ("Docs", "/docs/"), ("Tools", "/docs/tools/"), (d["label"], "/docs/tools/%s/" % dom_slug(d["key"]))]))),
        doc_page("en", "/docs/tools/%s/" % dom_slug(d["key"]), d["label"], "%s tools" % d["label"],
                 "%s tools, generated from the registry. Names are the contract; descriptions are on the way." % d["count"],
                 '<ul class="pop">%s</ul>' % names), "")

# ---- FAQ pages
add("/faq/", dict(path="/faq/", locale="en", title="OdooClaw FAQ: versions, hardware, data and licence",
    desc="Which Odoo versions work, whether you need a GPU, where your data stays, which model to pick and how upgrades behave.",
    hreflang_pair="/es/faq/", active=None, schema=ld(faq_schema_for("en"), bc([("Home", "/"), ("FAQ", "/faq/")]))),
    '<main id="main"><section class="section" style="padding-top:40px"><div class="container container--narrow"><h1>Before you install</h1></div></section>%s</main>' % faq_body("en"), "")
add("/es/faq/", dict(path="/es/faq/", locale="es", title="Preguntas frecuentes de OdooClaw",
    desc="Qué versiones de Odoo funcionan, si hace falta GPU, dónde quedan tus datos, qué modelo elegir y cómo se actualiza.",
    hreflang_pair="/faq/", active=None, schema=ld(faq_schema_for("es"), bc([("Inicio", "/es/"), ("FAQ", "/es/faq/")]))),
    '<main id="main"><section class="section" style="padding-top:40px"><div class="container container--narrow"><h1>Antes de instalar</h1></div></section>%s</main>' % faq_body("es"), "")

# ---- about / support / legal / licence / 404 / tier-1
add("/about/", dict(path="/about/", locale="en", title=C.ABOUT["title"], desc=C.ABOUT["desc"], active=None,
    schema=ld({"@type": "AboutPage"}, {"@type": "Organization", "name": "OdooClaw", "url": BASE + "/about/", "sameAs": [DATA["github_repo"], DATA["huggingface"]]})),
    C.ABOUT["body"], "")
for loc, path, pair in [("en", "/support/", "/es/support/"), ("es", "/es/support/", "/support/")]:
    d = C.SUPPORT[loc]
    add(path, dict(path=path, locale=loc, title=d["title"], desc=d["desc"], hreflang_pair=pair, active=None,
                   schema=ld(bc([("Home" if loc == "en" else "Inicio", "/" if loc == "en" else "/es/"), ("Support" if loc == "en" else "Soporte", path)]))),
        d["body"], "")
for path, d in C.LEGAL.items():
    dd = list(d.values())[0]
    loc = "es" if path.startswith("/es/") else "en"
    pair = {"en": {"privacy": "/es/privacy/", "terms": "/es/terms/"}, "es": {"privacy": "/privacy/", "terms": "/terms/"}}[loc]["privacy" if "privacy" in path else "terms"]
    add(path, dict(path=path, locale=loc, title=dd["title"], desc=dd["desc"], hreflang_pair=pair, active=None), dd["body"], "")
add("/licence/", dict(path="/licence/", locale="en", title=C.LICENCE["title"], desc=C.LICENCE["desc"], active=None), C.LICENCE["body"], "")
add("/404.html", dict(path="/404.html", locale="en", title=C.NOTFOUND["en"]["title"], desc=C.NOTFOUND["en"]["desc"], noindex=True), C.NOTFOUND["en"]["body"], "")
add("/es/404.html", dict(path="/es/404.html", locale="es", title=C.NOTFOUND["es"]["title"], desc=C.NOTFOUND["es"]["desc"], noindex=True), C.NOTFOUND["es"]["body"], "")
for path, d in [("/benchmarks/", C.BENCH), ("/models/", C.MODELS), ("/compare/", C.COMPARE),
                ("/contributing/", C.CONTRIB), ("/roadmap/", C.ROADMAP)]:
    add(path, dict(path=path, locale="en", title=d["title"], desc=d["desc"], active=None), d["body"], "")

# ---- docs search index (site.js contract)
_seen = set(); DOCS_INDEX = []
for p in sorted(x for x in OUT if x.startswith("/docs/") and x.endswith("/")):
    t = OUT[p].split("<title>")[1].split("</title>")[0]
    if p not in _seen: _seen.add(p); DOCS_INDEX.append({"title": t, "url": p})
idx_json = json.dumps(DOCS_INDEX, ensure_ascii=False).replace('"', "&quot;")
for p in ("/docs/", "/404.html", "/es/404.html"):
    if 'data-index="[]"' in OUT[p]:
        OUT[p] = OUT[p].replace('data-index="[]"', 'data-index="%s"' % idx_json)
# add search box to docs hub hero
OUT["/docs/"] = OUT["/docs/"].replace(
    "Written for the person who has to run it on Monday.</p>",
    '''Written for the person who has to run it on Monday.</p>
    <div id="docs-search" data-locale="en" data-index="%s" style="max-width:420px;margin-top:var(--s-6)">
      <label class="small" for="dq">Search the docs</label>
      <input class="input" id="dq" type="search" placeholder="install, ocr, security…" autocomplete="off">
      <div data-search-results hidden style="border:1px solid var(--ink-200);border-radius:var(--r-md);margin-top:var(--s-2);background:var(--paper)"></div>
    </div>''' % idx_json)

# ---- use cases (EN + ES)
add("/cases/", dict(path="/cases/", locale="en", title=K.INDEX["title"]["en"], desc=K.INDEX["desc"]["en"],
                    active="cases", hreflang_pair="/es/cases/", lang_pair="/es/cases/"),
    K.index_body("en"), K.CSS)
add("/es/cases/", dict(path="/es/cases/", locale="es", title=K.INDEX["title"]["es"], desc=K.INDEX["desc"]["es"],
                       active="cases", hreflang_pair="/cases/", lang_pair="/cases/"),
    K.index_body("es"), K.CSS)
for _c in K.CASES:
    _slug = _c["slug"]
    _schema_en, _body_en = K.case_body(_c, "en")
    add("/cases/%s/" % _slug, dict(path="/cases/%s/" % _slug, locale="en",
        title="%s | OdooClaw case" % _c["title"]["en"], desc=_c["desc"]["en"], active="cases",
        hreflang_pair="/es/cases/%s/" % _slug, lang_pair="/es/cases/%s/" % _slug, schema=_schema_en),
        _body_en, K.CSS)
    _schema_es, _body_es = K.case_body(_c, "es")
    add("/es/cases/%s/" % _slug, dict(path="/es/cases/%s/" % _slug, locale="es",
        title="%s | Caso de OdooClaw" % _c["title"]["es"], desc=_c["desc"]["es"], active="cases",
        hreflang_pair="/cases/%s/" % _slug, lang_pair="/cases/%s/" % _slug, schema=_schema_es),
        _body_es, K.CSS)

# ---- robots, sitemap, manifest, security.txt
GENERATED["robots.txt"] = "User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE
locs = []
for p in sorted(OUT):
    if p.endswith("404.html"): continue
    href = BASE + ("/" if p == "/" else p)
    page = OUT[p]
    lm = re.search(r'<html lang="([a-z]+)"', page)
    locale = lm.group(1) if lm else "en"
    alts = [('x-default', BASE + '/'), (locale, href)]
    for hm in re.finditer(r'<link rel="alternate" hreflang="(en|es)" href="([^"]+)"', page):
        if hm.group(1) != locale:
            alts.append((hm.group(1), hm.group(2)))
            break
    seen, urls = set(), []
    for l, u in alts:
        if l not in seen: seen.add(l); urls.append('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, u))
    locs.append('  <url><loc>%s</loc><lastmod>%s</lastmod>%s</url>' % (href, TODAY, "".join(urls)))
GENERATED["sitemap.xml"] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>' % "\n".join(locs)
GENERATED["site.webmanifest"] = json.dumps({"name": "OdooClaw", "short_name": "OdooClaw",
    "icons": [{"src": "/icon.png", "sizes": "512x512", "type": "image/png"},
              {"src": "/assets/img/icon.svg", "sizes": "any", "type": "image/svg+xml"},
              {"src": "/assets/img/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}],
    "theme_color": "#FCFCFD", "background_color": "#FCFCFD", "display": "browser"})
GENERATED["install.sh"] = """#!/usr/bin/env bash
# OdooClaw one-shot installer.
# macOS: Apple Silicon goes to the platform-detecting script on main (MLX via
# oMLX; never llama.cpp). Linux: pinned to the latest release (llama.cpp).
set -eo pipefail
if [ "$(uname -s)" = "Darwin" ]; then
  curl -fsSL https://raw.githubusercontent.com/nicolasramos/odooclaw/main/odooclaw/scripts/setup-local.sh | bash
else
  curl -fsSL https://raw.githubusercontent.com/nicolasramos/odooclaw/{v}/odooclaw/scripts/setup-local.sh | bash
fi
""".format(v=DATA["version"])
GENERATED[".well-known/security.txt"] = ("Contact: mailto:hola@nicolasramos.es\n"
    "Expires: 2027-12-01T00:00:00.000Z\nPreferred-Languages: en, es\nCanonical: %s/.well-known/security.txt\n" % BASE)

# ------------------------------------------------------------------ write out
DIST = os.path.join(ROOT, "dist")
import shutil
if os.path.exists(DIST): shutil.rmtree(DIST)
for p, html in OUT.items():
    assert p == "/" or (p.startswith("/") and p.count("//") == 0), "bad path " + repr(p)
    rel = "index.html" if p == "/" else (p.lstrip("/") + "index.html" if p.endswith("/") else p.lstrip("/"))
    if rel.endswith("/") or rel == "": print("SUSPECT", repr(p))
    out = os.path.join(DIST, rel)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
for name, content_str in GENERATED.items():
    out = os.path.join(DIST, name)
    os.makedirs(os.path.dirname(out) or DIST, exist_ok=True)
    open(out, "w", encoding="utf-8").write(content_str)

# ------------------------------------------------------------------ checks
errors = []
valid_paths = {p for p in OUT} | {"/" + g for g in GENERATED if not g.startswith(".")} | {"/.well-known/security.txt"}
for p, html in OUT.items():
    h1s = len(re.findall(r"<h1[\s>]", html))
    if h1s != 1: errors.append("%s: %d h1" % (p, h1s))
    m = re.search(r'<meta name="description" content="([^"]*)"', html)
    if not m or not m.group(1).strip(): errors.append("%s: empty meta description" % p)
    if m and len(m.group(1)) > 160: errors.append("%s: description %d chars" % (p, len(m.group(1))))
    if "<main" not in html: errors.append("%s: no <main> landmark" % p)
    ph = re.findall(r"\{(?:home|docs|version|tool_count|server_count|stars)\}", html)
    if ph: errors.append("%s: %d unresolved placeholders %s" % (p, len(ph), sorted(set(ph))[:3]))
    for href in re.findall(r'href="(/[^"#?]*)"', html):
        if href.startswith("/assets/") or href.startswith("/install.sh") or href == "/icon.png": continue
        if href not in valid_paths: errors.append("%s: broken link %s" % (p, href))
    n = len(re.findall(r'href="#"(?! data-seek)', html))
    if n: errors.append("%s: %d placeholder links" % (p, n))
print("pages:", len(OUT), "artifacts:", len(GENERATED))
if errors:
    print("ISSUES (%d):" % len(errors))
    for e in errors: print(" -", e)
else:
    print("ALL CHECKS PASS")
