#!/usr/bin/env python3
"""Genera las páginas publicadas de undrlighted.es a partir de src/template.html.

Uso (desde la raíz del repo):
    python3 tools/build.py            # genera las páginas y el sitemap
    node tools/prerender.js           # escribe el texto en el HTML (necesita Playwright)

Cada idioma y cada servicio tiene su propia URL. Toda la web sigue siendo la misma
página con secciones por #hash; lo que cambia es el idioma, la sección inicial y la
cabecera (título, descripción, hreflang, og y JSON-LD).
"""
import html, json, pathlib, re

# Guardia de la versión A: sin precios, sin bodas, sin preboda, sin WhatsApp.
# GitHub Pages publica la raíz del repo: src/template.html también es público.
PROHIBIDO = ["WhatsApp", "wa.me", "bodas:", "/img/bodas-", "preboda", "ezkontza aurreko", "Ezkontza aurreko",
             "price-only", 'data-page="packs"', "nav_packs", "packs_h", 'book:"',
             "Reservar", "Erreserbatu", "€", "SHOW_PRICES=true"]
SOLO_EN_JSONLD = ["Euskadi", "País Vasco", "Basque Country"]
LD = re.compile(r'<script type="application/ld\+json">.*?</script>', re.S)


def guardia(nombre, texto):
    fuera = [p for p in PROHIBIDO if p in texto]
    fuera += [p for p in SOLO_EN_JSONLD if p in LD.sub("", texto)]
    assert not fuera, f"{nombre}: {fuera}"

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://undrlighted.es"
LASTMOD = "2026-11-12"
# Código de verificación de Google Search Console (método «Etiqueta HTML»): solo el valor de content="…"
# No hace falta si verificas el dominio por DNS (propiedad de dominio).
GSC_TOKEN = ""
# Token de Cloudflare Web Analytics: solo el valor de "token" (32 caracteres hexadecimales).
# Sin cookies y sin banner de consentimiento. Vacío = no se añade nada.
CF_BEACON = ""  # Estadística de Cloudflare quitada (decisión de Adur, 14-dic-2026): sin cookies ni seguimiento
# Ficha del Perfil de Empresa de Google: enlace corto (https://g.page/…) o maps.app.goo.gl/…
# Se añade a sameAs del JSON-LD para unir la web con la ficha del mapa.
GBP_URL = ""

# Titular de portada. En las páginas de servicio el <h1> real es el del servicio, así que
# aquí el titular deja de ser encabezado: si no, cada página tendría dos <h1> (el de portada
# sigue en el HTML aunque el CSS lo oculte). Los estilos van por la clase, no por la etiqueta.
HERO_H1 = '<h1 class="hero-t"><span class="k" data-i18n="hero_k"></span><span class="l" data-i18n="hero_l1"></span><span class="l" data-i18n="hero_l2"></span></h1>'
HERO_P = HERO_H1.replace("<h1 ", "<p ").replace("</h1>", "</p>")

LOCALE = {"eu": "eu_ES", "es": "es_ES", "en": "en_GB"}
HOME = {"eu": "/", "es": "/es/", "en": "/en/"}

# Páginas de servicio: categoría de la galería, fotos y URL por idioma
SVC = {
    "retrato": {"cat": "estudio", "url": {"eu": "/erretratua/", "es": "/es/book-retrato/"},
                "ph": ["retrato-moda-estudio-13", "retrato-moda-estudio-10", "retrato-moda-estudio-12",
                       "retrato-moda-exteriores-25", "retrato-moda-exteriores-01", "retrato-moda-exteriores-07"]},
    "parejas": {"cat": "parejas", "url": {"eu": "/bikoteak/", "es": "/es/parejas/"},
                "ph": ["retrato-moda-exteriores-22", "retrato-moda-exteriores-18", "retrato-moda-exteriores-19",
                       "embarazo-09", "embarazo-05", "naturaleza-07"]},
    "embarazo": {"cat": "embarazo", "url": {"eu": "/haurdunaldia/", "es": "/es/embarazo/"},
                 "ph": ["embarazo-02", "embarazo-03", "embarazo-09", "embarazo-06", "embarazo-08", "embarazo-05"]},
    "familia": {"cat": "familia", "url": {"eu": "/familia/", "es": "/es/familia/"},
                "ph": ["familia-01", "familia-03", "familia-05", "familia-02", "familia-06", "familia-04"]},
    "deporte": {"cat": "deporte", "url": {"eu": "/kirola/", "es": "/es/deporte/"},
                "ph": ["deporte-11", "deporte-12", "deporte-14", "deporte-13", "deporte-15", "deporte-07"]},
    # Páginas cortas añadidas el 12-nov (Natura, Ekitaldiak, Markak)
    "naturaleza": {"cat": "naturaleza", "url": {"eu": "/natura/", "es": "/es/naturaleza/"}, "ph": ["naturaleza-10", "naturaleza-15", "naturaleza-11", "naturaleza-16", "naturaleza-12", "naturaleza-17"]},
    "eventos": {"cat": "eventos", "url": {"eu": "/ekitaldiak/", "es": "/es/eventos/"}, "ph": ["eventos-27", "eventos-25", "eventos-24", "eventos-30", "eventos-29", "eventos-28"]},
    "marcas": {"cat": "marcas", "url": {"eu": "/markak/", "es": "/es/marcas/"}, "ph": ["marcas-01", "marcas-02", "marcas-03", "marcas-05"]},
    # Página local (palabra clave «sesión de fotos en Gipuzkoa»): sin categoría propia, cada foto enlaza a su tipo
    "gipuzkoa": {"cat": "", "url": {"eu": "/argazki-saioa-gipuzkoa/", "es": "/es/sesion-de-fotos-gipuzkoa/"},
                 "ph": ["naturaleza-07", "retrato-moda-exteriores-22", "naturaleza-12",
                        "embarazo-03", "retrato-moda-estudio-13", "familia-01"]},
}

META = {
    "home": {
        "eu": ("Argazkilaria Eibarren · Undrlighted",
               "Erretratua, booka, bikoteak, haurdunaldia eta kirola, flasharekin edo argi naturalarekin, Eibartik Euskal Herri osora. Saio bakoitza xehetasunez prestatua."),
        "es": ("Fotógrafo en Eibar y Euskal Herria · Undrlighted",
               "Fotógrafo en Eibar: retrato, book, parejas, embarazo y deporte, con flash o luz natural. Cada sesión preparada al detalle, en toda Euskal Herria."),
        "en": ("Photographer in Eibar, Gipuzkoa and Bizkaia · Undrlighted",
               "Portrait, fashion and editorial, couples, family, sports, nature, maternity, brands and events. From Eibar across Euskal Herria."),
    },
    "retrato": {
        "eu": ("Booka eta erretratua Euskal Herrian · Undrlighted",
               "Aktore eta modeloentzako booka eta erretratua, flasharekin edo argi naturalarekin, estudioan edo kalean. Eibartik Euskal Herri osora, aurretiko dosierrarekin eta online galeriarekin."),
        "es": ("Book y retrato en Euskal Herria · Undrlighted",
               "Book para actores y modelos y retrato con flash o luz natural, en estudio o en la calle. Desde Eibar a toda Euskal Herria, con dossier previo y galería online."),
    },
    "parejas": {
        "eu": ("Bikote argazki saioa Euskal Herrian · Undrlighted",
               "Bikote saioak argi naturalarekin eta flasharekin, kostaldean, mendian edo gauez hirian. Katalogoko jarrerarik gabe. Eibartik Euskal Herri osora."),
        "es": ("Sesión de fotos de pareja en Euskal Herria · Undrlighted",
               "Sesiones de pareja con luz natural y flash, en la costa, en el monte o de noche en la ciudad. Sin poses de catálogo. Desde Eibar a toda Euskal Herria."),
    },
    "embarazo": {
        "eu": ("Haurdunaldiko argazki saioa Euskal Herrian · Undrlighted",
               "Haurdunaldiko argazkiak estudioan edo naturan, argi gutxirekin eta giroz beteak. Egokiena 28. eta 34. asteen artean. Eibartik Euskal Herri osora."),
        "es": ("Sesión de fotos de embarazo en Euskal Herria · Undrlighted",
               "Fotos de embarazo en estudio o en la naturaleza, en clave baja y con atmósfera. Lo ideal, entre las semanas 28 y 34. Desde Eibar a toda Euskal Herria."),
    },
    "familia": {
        "eu": ("Familia argazki saioa Euskal Herrian · Undrlighted",
               "Familia argazkiak argi naturalarekin eta jolasean, jarrerarik gabe. Dagoeneko korrika eta jolasten duten haurrekin. Eibartik Euskal Herri osora."),
        "es": ("Sesión de fotos en familia en Euskal Herria · Undrlighted",
               "Fotos de familia con luz natural y juego, dinámicas y sin poses. Con niños que ya corren y juegan. Desde Eibar a toda Euskal Herria."),
    },
    "naturaleza": {
        "eu": ("Argazki saioa naturan Euskal Herrian · Undrlighted", "Saioak basoan, mendian edo itsaslabarrean, argi naturalarekin: bakarrik, bikotean edo haurdun. Eibartik Euskal Herri osora, dosierrarekin."),
        "es": ("Sesión de fotos en la naturaleza · Undrlighted", "Sesiones en el bosque, el monte o el acantilado con luz natural: a solas, en pareja o de embarazo. Desde Eibar a toda Euskal Herria, con dossier previo."),
    },
    "eventos": {
        "eu": ("Ekitaldien argazkilaritza Euskal Herrian · Undrlighted", "Lasterketak, dantza emanaldiak eta lehiaketak, argi gutxirekin ere. Klub, elkarte eta antolatzaileentzat, neurrira. Eibartik Euskal Herri osora."),
        "es": ("Fotografía de eventos en Euskal Herria · Undrlighted", "Carreras, actuaciones de danza y competiciones, también con poca luz. Para clubes, asociaciones y organizadores, a medida. Desde Eibar a toda Euskal Herria."),
    },
    "marcas": {
        "eu": ("Argazkilaritza marketarako · Undrlighted", "Produktua modeloarekin, lookbooka eta sareetarako edukia, flasharekin eta estilo propioarekin. Euskal Herriko marketarako, neurrira, webgunearekin ere."),
        "es": ("Fotografía para marcas en Euskal Herria · Undrlighted", "Producto con modelo, lookbook y contenido para redes, con flash y estilo propio. Para marcas de Euskal Herria, a medida, y también con la web."),
    },
    "gipuzkoa": {
        "eu": ("Argazki saioa Gipuzkoan: familia, bikotea eta erretratua",
               "Zure argazki saioa Gipuzkoan prestatzeko gida: lekuak, ordurik onenak, zer jantzi eta nolakoa den familia, bikote edo erretratu saio bat Eibartik."),
        "es": ("Sesión de fotos en Gipuzkoa: familia, pareja y retrato",
               "Guía para preparar tu sesión de fotos en Gipuzkoa: lugares, mejor hora, qué ropa llevar y cómo es una sesión de familia, pareja o retrato desde Eibar."),
    },
    "deporte": {
        "eu": ("Kirol argazkilaritza Euskal Herrian · Undrlighted",
               "Runninga, traila, BTTa, motocrossa edo skatea flasharekin eta iragarki estiloan. Kirol argazkilaria Eibartik Euskal Herri osora."),
        "es": ("Fotografía deportiva en Euskal Herria · Undrlighted",
               "Running, trail, BTT, motocross o skate con flash y estilo de anuncio. Fotógrafo deportivo desde Eibar para toda Euskal Herria."),
    },
}

# Nombres de servicio para el JSON-LD (castellano en todas las versiones: es el dato, no el texto visible)
SERVICES_LD = ["Book y retrato", "Sesión de pareja", "Sesión de embarazo", "Sesión de familia", "Fotografía deportiva", "Moda y editorial", "Sesión en la naturaleza", "Fotografía de eventos", "Fotografía para marcas"]
SVC_LD_NAME = {"retrato": "Book y retrato", "parejas": "Sesión de pareja", "embarazo": "Sesión de embarazo", "familia": "Sesión de familia", "deporte": "Fotografía deportiva",
               "gipuzkoa": "Sesión de fotos en Gipuzkoa",
               "naturaleza": "Sesión en la naturaleza", "eventos": "Fotografía de eventos", "marcas": "Fotografía para marcas"}

BUSINESS = {
    "@type": "ProfessionalService",
    "@id": SITE + "/#negocio",
    "name": "Undrlighted",
    "description": "Fotografía de retrato, moda, parejas, embarazo, naturaleza y deporte, con flash o luz natural, desde Eibar a toda Euskal Herria.",
    "url": SITE + "/",
    "image": SITE + "/img/retrato-moda-exteriores-01.jpg",
    "logo": SITE + "/img/favicon-512.png",
    "email": "undrlighted@gmail.com",
    "address": {"@type": "PostalAddress", "addressLocality": "Eibar", "addressRegion": "Gipuzkoa", "addressCountry": "ES"},
    "areaServed": ["Eibar", "Gipuzkoa", "Bizkaia", "Araba", "Nafarroa", "Euskal Herria"],
    "knowsLanguage": ["eu", "es", "en"],
    "founder": {"@type": "Person", "name": "Adur", "jobTitle": "Fotógrafo"},
    "sameAs": ["https://www.instagram.com/undrlighted/"] + ([GBP_URL] if GBP_URL else []),
    "hasOfferCatalog": {
        "@type": "OfferCatalog", "name": "Sesiones de fotos",
        "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in SERVICES_LD],
    },
}


def pages():
    """Todas las páginas: (grupo, idioma, ruta URL, ruta inicial del SPA)."""
    out = [("home", L, HOME[L], "inicio") for L in ("eu", "es", "en")]
    for k, c in SVC.items():
        for L, u in c["url"].items():
            out.append((k, L, u, "svc/" + k))
    return out


def alternates(group):
    if group == "home":
        return dict(HOME)
    return dict(SVC[group]["url"])


def lang_target(group, L):
    """A dónde lleva el botón de idioma desde esta página."""
    alt = alternates(group)
    if L in alt:
        return alt[L]
    return HOME[L] + ("#galeria/" + SVC[group]["cat"] if SVC[group]["cat"] else "")


def jsonld(group, L, url, texts):
    title, desc = META[group][L]
    graph = [
        {"@type": "WebSite", "@id": SITE + "/#web", "url": SITE + "/", "name": "Undrlighted", "inLanguage": ["eu", "es", "en"]},
        BUSINESS,
        {"@type": "WebPage", "@id": SITE + url + "#pagina", "url": SITE + url, "name": title, "description": desc,
         "inLanguage": L, "isPartOf": {"@id": SITE + "/#web"}, "about": {"@id": SITE + "/#negocio"}},
    ]
    if group != "home":
        graph.append({"@type": "Service", "name": SVC_LD_NAME[group], "serviceType": SVC_LD_NAME[group],
                      "url": SITE + url, "provider": {"@id": SITE + "/#negocio"},
                      "areaServed": "Gipuzkoa" if group == "gipuzkoa" else "Euskal Herria", "description": desc})
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Undrlighted", "item": SITE + HOME[L]},
            {"@type": "ListItem", "position": 2, "name": texts[L]["svc"][group]["nav"], "item": SITE + url}]})
        graph.append({"@type": "FAQPage", "inLanguage": L, "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in texts[L]["svc"][group].get("faq") or texts[L]["faq"]]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)


def head(group, L, url, texts):
    title, desc = META[group][L]
    e = lambda x: html.escape(x, quote=True)
    img = SITE + ("/img/retrato-moda-exteriores-01.jpg" if group == "home" else f"/img/{SVC[group]['ph'][0]}.jpg")
    alt = alternates(group)
    lines = [f'<title>{e(title)}</title>',
             f'<meta name="description" content="{e(desc)}">',
             f'<link rel="canonical" href="{SITE}{url}">']
    lines += [f'<link rel="alternate" hreflang="{l2}" href="{SITE}{u}">' for l2, u in alt.items()]
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{alt.get("eu", "/")}">')
    lines += [f'<meta property="og:type" content="website">',
              f'<meta property="og:site_name" content="Undrlighted">',
              f'<meta property="og:locale" content="{LOCALE[L]}">']
    lines += [f'<meta property="og:locale:alternate" content="{LOCALE[l2]}">' for l2 in alt if l2 != L]
    lines += [f'<meta property="og:title" content="{e(title)}">',
              f'<meta property="og:description" content="{e(desc)}">',
              f'<meta property="og:url" content="{SITE}{url}">',
              f'<meta property="og:image" content="{img}">',
              '<meta name="twitter:card" content="summary_large_image">',
              '<meta name="robots" content="max-image-preview:large">',
              '<meta name="color-scheme" content="dark">']
    if GSC_TOKEN and group == "home" and L == "eu":
        lines.append(f'<meta name="google-site-verification" content="{e(GSC_TOKEN)}">')
    if CF_BEACON:
        lines.append('<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" '
                     f'data-cf-beacon=\'{{"token": "{e(CF_BEACON)}"}}\'></script>')
    lines.append('<script type="application/ld+json">\n' + jsonld(group, L, url, texts) + '\n</script>')
    return "\n".join(lines)


def lang_links(group, L):
    out = []
    for l2 in ("eu", "es", "en"):
        cur = "true" if l2 == L else "false"
        out.append(f'        <a href="{lang_target(group, l2)}" hreflang="{l2}" lang="{l2}" data-lang="{l2}" aria-current="{cur}">{l2.upper()}</a>')
    return "\n".join(out)


def load_texts(tpl):
    """Lee T (los textos de la web) del propio template con Node, para no duplicarlos."""
    import subprocess
    i = tpl.index("const T = {")
    j = tpl.index("\n};", i) + 3
    js = tpl[i:j] + "\nprocess.stdout.write(JSON.stringify(T));"
    return json.loads(subprocess.run(["node", "-e", js], capture_output=True, text=True, check=True).stdout)


def main():
    tpl = (ROOT / "src/template.html").read_text(encoding="utf-8")
    assert not list((ROOT / "img").glob("**/bodas-*")), "borra img/bodas-* e img/m/bodas-*"
    guardia("src/template.html", tpl)
    texts = load_texts(tpl)
    svc_js = {k: {"cat": c["cat"], "ph": c["ph"], "url": c["url"]} for k, c in SVC.items()}
    tpl = tpl.replace("/*SVC*/{}", json.dumps(svc_js, ensure_ascii=False), 1)
    built = []
    for group, L, url, route in pages():
        page = tpl.replace("<!--HEAD-->", head(group, L, url, texts), 1)
        page = page.replace('<html lang="eu" data-lang="eu" data-route="inicio">',
                            f'<html lang="{L}" data-lang="{L}" data-route="{route}">', 1)
        page = page.replace("<!--LANGLINKS-->", lang_links(group, L), 1)
        page = page.replace('<a class="logo" href="#inicio"', f'<a class="logo" href="{HOME[L]}"', 1)
        if group != "home":
            assert HERO_H1 in page, "no encuentro el titular de portada"
            page = page.replace(HERO_H1, HERO_P, 1)
        dest = ROOT / url.strip("/") / "index.html" if url != "/" else ROOT / "index.html"
        guardia(url, page)
        built.append((dest, page, url))
    # Si alguna página no pasa el guardia, no se escribe ninguna.
    written = []
    for dest, page, url in built:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
        written.append(url)

    # sitemap con alternativas por idioma
    rows = []
    for group, L, url, _ in pages():
        alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l2}" href="{SITE}{u}"/>' for l2, u in alternates(group).items())
        rows.append(f"  <url>\n    <loc>{SITE}{url}</loc>\n    <lastmod>{LASTMOD}</lastmod>{alts}\n  </url>")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows) + "\n</urlset>\n", encoding="utf-8")
    (ROOT / "tools/pages.json").write_text(json.dumps(written, indent=1), encoding="utf-8")
    print("\n".join(written))


if __name__ == "__main__":
    main()
