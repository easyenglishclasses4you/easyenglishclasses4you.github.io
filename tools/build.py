#!/usr/bin/env python3
"""Build the blog: blog/_src/*.md  ->  blog/<slug>.html, blog/index.html, sitemap.xml.

Multilingual: one post = one slug. Write the English original as
  blog/_src/YYYY-MM-DD-slug.md            (lang: en)
and optional translations with the SAME slug and date:
  blog/_src/YYYY-MM-DD-slug.de.md         (lang: de)
  blog/_src/YYYY-MM-DD-slug.fr.md         (lang: fr)
  blog/_src/YYYY-MM-DD-slug.it.md         (lang: it)
The English (or first) version is published as blog/<slug>.html, the others as
blog/<slug>-de.html, blog/<slug>-fr.html, blog/<slug>-it.html, linked with flags.

Each source file starts with a front-matter block:
---
title: Post title
description: One sentence for Google (max ~155 chars)
date: 2026-12-12
slug: url-friendly-slug
lang: de            # de or en
keyword: QUIZ       # WhatsApp keyword for the CTA
tags: Weihnachten, Vokabeln
---
Markdown body...

Run:  python3 tools/build.py   (needs: pip install markdown)
"""
import html, json, os, re, datetime, glob
import markdown
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flags import DE, EN, FR, IT
FLAG = {"de": DE, "en": EN, "fr": FR, "it": IT}
LANG_NAME = {"de": "Deutsch", "en": "English", "fr": "Français", "it": "Italiano"}

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "blog", "_src")
OUT = os.path.join(ROOT, "blog")
SITE = "https://easyenglishclasses4you.github.io"
WA = "41778049793"
IG = "https://www.instagram.com/easyenglishclasses4you/"
TT = "https://www.tiktok.com/@easyenglishclasses4u"
TG = "https://t.me/+41778049793"

T = {
    "de": dict(home="Startseite", courses="Kurse", blog="Blog", contact="Kontakt",
               cta_h="Englisch lernen in Oerlikon & Seebach?",
               cta_p="Kleine Gruppen und Privatunterricht für Kinder, Jugendliche und Erwachsene in Zürich Nord – vor Ort oder online.",
               cta_wa='Schreiben Sie „{k}“ auf WhatsApp', cta_web="Kurse ansehen",
               follow="Mehr Englisch-Tipps jeden Tag:", more="Weitere Artikel",
               blog_title="Englisch-Blog Zürich: Tipps, Vokabeln & typische Fehler",
               blog_h1="Englisch-Blog: jeden Tag ein Tipp",
               blog_desc="Tägliche Englisch-Tipps aus Zürich Oerlikon & Seebach: Vokabeln, typische Fehler, britische Traditionen und Hilfe für Kinder und Erwachsene.",
               blog_intro="Jeden Tag ein kurzer, praktischer Englisch-Tipp – passend zur Jahreszeit. Von Ihrer Englischschule in Zürich Oerlikon & Seebach.",
               wa_text="Hallo! Ich habe Ihren Blog gelesen ({k}) und möchte Infos zu den Englischkursen."),
    "en": dict(home="Home", courses="Courses", blog="Blog", contact="Contact",
               cta_h="Learn English in Oerlikon & Seebach?",
               cta_p="Small groups and private lessons for kids, teens and adults in Zürich Nord – in person or online.",
               cta_wa='Write "{k}" on WhatsApp', cta_web="See our courses",
               follow="More English tips every day:", more="More articles",
               wa_text="Hi! I read your blog ({k}) and I'd like info about your English classes.",
               blog_title="English Blog Zürich: Daily Tips, Words & Mistakes",
               blog_h1="English Blog: one tip a day",
               blog_desc="Daily English tips from Zürich Oerlikon & Seebach: vocabulary, common mistakes, British culture, Business English and help for kids. Also in Deutsch, Français, Italiano.",
               blog_intro="One short, practical English tip every day – always in season. From your English school in Zürich Oerlikon & Seebach. Tap a flag to read a post in Deutsch, Français or Italiano.",
               mid_h="Want to speak like this – without thinking twice?",
               mid_p="Our small groups in Oerlikon & Seebach are filling up. Message us and we'll find your level and the right group this week.",
               langs="Read in:"),
    "fr": dict(home="Accueil", courses="Cours", blog="Blog", contact="Contact",
               cta_h="Apprendre l'anglais à Oerlikon & Seebach ?",
               cta_p="Petits groupes et cours particuliers pour enfants, ados et adultes à Zurich Nord – en présentiel ou en ligne.",
               cta_wa="Écrivez « {k} » sur WhatsApp", cta_web="Voir nos cours",
               follow="Plus d'astuces d'anglais chaque jour :", more="Autres articles",
               wa_text="Bonjour ! J'ai lu votre blog ({k}) et je voudrais des infos sur vos cours d'anglais.",
               mid_h="Envie de parler comme ça – sans hésiter ?",
               mid_p="Nos petits groupes à Oerlikon et Seebach se remplissent. Écrivez-nous : nous trouvons votre niveau et le bon groupe cette semaine.",
               langs="Lire en :"),
    "it": dict(home="Home", courses="Corsi", blog="Blog", contact="Contatti",
               cta_h="Imparare l'inglese a Oerlikon & Seebach?",
               cta_p="Piccoli gruppi e lezioni private per bambini, ragazzi e adulti a Zurigo Nord – in presenza o online.",
               cta_wa="Scrivi «{k}» su WhatsApp", cta_web="Vedi i corsi",
               follow="Altri consigli di inglese ogni giorno:", more="Altri articoli",
               wa_text="Ciao! Ho letto il vostro blog ({k}) e vorrei informazioni sui corsi di inglese.",
               mid_h="Vuoi parlare così – senza pensarci due volte?",
               mid_p="I nostri piccoli gruppi a Oerlikon e Seebach si stanno riempiendo. Scrivici: troviamo il tuo livello e il gruppo giusto questa settimana.",
               langs="Leggi in:"),
}
T["en"]["kw_blog"] = "BLOG"
T["de"].update(kw_blog="BLOG",
               blog_title="Englisch-Blog Zürich: Tipps, Vokabeln & typische Fehler",
               blog_h1="Englisch-Blog: jeden Tag ein Tipp",
               blog_desc="Tägliche Englisch-Tipps aus Zürich Oerlikon & Seebach: Vokabeln, typische Fehler, britische Kultur, Business English und Hilfe für Kinder.",
               blog_intro="Jeden Tag ein kurzer, praktischer Englisch-Tipp – passend zur Jahreszeit. Von Ihrer Englischschule in Zürich Oerlikon & Seebach. Klicken Sie auf eine Flagge für eine andere Sprache.")
T["fr"].update(kw_blog="BLOG",
               blog_title="Blog d'anglais Zurich : astuces, vocabulaire, erreurs",
               blog_h1="Blog d'anglais : une astuce par jour",
               blog_desc="Des astuces d'anglais chaque jour depuis Zurich Oerlikon & Seebach : vocabulaire, erreurs fréquentes, culture britannique, Business English et aide pour les enfants.",
               blog_intro="Chaque jour, une astuce d'anglais courte et pratique – toujours de saison. Par votre école d'anglais à Zurich Oerlikon & Seebach. Cliquez sur un drapeau pour changer de langue.")
T["it"].update(kw_blog="BLOG",
               blog_title="Blog di inglese Zurigo: consigli, vocaboli, errori",
               blog_h1="Blog di inglese: un consiglio al giorno",
               blog_desc="Consigli di inglese ogni giorno da Zurigo Oerlikon & Seebach: vocaboli, errori comuni, cultura britannica, Business English e aiuto per i bambini.",
               blog_intro="Ogni giorno un consiglio di inglese breve e pratico – sempre di stagione. Dalla tua scuola di inglese a Zurigo Oerlikon & Seebach. Clicca su una bandiera per cambiare lingua.")
T["de"].update(mid_h="Möchten Sie so sprechen – ohne lange nachzudenken?",
               mid_p="Unsere kleinen Gruppen in Oerlikon & Seebach füllen sich. Schreiben Sie uns – wir finden diese Woche Ihr Niveau und die passende Gruppe.",
               langs="Lesen auf:")

NAV = """<nav class="simple-nav"><div class="inner">
<a class="brand" href="/">Manchester English Academy</a>
<div class="links"><a href="/?lang={lang}">{home}</a><a href="/?lang={lang}#courses">{courses}</a><a class="nav-blog-pill" href="{blogindex}">{blog}</a><a href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp</a></div>
<div class="blog-flags">{flags}</div>
</div></nav>"""

FOOT = """<footer class="footer"><div class="container"><div class="footer-bottom">
<p>© {year} Manchester English Academy · Easy English Classes · Zürich Oerlikon &amp; Seebach ·
<a href="https://wa.me/{wa}" target="_blank" rel="noopener">WhatsApp +41 77 804 97 93</a> ·
<a href="{ig}" target="_blank" rel="noopener">Instagram</a> · <a href="{tt}" target="_blank" rel="noopener">TikTok</a> ·
<a href="/privacy.html">Datenschutz / Privacy</a></p></div></div></footer>
<a href="{tg}" class="tg-float" target="_blank" rel="noopener" aria-label="Telegram" title="Telegram"><svg viewBox="0 0 24 24" width="28" height="28" fill="#fff" aria-hidden="true"><path d="M21.9 4.3 18.7 19.4c-.2 1-.9 1.3-1.7.8l-4.8-3.5-2.3 2.2c-.3.3-.5.5-1 .5l.3-4.9 8.9-8c.4-.3-.1-.5-.6-.2L6.5 13.2 1.8 11.7c-1-.3-1-1 .2-1.5L20.5 3c.9-.3 1.6.2 1.4 1.3z"/></svg></a>
<a href="https://wa.me/{wa}" class="wa-float" target="_blank" rel="noopener" aria-label="WhatsApp"><svg viewBox="0 0 32 32" width="30" height="30" fill="#fff" aria-hidden="true"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.2.6 4.4 1.7 6.3L3 29l7.3-1.9c1.8 1 3.8 1.5 5.8 1.5 7 0 12.7-5.6 12.7-12.6S23 3 16 3zm0 23.1c-1.9 0-3.7-.5-5.3-1.4l-.4-.2-4.3 1.1 1.2-4.2-.3-.4c-1-1.7-1.6-3.6-1.6-5.5C5.3 9.9 10.1 5.2 16 5.2s10.7 4.7 10.7 10.5S21.9 26.1 16 26.1z"/></svg></a>"""

HEAD = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">{alts}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="{ogtype}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%87%AC%F0%9F%87%A7%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="/styles.css?v=5">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&family=Roboto:wght@300;400;500&display=swap" rel="stylesheet">
<script type="application/ld+json">{ld}</script>
</head>
<body>"""


def parse(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        raise SystemExit(f"No front matter in {path}")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    meta["body"] = m.group(2)
    for req in ("title", "description", "date", "slug"):
        if req not in meta:
            raise SystemExit(f"{path}: missing {req}")
    meta.setdefault("lang", "de")
    meta.setdefault("keyword", "INFO")
    meta.setdefault("tags", "")
    return meta


def fix_lists(text):
    """Python-Markdown needs a blank line before a list; add it where missing."""
    out, prev = [], ""
    for line in text.splitlines():
        is_item = re.match(r"^\s*([-*+]|\d+\.)\s", line)
        prev_item = re.match(r"^\s*([-*+]|\d+\.)\s", prev)
        if is_item and prev.strip() and not prev_item:
            out.append("")
        out.append(line)
        prev = line
    return "\n".join(out)


def wa_link(lang, k):
    from urllib.parse import quote
    return f"https://wa.me/{WA}?text=" + quote(T[lang]["wa_text"].format(k=k))


def page_name(p):
    return p["slug"] + ("" if p.get("_primary") else "-" + p["lang"]) + ".html"


def flag_links(versions, current=None):
    out = []
    for v in versions:
        cls = ' class="cur"' if v is current else ""
        out.append(f'<a{cls} href="/blog/{page_name(v)}" hreflang="{v["lang"]}" title="{LANG_NAME[v["lang"]]}">'
                   f'<img src="{FLAG[v["lang"]]}" alt="{LANG_NAME[v["lang"]]}" width="28" height="19"></a>')
    return "".join(out)


def alternates(versions):
    out = "".join(f'\n<link rel="alternate" hreflang="{v["lang"]}" href="{SITE}/blog/{page_name(v)}">' for v in versions)
    prim = next((v for v in versions if v.get("_primary")), versions[0])
    return out + f'\n<link rel="alternate" hreflang="x-default" href="{SITE}/blog/{page_name(prim)}">'


INDEX_FILE = {"en": "index.html", "de": "de.html", "fr": "fr.html", "it": "it.html"}


def index_url(lang):
    return "/blog/" + ("" if lang == "en" else INDEX_FILE[lang])


def nav_flags(links, current):
    return "".join(f'<a{" class=\"cur\"" if l == current else ""} href="{u}" hreflang="{l}" title="{LANG_NAME[l]}">'
                   f'<img src="{FLAG[l]}" alt="{LANG_NAME[l]}" width="28" height="19"></a>' for l, u in links)


def cta_box(t, lang, k):
    return (f'<div class="cta-box"><h3>{t["cta_h"]}</h3><p>{t["cta_p"]}</p>'
            f'<a class="btn btn-primary" href="{wa_link(lang, k)}" target="_blank" rel="noopener">{t["cta_wa"].format(k=html.escape(k))}</a>'
            f'<a class="btn btn-telegram" href="{TG}" target="_blank" rel="noopener">Telegram</a>'
            f'<a class="btn btn-secondary" href="/?lang={lang}#courses">{t["cta_web"]}</a></div>')


def mid_cta(t, lang, k):
    return (f'<div class="cta-box cta-mid"><h3>{t["mid_h"]}</h3><p>{t["mid_p"]}</p>'
            f'<a class="btn btn-primary" href="{wa_link(lang, k)}" target="_blank" rel="noopener">{t["cta_wa"].format(k=html.escape(k))}</a></div>')


def seo_title(t, brand=" | English Academy Zürich", limit=60):
    return t + brand if len(t + brand) <= limit else t


def seo_desc(d, limit=155):
    if len(d) <= limit:
        return d
    cut = d[:limit - 1].rsplit(" ", 1)[0].rstrip(" ,;:–-")
    return cut + "…"


def render_post(p, versions, others):
    t = T[p["lang"]]
    url = f"{SITE}/blog/{page_name(p)}"
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "BlogPosting",
        "headline": p["title"], "description": p["description"],
        "datePublished": p["date"], "dateModified": p["date"],
        "inLanguage": p["lang"], "mainEntityOfPage": url,
        "image": f"{SITE}/images/og.jpg",
        "author": {"@type": "Organization", "name": "Manchester English Academy"},
        "publisher": {"@type": "Organization", "name": "Manchester English Academy",
                      "logo": {"@type": "ImageObject", "url": f"{SITE}/images/og.jpg"}},
    }, ensure_ascii=False)
    body = markdown.markdown(fix_lists(p["body"]), extensions=["extra"])
    # sales CTA in the middle of the article (before the 3rd section heading)
    parts = body.split("<h2")
    if len(parts) > 3:
        body = "<h2".join(parts[:3]) + mid_cta(t, p["lang"], p["keyword"]) + "<h2" + "<h2".join(parts[3:])
    related = "".join(f'<li><a href="/blog/{page_name(o)}">{html.escape(o["title"])}</a></li>' for o in others[:3])
    switch = (f'<p class="post-langs">{t["langs"]} {flag_links(versions, p)}</p>' if len(versions) > 1 else "")
    d = datetime.date.fromisoformat(p["date"])
    return (HEAD.format(lang=p["lang"], title=html.escape(seo_title(p["title"])),
                        desc=html.escape(seo_desc(p["description"])), url=url, ogtype="article", SITE=SITE, ld=ld,
                        alts=alternates(versions) if len(versions) > 1 else "")
            + NAV.format(wa=WA, lang=p["lang"], blogindex=index_url(p["lang"]),
                         flags=nav_flags([(v["lang"], "/blog/" + page_name(v)) for v in versions], p["lang"]), **t)
            + f'<main class="page"><article>{switch}<h1>{html.escape(p["title"])}</h1>'
            + f'<p class="meta">{d.strftime("%d.%m.%Y")} · Manchester English Academy, Zürich Oerlikon &amp; Seebach</p>'
            + body
            + cta_box(t, p["lang"], p["keyword"])
            + f'<p class="social-row">{t["follow"]} <a href="{IG}" target="_blank" rel="noopener">Instagram</a>'
            + f'<a href="{TT}" target="_blank" rel="noopener">TikTok</a><a href="{TG}" target="_blank" rel="noopener">Telegram</a></p>'
            + (f'<h2>{t["more"]}</h2><ul>{related}</ul>' if related else "")
            + "</article></main>"
            + FOOT.format(year=d.year, wa=WA, ig=IG, tt=TT, tg=TG) + "\n</body>\n</html>\n")


def render_index(groups, lang):
    t = T[lang]
    items = ""
    for versions in groups:
        v = next((x for x in versions if x["lang"] == lang), versions[0])
        flags = f'<span class="flags">{flag_links(versions)}</span>' if len(versions) > 1 else ""
        items += (f'<li><a class="title" href="/blog/{page_name(v)}">{html.escape(v["title"])}</a>'
                  f'<div class="meta">{datetime.date.fromisoformat(v["date"]).strftime("%d.%m.%Y")} {flags}</div>'
                  f'<p class="excerpt">{html.escape(v["description"])}</p></li>')
    url = SITE + index_url(lang)
    ld = json.dumps({"@context": "https://schema.org", "@type": "Blog", "name": t["blog_h1"], "inLanguage": lang,
                     "url": url, "publisher": {"@type": "Organization", "name": "Manchester English Academy"}},
                    ensure_ascii=False)
    alts = "".join(f'\n<link rel="alternate" hreflang="{l}" href="{SITE}{index_url(l)}">' for l in INDEX_FILE)
    return (HEAD.format(lang=lang, title=t["blog_title"], desc=seo_desc(t["blog_desc"]), url=url,
                        ogtype="website", SITE=SITE, ld=ld, alts=alts)
            + NAV.format(wa=WA, lang=lang, blogindex=index_url(lang),
                         flags=nav_flags([(l, index_url(l)) for l in INDEX_FILE], lang), **t)
            + f'<main class="page"><h1>{t["blog_h1"]}</h1><p>{t["blog_intro"]}</p>'
            + cta_box(t, lang, t["kw_blog"])
            + f'<ul class="post-list">{items}</ul>'
            + f'<p class="social-row">{t["follow"]} <a href="{IG}" target="_blank" rel="noopener">Instagram</a>'
            + f'<a href="{TT}" target="_blank" rel="noopener">TikTok</a></p></main>'
            + FOOT.format(year=datetime.date.today().year, wa=WA, ig=IG, tt=TT, tg=TG) + "\n</body>\n</html>\n")


def main():
    today = datetime.date.today().isoformat()
    posts = [parse(f) for f in sorted(glob.glob(os.path.join(SRC, "*.md")))]
    for p in posts:
        if p["lang"] not in T:
            raise SystemExit(f"Unsupported lang {p['lang']} in {p['slug']}")
    by_slug = {}
    for p in posts:
        by_slug.setdefault(p["slug"], []).append(p)
    groups = []
    order = {"en": 0, "de": 1, "fr": 2, "it": 3}
    for slug, vs in by_slug.items():
        langs = [v["lang"] for v in vs]
        if len(langs) != len(set(langs)):
            raise SystemExit(f"Duplicate language for slug {slug}")
        vs.sort(key=lambda v: order[v["lang"]])
        vs[0]["_primary"] = True
        if vs[0]["date"] <= today:
            groups.append(vs)
    groups.sort(key=lambda g: g[0]["date"], reverse=True)
    for vs in groups:
        for p in vs:
            others = [g[0] if not any(x["lang"] == p["lang"] for x in g) else next(x for x in g if x["lang"] == p["lang"])
                      for g in groups if g is not vs]
            open(os.path.join(OUT, page_name(p)), "w", encoding="utf-8").write(render_post(p, vs, others))
    for l, fname in INDEX_FILE.items():
        open(os.path.join(OUT, fname), "w", encoding="utf-8").write(render_index(groups, l))
    last = groups[0][0]["date"] if groups else today
    pages = [("/", today)] + [(index_url(l), last) for l in INDEX_FILE] + [
             ("/englischkurs-oerlikon.html", today), ("/englisch-kinder-seebach.html", today),
             ("/privacy.html", today),
             ("/business-english-zuerich.html", today), ("/cambridge-vorbereitung-zuerich.html", today),
             ("/englisch-nachhilfe-zuerich-nord.html", today), ("/englischkurs-opfikon-wallisellen.html", today),
             ("/englischkurs-seebach.html", today), ("/englisch-privatunterricht-zuerich.html", today),
             ("/ielts-vorbereitung-zuerich.html", today), ("/englischkurs-affoltern-schwamendingen.html", today),
             ("/englischkurs-abends-zuerich.html", today), ("/englisch-online-kurs-schweiz.html", today)]
    pages += [(f"/blog/{page_name(p)}", p["date"]) for vs in groups for p in vs]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod></url>" for u, d in pages]
    sm.append("</urlset>")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm) + "\n")
    n = sum(len(v) for v in groups)
    print(f"Built {len(groups)} posts / {n} pages ({len(by_slug) - len(groups)} scheduled for later).")


if __name__ == "__main__":
    main()
