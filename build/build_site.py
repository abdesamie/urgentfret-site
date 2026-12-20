import html
import os
import shutil
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content_fr, content_en, content_es
from legal import LEGAL, DATE as LEGAL_DATE

SITE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
DOMAIN = "https://logiterranea.com"
WA = "https://wa.me/33751288677"
LANGS = ["fr", "en", "es"]
CITIES = {
    "fr": ["Casablanca", "Rabat", "Marrakech", "Agadir", "Fès", "Meknès", "Oujda", "Tétouan", "Tanger"],
    "en": ["Casablanca", "Rabat", "Marrakech", "Agadir", "Fez", "Meknes", "Oujda", "Tetouan", "Tangier"],
    "es": ["Casablanca", "Rabat", "Marrakech", "Agadir", "Fez", "Mequinez", "Ujda", "Tetuán", "Tánger"],
}
CONTENT = {"fr": content_fr, "en": content_en, "es": content_es}

UPDATED = "2026-12-21"
NOINDEX = False
REVIEWED = False
BYLINE = {
    "fr": ("Équipe Logiterranea, Tanger", "Mis à jour le 21 décembre 2026"),
    "en": ("Logiterranea team, Tangier", "Updated December 21, 2026"),
    "es": ("Equipo Logiterranea, Tánger", "Actualizado el 21 de diciembre de 2026"),
}

# Anciennes adresses fusionnées dans un guide plus complet.
# GitHub Pages ne permet pas de redirection HTTP : on publie une page de renvoi
# avec canonique + meta refresh, ce que Google traite comme une redirection.
REDIRECTS = {
    "frontiere-et-delais-tanger-med": "tanger-med-operations-et-flux",
}

ROUTES = [
    {"slug": "maroc-algesiras", "from": "Maroc", "to": {"fr": "Algésiras / Espagne", "en": "Algeciras / Spain", "es": "Algeciras / España"}},
    {"slug": "maroc-madrid", "from": "Maroc", "to": {"fr": "Madrid", "en": "Madrid", "es": "Madrid"}},
    {"slug": "maroc-france", "from": "Maroc", "to": {"fr": "France", "en": "France", "es": "Francia"}},
    {"slug": "maroc-belgique", "from": "Maroc", "to": {"fr": "Belgique", "en": "Belgium", "es": "Bélgica"}},
    {"slug": "maroc-allemagne", "from": "Maroc", "to": {"fr": "Allemagne", "en": "Germany", "es": "Alemania"}},
]

T = {
    "fr": {
        "anchor": "#devis",
        "prefix": "Maroc ↔ ",
        "title": "Transport urgent Maroc ↔ {to} | Logiterranea",
        "desc": "Transport urgent Maroc ↔ {to}, dans les deux sens : chargement au Maroc ou en Europe, transporteur disponible sur votre trajet.",
        "h1": "Transport urgent entre le Maroc et {to}",
        "lead": "Vous devez expédier rapidement du Maroc vers {to}, ou de {to} vers le Maroc ? Décrivez votre besoin : nous identifions un transporteur disponible sur ce trajet, qui vous contacte et prend en charge l'opération.",
        "h2a": "Ce qui est inclus",
        "a": ["Transport dans les deux sens entre le Maroc et {to}", "Transporteur disponible sur ce trajet, autorisations et assurance vérifiées", "Choix entre camion complet, groupage express et température dirigée", "Prix proposé avant toute confirmation"],
        "labels": {"ports": "Port et passage de frontière", "goods": "Marchandises fréquentes", "prep": "Préparer votre demande", "timing": "Délais", "docs": "Documents généralement nécessaires", "faq": "Questions fréquentes", "guides": "Guides pratiques", "all": "Tous les guides", "other": "Autres trajets", "back": "Retour à l'accueil", "cta": "Demander Maroc → {to}", "cta_reverse": "Demander {to} → Maroc", "cta_wa": "Écrire sur WhatsApp", "more": "Lire le guide", "cta_generic": "Demander un transporteur", "origins": "Points de départ"},
        "docs": ["Facture commerciale et liste de colisage", "Documents de transport routier international (lettre de voiture CMR)", "Éléments douaniers, traités par le transporteur ou ses partenaires agréés"],
        "home": "../",
        "guides_home": "../guides/",
        "footer": "Tanger, Maroc",
        "wrap": "Tous les délais sont indicatifs et confirmés avant le départ.",
        "origins_note": "Chargement possible dans les villes indiquées ci-dessous, ou en Europe pour un envoi vers le Maroc. La sortie principale est Tanger Med ; selon la destination, d'autres ports peuvent être utilisés.",
        "reverse_h": "Dans l'autre sens : {to} → Maroc",
        "country": "Maroc",
    },
    "en": {
        "anchor": "#request",
        "prefix": "Morocco ↔ ",
        "title": "Urgent transport Morocco ↔ {to} | Logiterranea",
        "desc": "Urgent transport Morocco ↔ {to}, in both directions: loading in Morocco or Europe, an available carrier on your route.",
        "h1": "Urgent transport between Morocco and {to}",
        "lead": "Need to ship quickly from Morocco to {to}, or from {to} to Morocco? Describe your need: we identify a carrier available on this route, who contacts you and handles the operation.",
        "h2a": "What is included",
        "a": ["Transport in both directions between Morocco and {to}", "A carrier available on this route, with licences and insurance checked", "Choice of full truckload, express groupage or temperature-controlled transport", "Price shown before any confirmation"],
        "labels": {"ports": "Port and border crossing", "goods": "Common goods", "prep": "Preparing your request", "timing": "Lead times", "docs": "Documents usually required", "faq": "Frequently asked questions", "guides": "Practical guides", "all": "All guides", "other": "Other routes", "back": "Back to home", "cta": "Request Morocco → {to}", "cta_reverse": "Request {to} → Morocco", "cta_wa": "Message us on WhatsApp", "more": "Read the guide", "cta_generic": "Request a carrier", "origins": "Departure points"},
        "docs": ["Commercial invoice and packing list", "International road transport documents (CMR consignment note)", "Customs elements, handled by the carrier or its licensed partners"],
        "home": "../",
        "guides_home": "../guides/",
        "footer": "Tangier, Morocco",
        "wrap": "All lead times are indicative and confirmed before departure.",
        "origins_note": "Loading is possible in the cities listed below, or in Europe for shipments to Morocco. The main exit is Tangier Med; depending on the destination, other ports may be used.",
        "reverse_h": "The other way: {to} → Morocco",
        "country": "Morocco",
    },
    "es": {
        "anchor": "#solicitud",
        "prefix": "Marruecos ↔ ",
        "title": "Transporte urgente Marruecos ↔ {to} | Logiterranea",
        "desc": "Transporte urgente Marruecos ↔ {to}, en ambos sentidos: carga en Marruecos o en Europa, transportista disponible en su ruta.",
        "h1": "Transporte urgente entre Marruecos y {to}",
        "lead": "¿Necesita enviar rápidamente de Marruecos a {to}, o de {to} a Marruecos? Describa su necesidad: identificamos un transportista disponible en esta ruta, que le contacta y gestiona la operación.",
        "h2a": "Lo que incluye",
        "a": ["Transporte en ambos sentidos entre Marruecos y {to}", "Transportista disponible en esta ruta, con licencias y seguro verificados", "Elección entre camión completo, agrupaje express y temperatura controlada", "Precio mostrado antes de cualquier confirmación"],
        "labels": {"ports": "Puerto y paso de frontera", "goods": "Mercancía habitual", "prep": "Preparar su solicitud", "timing": "Plazos", "docs": "Documentos generalmente necesarios", "faq": "Preguntas frecuentes", "guides": "Guías prácticas", "all": "Todas las guías", "other": "Otras rutas", "back": "Volver al inicio", "cta": "Solicitar Marruecos → {to}", "cta_reverse": "Solicitar {to} → Marruecos", "cta_wa": "Escribir por WhatsApp", "more": "Leer la guía", "cta_generic": "Solicitar un transportista", "origins": "Puntos de salida"},
        "docs": ["Factura comercial y lista de empaque", "Documentos de transporte internacional por carretera (carta de porte CMR)", "Elementos aduaneros, gestionados por el transportista o sus agentes asociados"],
        "home": "../",
        "guides_home": "../guides/",
        "footer": "Tánger, Marruecos",
        "wrap": "Todos los plazos son orientativos y se confirman antes de la salida.",
        "origins_note": "Carga posible en las ciudades indicadas abajo, o en Europa para un envío hacia Marruecos. La salida principal es Tanger Med; según el destino, pueden utilizarse otros puertos.",
        "reverse_h": "En sentido inverso: {to} → Marruecos",
        "country": "Marruecos",
    },
}


def head(lang, title, desc, path, extra_ld="", og_type="website"):
    alts = "\n".join(
        f'  <link rel="alternate" hreflang="{l}" href="{DOMAIN}/{l}/{path}">' for l in LANGS
    )
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="canonical" href="{DOMAIN}/{lang}/{path}">
{alts}
  <link rel="alternate" hreflang="x-default" href="{DOMAIN}/en/{path}">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:url" content="{DOMAIN}/{lang}/{path}">
  <meta name="robots" content="{'noindex, nofollow' if NOINDEX else 'index, follow'}">
  <link rel="icon" type="image/svg+xml" href="{'../' * (path.count('/') + 1)}assets/icon.svg?v=6">
  <link rel="stylesheet" href="{'../' * (path.count('/') + 1)}assets/style.css?v=5">{extra_ld}
</head>
<body>
"""


def header(lang, root, home, guides_link, path, alt_paths=None):
    t = T[lang]
    alt = alt_paths or {l: path for l in LANGS}
    return f"""<header>
  <div class="container nav">
    <a class="logo" href="{home}"><img src="{root}assets/logo.svg?v=6" alt="Logiterranea" height="34"></a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-label="Menu">Menu</button>
    <nav class="nav-links">
      <a href="{home}">{t["labels"]["back"]}</a>
      <a href="{guides_link}">{t["labels"]["guides"]}</a>
    </nav>
    <div class="lang">
      <a href="{root}fr/{alt["fr"]}" lang="fr">FR</a>
      <a href="{root}en/{alt["en"]}" lang="en">EN</a>
      <a href="{root}es/{alt["es"]}" lang="es">ES</a>
    </div>
  </div>
</header>
"""


def footer(lang, root="../../"):
    t = T[lang]
    L = LEGAL[lang]
    return f"""<footer>
  <div class="container foot">
    <div>
      <strong>Logiterranea</strong><br>
      {t["footer"]}<br>
      <a href="tel:+33751288677">+33 751288677</a> · <a href="mailto:contact@logiterranea.com">contact@logiterranea.com</a>
    </div>
    <div>
      <a href="{root}{lang}/{L["slug_legal"]}/">{L["label_legal"]}</a> · <a href="{root}{lang}/{L["slug_privacy"]}/">{L["label_privacy"]}</a> · <a href="{root}{lang}/{L["slug_terms"]}/">{L["label_terms"]}</a>
    </div>
  </div>
</footer>

<a class="floating-wa" href="{WA}" target="_blank" rel="noopener">WhatsApp</a>
"""


def featured_articles(lang):
    """Guides liés à chaque trajet : le guide Tanger Med d'abord, puis les plus généraux."""
    articles = CONTENT[lang].ARTICLES
    port = [a for a in articles if a["slug"].startswith("tanger-med")]
    others = [a for a in articles if not a["slug"].startswith("tanger-med")]
    return (port[:1] + others[:2]) or articles[:3]


def route_page(lang, route):
    t = T[lang]
    c = CONTENT[lang].ROUTES[route["slug"]]
    to = route["to"][lang]
    slug = route["slug"]
    path = f"{slug}/"
    depth = "../../"
    title = t["title"].format(to=to)
    desc = t["desc"].format(to=to)
    ld = f"""
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Service",
    "name": "{html.escape(t["h1"].format(to=to))}",
    "description": "{html.escape(desc)}",
    "provider": {{ "@type": "Organization", "name": "Logiterranea" }},
    "areaServed": ["{html.escape(t["country"])}", "{html.escape(to)}"],
    "url": "{DOMAIN}/{lang}/{path}"
  }}
  </script>"""
    L = t["labels"]
    faq = "\n".join(
        f"""    <details>
      <summary>{html.escape(q)}</summary>
      <p>{html.escape(a)}</p>
    </details>"""
        for q, a in c["faq"]
    )
    others = "\n".join(
        f'      <a class="card" href="../{r["slug"]}/">{t["prefix"]}{r["to"][lang]}</a>'
        for r in ROUTES if r["slug"] != slug
    )
    guides = "\n".join(
        f'      <a class="card" href="{depth}{lang}/guides/{a["slug"]}/">{html.escape(a["title"])}</a>'
        for a in featured_articles(lang)
    )
    docs = "\n".join(f"      <li>{d}</li>" for d in t["docs"])
    inc = "\n".join(f"      <li>{x.format(to=to)}</li>" for x in t["a"])
    cities = " ".join(f'<span class="badge">{html.escape(x)}</span>' for x in CITIES[lang])
    to_q = quote(to)
    anchor = t["anchor"]
    return head(lang, title, desc, path, ld) + header(lang, depth, "../", "../guides/", path) + f"""
<main>

<section class="hero">
  <div class="container">
    <h1>{t["h1"].format(to=to)}</h1>
    <p class="lead">{t["lead"].format(to=to)}</p>
    <div class="actions">
      <a class="btn" href="../?to={to_q}{anchor}">{L["cta"].format(to=to)}</a>
      <a class="btn btn-outline" href="../?from={to_q}{anchor}">{L["cta_reverse"].format(to=to)}</a>
      <a class="btn btn-outline" href="{WA}" target="_blank" rel="noopener">{L["cta_wa"]}</a>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <p class="sub">{c["intro"]}</p>
    <h2>{t["h2a"]}</h2>
    <ul class="trust-list">
{inc}
    </ul>
  </div>
</section>

<section class="alt">
  <div class="container">
    <h2>{t["reverse_h"].format(to=to)}</h2>
    <p class="sub">{c["reverse"]}</p>
    <h2>{L["origins"]}</h2>
    <p class="sub">{t["origins_note"]}</p>
    <p class="badges">{cities}</p>
    <h2>{L["ports"]}</h2>
    <p class="sub">{c["ports"]}</p>
    <h2>{L["goods"]}</h2>
    <p class="sub">{c["goods"]}</p>
  </div>
</section>

<section>
  <div class="container">
    <h2>{L["prep"]}</h2>
    <p class="sub">{c["prep"]}</p>
    <h2>{L["docs"]}</h2>
    <ul class="trust-list">
{docs}
    </ul>
  </div>
</section>

<section class="alt">
  <div class="container">
    <h2>{L["timing"]}</h2>
    <p class="sub">{c["timing"]} {t["wrap"]}</p>
  </div>
</section>

<section>
  <div class="container">
    <h2>{L["faq"]}</h2>
    <p class="sub">&nbsp;</p>
{faq}
  </div>
</section>

<section class="alt">
  <div class="container">
    <h2>{L["guides"]}</h2>
    <div class="grid routes">
{guides}
    </div>
  </div>
</section>

<section>
  <div class="container">
    <h2>{L["other"]}</h2>
    <div class="grid routes">
{others}
    </div>
  </div>
</section>

</main>

{footer(lang, depth)}
<script src="{depth}assets/main.js"></script>
</body>
</html>
"""


def guides_index(lang):
    t = T[lang]
    L = t["labels"]
    path = "guides/"
    title = f"{L['guides']} | Logiterranea"
    desc = {
        "fr": "Guides pratiques pour les transports routiers entre le Maroc et l'Europe : documents, préparation d'une demande urgente, groupage, frontière et température dirigée.",
        "en": "Practical guides for road transport between Morocco and Europe: documents, urgent requests, groupage, border crossing and temperature-controlled transport.",
        "es": "Guías prácticas para el transporte por carretera entre Marruecos y Europa: documentos, solicitudes urgentes, agrupaje, frontera y temperatura controlada.",
    }[lang]
    items = "\n".join(
        f'      <a class="card" href="{a["slug"]}/"><h3>{html.escape(a["title"])}</h3><p>{html.escape(a["description"])}</p></a>'
        for a in CONTENT[lang].ARTICLES
    )
    return head(lang, title, desc, path) + header(lang, "../../", "../", "./", path) + f"""
<main>
<section class="hero">
  <div class="container">
    <h1>{L["guides"]}</h1>
    <p class="lead">{desc}</p>
  </div>
</section>
<section>
  <div class="container">
    <div class="grid routes">
{items}
    </div>
  </div>
</section>
</main>

{footer(lang, "../../")}
<script src="../../assets/main.js"></script>
</body>
</html>
"""


def article_page(lang, article):
    t = T[lang]
    L = t["labels"]
    path = f"guides/{article['slug']}/"
    title = f"{article['title']} | Logiterranea"
    desc = article["description"]
    body = []
    in_list = False
    for kind, text in article["body"]:
        if kind == "p":
            body.append(f"    <p>{html.escape(text)}</p>")
        elif kind == "h2":
            body.append(f"    <h2>{html.escape(text)}</h2>")
        elif kind == "ul":
            body.append("    <ul class=\"trust-list\">" + "".join(f"<li>{html.escape(x)}</li>" for x in text) + "</ul>")
    ld = f"""
  <script type="application/ld+json">
  {{
    "@context": "https://schema.org",
    "@type": "Article",
    "headline": "{html.escape(article["title"])}",
    "description": "{html.escape(desc)}",
    "inLanguage": "{lang}",
    "author": {{ "@type": "Organization", "name": "Logiterranea" }},
    "dateModified": "{UPDATED}",
    "url": "{DOMAIN}/{lang}/{path}"
  }}
  </script>"""
    author, updated = BYLINE[lang]
    review_note = "" if REVIEWED else "<!-- Contenu non relu par un professionnel : à vérifier avant publication -->\n"
    related = "\n".join(
        f'      <a class="card" href="../{a["slug"]}/">{html.escape(a["title"])}</a>'
        for a in CONTENT[lang].ARTICLES if a["slug"] != article["slug"]
    )
    route_links = "\n".join(
        f'      <a class="card" href="../../{r["slug"]}/">{T[lang]["prefix"]}{r["to"][lang]}</a>'
        for r in ROUTES
    )
    return head(lang, title, desc, path, ld, og_type="article") + header(lang, "../../../", "../../", "../", path) + f"""
{review_note}<main>
<section class="hero">
  <div class="container">
    <h1>{html.escape(article["title"])}</h1>
    <p class="lead">{html.escape(desc)}</p>
    <p class="badges"><span class="badge">{author}</span> <span class="badge">{updated}</span></p>
  </div>
</section>
<section>
  <div class="container" style="max-width:780px">
{chr(10).join(body)}
    <p style="margin-top:28px"><a class="btn" href="../../{T[lang]['anchor']}">{L["cta_generic"]}</a></p>
  </div>
</section>

<section class="alt">
  <div class="container">
    <h2>{L["other"]}</h2>
    <div class="grid routes">
{route_links}
    </div>
    <h2>{L["guides"]}</h2>
    <div class="grid routes">
{related}
    </div>
  </div>
</section>
</main>

{footer(lang, "../../../")}
<script src="../../../assets/main.js"></script>
</body>
</html>
"""


def redirect_page(lang, old_slug, new_slug):
    t = T[lang]
    L = t["labels"]
    target = f"../{new_slug}/"
    url = f"{DOMAIN}/{lang}/guides/{new_slug}/"
    text = {
        "fr": "Ce guide a été fusionné avec un guide plus complet.",
        "en": "This guide has been merged into a more complete one.",
        "es": "Esta guía se ha fusionado con una guía más completa.",
    }[lang]
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{html.escape(text)} | Logiterranea</title>
  <link rel="canonical" href="{url}">
  <meta http-equiv="refresh" content="0; url={url}">
  <script>window.location.replace("{url}");</script>
  <link rel="icon" type="image/svg+xml" href="../../../assets/icon.svg?v=6">
</head>
<body>
  <p>{html.escape(text)} <a href="{target}">{html.escape(L["guides"])}</a></p>
</body>
</html>
"""


def legal_page(lang, kind):
    L = LEGAL[lang]
    data = L[kind]
    slug = L[f"slug_{kind}"]
    path = f"{slug}/"
    title = f"{data['title']} | Logiterranea"
    desc = data["sections"][0][1][0]
    body = []
    for heading, paras in data["sections"]:
        body.append(f"    <h2>{html.escape(heading)}</h2>")
        for para in paras:
            body.append(f"    <p>{html.escape(para)}</p>")
    alt = {l: f"{LEGAL[l]['slug_' + kind]}/" for l in LANGS}
    return head(lang, title, desc[:155], path) + header(lang, "../../", "../", "../", path, alt) + f"""
<main>
<section class="hero">
  <div class="container">
    <h1>{html.escape(data['title'])}</h1>
    <p class="lead">{html.escape(L['draft'])}</p>
  </div>
</section>
<section>
  <div class="container" style="max-width:780px">
{chr(10).join(body)}
    <p class="form-note">{LEGAL_DATE}</p>
  </div>
</section>
</main>

{footer(lang, "../../")}
<script src="../../assets/main.js"></script>
</body>
</html>
"""


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def build():
    count = 0
    for lang in LANGS:
        for route in ROUTES:
            write(os.path.join(SITE, lang, route["slug"], "index.html"), route_page(lang, route))
            count += 1
        write(os.path.join(SITE, lang, "guides", "index.html"), guides_index(lang))
        write(os.path.join(SITE, lang, LEGAL[lang]["slug_legal"], "index.html"), legal_page(lang, "legal"))
        write(os.path.join(SITE, lang, LEGAL[lang]["slug_privacy"], "index.html"), legal_page(lang, "privacy"))
        write(os.path.join(SITE, lang, LEGAL[lang]["slug_terms"], "index.html"), legal_page(lang, "terms"))
        count += 1
        for article in CONTENT[lang].ARTICLES:
            write(os.path.join(SITE, lang, "guides", article["slug"], "index.html"), article_page(lang, article))
            count += 1
        for old_slug, new_slug in REDIRECTS.items():
            write(os.path.join(SITE, lang, "guides", old_slug, "index.html"), redirect_page(lang, old_slug, new_slug))
            count += 1
    print("pages generated:", count)
    if not REVIEWED:
        print("warning: articles not reviewed by a professional:", sum(len(CONTENT[l].ARTICLES) for l in LANGS))


def sitemap():
    urls = []
    for lang in LANGS:
        urls.append(f"{lang}/")
        urls.append(f"{lang}/guides/")
        urls += [f"{lang}/{r['slug']}/" for r in ROUTES]
        urls += [f"{lang}/guides/{a['slug']}/" for a in CONTENT[lang].ARTICLES]
    entries = []
    for p in urls:
        loc = f"{DOMAIN}/{p}"
        alts = "\n".join(
            f'    <xhtml:link rel="alternate" hreflang="{l}" href="{DOMAIN}/{l}/{p.split("/", 1)[1]}"/>' for l in LANGS
        )
        entries.append(f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{UPDATED}</lastmod>\n{alts}\n  </url>")
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    write(os.path.join(SITE, "sitemap.xml"), xml)
    print("sitemap urls:", len(urls))


if __name__ == "__main__":
    build()
    sitemap()
