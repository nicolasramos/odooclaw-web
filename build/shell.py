#!/usr/bin/env python3
"""Shared page shell: head, header, mobile menu, footer.

Class names come from the design system (t_ee04a076). The mobile menu panel
implements design spec section 9.2, which the mockups left as a stub.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "build", "data.json")))

BASE = "https://odooclaw.dev"

MARK_LIGHT = '''<svg class="brand__mark" viewBox="0 0 32 32" aria-hidden="true">
        <path d="M6.4 27.6C8.4 18 13.4 10 24.6 5.4" stroke="#6D1A80" stroke-width="3.2" stroke-linecap="round" fill="none"/>
        <path d="M8 28.4C9.8 20 14.6 13.6 27 10" stroke="#9622AA" stroke-width="3" stroke-linecap="round" fill="none"/>
        <path d="M9.8 29C11 22.6 16.2 17.6 27.6 15.2" stroke="#B44FD0" stroke-width="2.8" stroke-linecap="round" fill="none"/>
        <circle cx="6.6" cy="27.2" r="2.3" fill="#3B0A45"/>
      </svg>'''

MARK_DARK = '''<svg class="brand__mark" viewBox="0 0 32 32" aria-hidden="true">
        <path d="M6.4 27.6C8.4 18 13.4 10 24.6 5.4" stroke="#B44FD0" stroke-width="3.2" stroke-linecap="round" fill="none"/>
        <path d="M8 28.4C9.8 20 14.6 13.6 27 10" stroke="#D08CE4" stroke-width="3" stroke-linecap="round" fill="none"/>
        <path d="M9.8 29C11 22.6 16.2 17.6 27.6 15.2" stroke="#E9C7F2" stroke-width="2.8" stroke-linecap="round" fill="none"/>
        <circle cx="6.6" cy="27.2" r="2.3" fill="#B44FD0"/>
      </svg>'''

GH_ICON = '<svg viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8Z"/></svg>'

# Product disclosure items: (label, href, description)
PRODUCT_ITEMS = [
    ("Security", "/docs/security/", "Permissions, ToolGuard, fails closed"),
    ("Benchmarks", "/benchmarks/", "Measured tok/s by hardware"),
    ("Compare", "/compare/", "Local versus cloud, by category"),
    ("MCP server", "/mcp/", "Odoo tools for any MCP client"),
    ("Models", "/models/", "Light and Vision, on Hugging Face"),
    ("Decision model", "/decision-model/", "One classifier per area"),
]


def _t(d, key):
    """Fetch a data value; fail the build if missing (copy deck rule 12)."""
    if key not in d:
        raise SystemExit(f"BUILD FAIL: missing build variable {{{{{key}}}}}")
    return d[key]


def head(page, data):
    """page: dict with path, locale, title, description, og, schema, noindex."""
    d = data or DATA
    path = page["path"]
    locale = page.get("locale", "en")
    url = BASE + path
    title = _inject(page["title"], d)
    desc = _inject(page.get("desc", ""), d)
    og = page.get("og", "/assets/img/og-home.png")
    og_url = BASE + og if og.startswith("/") else og

    hreflang = []
    if page.get("hreflang_pair"):
        hreflang.append(f'    <link rel="alternate" hreflang="{locale}" href="{url}">')
        hreflang.append(f'    <link rel="alternate" hreflang="{ "es" if locale == "en" else "en" }" href="{BASE}{page["hreflang_pair"]}">')
        hreflang.append(f'    <link rel="alternate" hreflang="x-default" href="{BASE}/">')
    else:
        hreflang.append(f'    <link rel="alternate" hreflang="{locale}" href="{url}">')
        hreflang.append(f'    <link rel="alternate" hreflang="x-default" href="{BASE}/">')

    noindex = '    <meta name="robots" content="noindex, nofollow">\n' if page.get("noindex") else ""
    schema = page.get("schema")
    schema_tag = f'    <script type="application/ld+json">{schema}</script>\n' if schema else ""

    preload = '    <link rel="preload" href="/assets/fonts/inter-tight-400700.woff2" as="font" type="font/woff2" crossorigin>\n'

    return f'''<!DOCTYPE html>
<html lang="{locale}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{noindex}<link rel="canonical" href="{url}">
{chr(10).join(hreflang)}
<meta property="og:type" content="website">
<meta property="og:site_name" content="OdooClaw">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="{ "es_ES" if locale == "es" else "en_US" }">
<meta name="twitter:card" content="summary_large_image">
{schema_tag}<link rel="icon" type="image/png" sizes="512x512" href="/icon.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/img/apple-touch-icon.png">
{preload}<link rel="stylesheet" href="/assets/fonts/fonts.css">
<link rel="stylesheet" href="/assets/css/tokens.css">
<link rel="stylesheet" href="/assets/css/components.css">
''' + page.get("extra_head", "") + '''</head>
'''


def _inject(text, d):
    """Replace {{var}} with data; raise if unresolved."""
    def sub(m):
        key = m.group(1).strip()
        if key not in d:
            raise SystemExit(f"BUILD FAIL: unresolved variable {{{{{key}}}}} in: {text[:80]}")
        return str(d[key])
    return re.sub(r"\{\{(\w+)\}\}", sub, text)


def header(data, locale, active, lang_pair=None):
    """active: one of product, docs, cases, changelog, services, or None."""
    d = data or DATA
    home = "/es/" if locale == "es" else "/"
    docs = "/es/docs/" if locale == "es" else "/docs/"
    changelog = "/changelog/"
    services = "/es/services/" if locale == "es" else "/services/"
    cases = "/es/cases/" if locale == "es" else "/cases/"
    other = lang_pair or ("/es/" if locale == "en" else "/")
    other_lang = "es" if locale == "en" else "en"

    def cls(name):
        return ' class="nav__link nav__link--current" aria-current="page"' if active == name else ' class="nav__link"'

    disc_items = "\n".join(
        f'            <a class="disclosure__link" href="{href}"><b>{label}</b><span>{desc}</span></a>'
        for label, href, desc in PRODUCT_ITEMS
    )
    install = _t(d, "nav_install") if "nav_install" in d else ("Instalar OdooClaw" if locale == "es" else "Install OdooClaw")

    return f'''<body>
<a class="skip-link" href="#main">{"Saltar al contenido" if locale == "es" else "Skip to content"}</a>

<header class="site-header">
  <div class="container container--wide site-header__inner">
    <a class="brand" href="{home}">
      {MARK_LIGHT}
      <span class="brand__name">Odoo<em>Claw</em></span>
    </a>

    <nav class="nav" aria-label="Main">
      <a{cls("product")} href="{docs}" aria-expanded="false" data-disclosure="product">{"Producto" if locale == "es" else "Product"}
        <svg class="nav__caret" viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M3 4.5 6 7.5 9 4.5" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>
      </a>
      <a{cls("docs")} href="{docs}">Docs</a>
      <a{cls("cases")} href="{cases}">{"Casos" if locale == "es" else "Cases"}</a>
      <a{cls("changelog")} href="{changelog}">{"Novedades (EN)" if locale == "es" else "Changelog"}</a>
      <a{cls("services")} href="{services}">{"Servicios" if locale == "es" else "Services"}</a>
    </nav>

    <div class="header-actions">
      <div class="lang-switch" role="group" aria-label="Language">
        <span aria-current="true">{locale.upper()}</span><a href="{other}" hreflang="{other_lang}">{other_lang.upper()}</a>
      </div>
      <a class="github-link" href="{_t(d, "github_repo")}" rel="noopener">
        {GH_ICON}
        <span>{"Star" if locale == "es" else "Star"}</span><span class="github-link__count num">{_t(d, "stars")}</span>
      </a>
      <a class="btn btn--primary btn--sm header-cta" href="{docs}install/">{install}</a>
      <button class="menu-btn" aria-label="{"Abrir menú" if locale == "es" else "Open menu"}" aria-expanded="false" aria-controls="mobile-menu">
        <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
      </button>
    </div>
  </div>

  <div class="disclosure" id="disclosure-product" hidden>
    <div class="container container--wide">
      <div class="disclosure__grid">
{disc_items}
      </div>
    </div>
  </div>
</header>

<nav class="mobile-menu" id="mobile-menu" aria-label="Menu" hidden>
  <div class="mobile-menu__inner">
    <div class="mobile-menu__row">
      <div class="lang-switch lang-switch--lg" role="group" aria-label="Language">
        <span aria-current="true">{locale.upper()}</span><a href="{other}" hreflang="{other_lang}">{other_lang.upper()}</a>
      </div>
      <button class="menu-btn" aria-label="{"Cerrar menú" if locale == "es" else "Close menu"}">
        <svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>
      </button>
    </div>
    <a class="mobile-menu__link" href="{docs}">Docs</a>
    <a class="mobile-menu__link" href="{cases}">{"Casos" if locale == "es" else "Cases"}</a>
    <a class="mobile-menu__link" href="{changelog}">{"Novedades (EN)" if locale == "es" else "Changelog"}</a>
    <a class="mobile-menu__link" href="{services}">{"Servicios" if locale == "es" else "Services"}</a>
    <p class="mobile-menu__group">{"Producto" if locale == "es" else "Product"}</p>
{chr(10).join(f'    <a class="mobile-menu__link mobile-menu__link--sub" href="{href}">{label}</a>' for label, href, _ in PRODUCT_ITEMS)}
    <a class="mobile-menu__link" href="{_t(d, "github_repo")}" rel="noopener">GitHub</a>
    <a class="btn btn--primary mobile-menu__cta" href="{docs}install/">{install}</a>
  </div>
</nav>
'''


def footer(data, locale, lang_pair=None):
    d = data or DATA
    home = "/es/" if locale == "es" else "/"
    docs = "/es/docs/" if locale == "es" else "/docs/"
    services = "/es/services/" if locale == "es" else "/services/"
    faq = "/es/faq/" if locale == "es" else "/faq/"
    support = "/es/support/" if locale == "es" else "/support/"
    cases = "/es/cases/" if locale == "es" else "/cases/"
    other = lang_pair or ("/es/" if locale == "en" else "/")
    other_lang = "es" if locale == "en" else "en"

    col_product = f"""<div class="footer__col">
        <h2>Product</h2>
        <ul>
          <li><a href="{home}#capabilities">Overview</a></li>
          <li><a href="{cases}">{"Casos de uso" if locale == "es" else "Use cases"}</a></li>
          <li><a href="{docs}security/">Security</a></li>
          <li><a href="/benchmarks/">Benchmarks</a></li>
          <li><a href="/compare/">Compare</a></li>
          <li><a href="/mcp/">MCP server</a></li>
          <li><a href="/models/">Models</a></li>
        </ul>
      </div>"""
    col_docs = f"""<div class="footer__col">
        <h2>{"Documentación" if locale == "es" else "Documentation"}</h2>
        <ul>
          <li><a href="{docs}install/">{"Instalación" if locale == "es" else "Install"}</a></li>
          <li><a href="{docs}quickstart/">{"Primeros pasos" if locale == "es" else "Quickstart"}</a></li>
          <li><a href="{docs}architecture/">{"Arquitectura" if locale == "es" else "Architecture"}</a></li>
          <li><a href="/docs/configuration/">Configuration</a></li>
          <li><a href="/docs/tools/">{"Catálogo de herramientas" if locale == "es" else "Tool catalogue"}</a></li>
          <li><a href="{docs}troubleshooting/">{"Solución de problemas" if locale == "es" else "Troubleshooting"}</a></li>
        </ul>
      </div>"""
    col_project = f"""<div class="footer__col">
        <h2>{"Proyecto" if locale == "es" else "Project"}</h2>
        <ul>
          <li><a href="{_t(d, "github_repo")}" rel="noopener">GitHub</a></li>
          <li><a href="{_t(d, "github_repo")}/releases" rel="noopener">{"Versiones" if locale == "es" else "Releases"}</a></li>
          <li><a href="{_t(d, "huggingface")}" rel="noopener">Hugging Face</a></li>
          <li><a href="/licence/">{"Licencias" if locale == "es" else "Licence"}</a></li>
          <li><a href="/contributing/">Contributing</a></li>
          <li><a href="/roadmap/">Roadmap</a></li>
        </ul>
      </div>"""
    col_company = f"""<div class="footer__col">
        <h2>{"Empresa" if locale == "es" else "Company"}</h2>
        <ul>
          <li><a href="/about/">About</a></li>
          <li><a href="{services}">{"Servicios" if locale == "es" else "Services"}</a></li>
          <li><a href="{support}">{"Soporte" if locale == "es" else "Support"}</a></li>
          <li><a href="mailto:hola@nicolasramos.es">{"Contacto" if locale == "es" else "Contact"}</a></li>
        </ul>
      </div>"""

    brand_desc = (
        "Un asistente de IA de código abierto para Odoo que corre en tu propio hardware. Entorno MIT, autoalojado, sin suscripciones."
        if locale == "es" else
        "An open source AI assistant for Odoo that runs on your own hardware. MIT runtime, self hosted, no subscriptions."
    )
    licence_line = (
        "Entorno y servidor MCP: MIT. Módulos de Odoo: AGPL-3 y LGPL-3."
        if locale == "es" else
        "Runtime and MCP server: MIT. Odoo modules: AGPL-3 and LGPL-3."
    )

    return f'''
<footer class="site-footer on-dark">
  <div class="container container--wide">
    <div class="footer__top">
      <div class="footer__brand">
        <a class="brand" href="{home}">
          {MARK_DARK}
          <span class="brand__name">Odoo<em style="color:var(--violet-400)">Claw</em></span>
        </a>
        <p>{brand_desc}</p>
      </div>
      {col_product}
      {col_docs}
      {col_project}
      {col_company}
    </div>

    <div class="footer__legal">
      <span>© {_t(d, "year")} Nicolás Ramos</span>
      <span class="footer__licence">{licence_line}</span>
      <a href="{ "/es/privacy/" if locale == "es" else "/privacy/" }">{"Privacidad" if locale == "es" else "Privacy"}</a>
      <a href="{ "/es/terms/" if locale == "es" else "/terms/" }">{"Términos" if locale == "es" else "Terms"}</a>
      <a href="/licence/">{"Licencias" if locale == "es" else "Licence"}</a>
      <a href="/docs/security/disclosure/">{"Divulgación de seguridad" if locale == "es" else "Security disclosure"}</a>
      <span class="spacer"></span>
      <div class="lang-switch" role="group" aria-label="Language">
        <span aria-current="true">{locale.upper()}</span><a href="{other}" hreflang="{other_lang}">{other_lang.upper()}</a>
      </div>
    </div>
  </div>
</footer>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
'''


def render(page, data, body, page_css=""):
    """Assemble a full page from meta dict + body fragment."""
    d = data or DATA
    locale = page.get("locale", "en")
    css = f'<style>\n{page_css}\n</style>\n' if page_css else ""
    body = _inject(body, d)
    if "<main" not in body:
        body = f'<main id="main">\n{body}\n</main>'
    extra_head = ""
    if css:
        extra_head = css
    head_html = head({**page, "extra_head": extra_head}, d)
    header_html = header(d, locale, page.get("active"), page.get("lang_pair"))
    footer_html = footer(d, locale, page.get("lang_pair"))
    return head_html + header_html + body + footer_html
