"""Gera o site em docs/ a partir de content.py. Uso: python source/build.py

Cada texto é escrito nos dois idiomas com t(português, inglês). O português fica na
raiz e o inglês em en/. Visual: o das páginas do Omphys.
"""
import json
import re
from html import escape
from pathlib import Path

import content

OUT = Path(__file__).resolve().parent.parent / "docs"
THEME = "try{document.documentElement.dataset.theme=localStorage.getItem('theme')||'auto'}catch(e){}document.documentElement.classList.add('js')"


def build(page, lang):
    pt = lang == "pt"
    t = (lambda p, e: p) if pt else (lambda p, e: e)
    # Endereços relativos: o rascunho abre direto do disco, sem servidor.
    root = "" if pt else "../"
    other = f"en/{page.name}.html" if pt else f"../{page.name}.html"
    here = f"{content.ADDRESS}{'' if pt else 'en/'}{'' if page.name == 'index' else page.name + '.html'}"
    current = lambda name: ' aria-current="page"' if name == page.name else ""
    tabs = "".join(f'<a href="{href}"{current(name)}>{label}</a>' for name, href, label in content.tabs(t))
    image = f'<meta property="og:image" content="{content.ADDRESS}assets/{page.image}">' if page.image else ""
    person = {"@context": "https://schema.org", "@type": "Person", "name": "Jânio Anselmo", "url": content.ADDRESS, "image": f"{content.ADDRESS}assets/janio.webp",
              "jobTitle": t("Engenheiro eletricista", "Electrical engineer"), "sameAs": [url for _, url in content.PEOPLE]}
    data = f'<script type="application/ld+json">{json.dumps(person, ensure_ascii=False)}</script>\n' if page.name == "index" else ""
    return f"""<!doctype html>
<html lang="{'pt-BR' if pt else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<title>{escape(page.title(t))}</title>
<meta name="description" content="{escape(page.description(t))}">
<link rel="canonical" href="{here}">
<link rel="alternate" hreflang="{'en' if pt else 'pt'}" href="{content.ADDRESS}{'en/' if pt else ''}{'' if page.name == 'index' else page.name + '.html'}">
<meta property="og:title" content="{escape(page.title(t))}">
<meta property="og:description" content="{escape(page.description(t))}">
<meta property="og:type" content="website">
<meta property="og:url" content="{here}">{image}
{data}<link rel="icon" href="{root}assets/icon.svg">
<link rel="stylesheet" href="{root}assets/site.css">
<script>{THEME}</script>
<script src="{root}assets/site.js" defer></script>
</head>
<body class="page-{page.name}">
<a class="skip" href="#main">{t('Ir para o conteúdo', 'Skip to content')}</a>
<header class="top"><div class="top-row">
<a class="brand" href="index.html">{content.brand(root)}</a>
<button class="menu" type="button" aria-expanded="false" aria-controls="tabs">Menu</button>
<nav id="tabs" class="tabs" aria-label="{t('Principal', 'Main')}">{tabs}</nav>
<div class="tools">
<a href="{other}" hreflang="{'en' if pt else 'pt-BR'}" lang="{'en' if pt else 'pt-BR'}">{t('English', 'Português')}</a>
<button class="theme" type="button" aria-label="{t('Mudar entre claro e escuro', 'Switch light and dark')}"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg></button>
</div></div></header>
<main id="main" tabindex="-1">
{page.main(t, root)}
</main>
<footer class="foot"><div class="foot-grid">{content.footer(t, root)}</div></footer>
</body>
</html>
"""


for lang, folder in (("pt", OUT), ("en", OUT / "en")):
    folder.mkdir(parents=True, exist_ok=True)
    for page in content.PAGES:
        text = build(page, lang)
        for link in re.findall(r'(?:href|src)="([^"#:]+)"', text):
            target = (folder / link).resolve()
            pages = {(f / f"{p.name}.html").resolve() for f in (OUT, OUT / "en") for p in content.PAGES}
            assert target in pages or target.exists(), f"{lang}/{page.name}: {link} não existe"
        (folder / f"{page.name}.html").write_text(text, encoding="utf-8", newline="\n")
urls = "".join(f"<url><loc>{content.ADDRESS}{folder}{'' if p.name == 'index' else p.name + '.html'}</loc></url>\n" for folder in ("", "en/") for p in content.PAGES)
(OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n', encoding="utf-8", newline="\n")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {content.ADDRESS}sitemap.xml\n", encoding="utf-8", newline="\n")
(OUT / ".nojekyll").touch()
print(f"{2 * len(content.PAGES)} páginas em {OUT}")
