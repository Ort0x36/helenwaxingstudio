"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de helenwaxing-dublin/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://helenwaxingstudio.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Logo redesenhado em vetor a partir do bordado do uniforme e da parede do estúdio (fotos do Fresha e reels):
# silhueta em linha contínua (rosa-coral), "Helen" cursiva monolinha (cacau), galho de folhas (rosa-coral),
# "waxing studio" em Host Grotesk convertida em curvas. Caminhos em logo.json (gerados no estudo da marca).
L = json.loads((HERE / "logo.json").read_text(encoding="utf-8"))
CORAL, CACAU, PO, VINHO = "#DE7C8A", "#321C14", "#F6E7DF", "#921C4A"


def logo(txt=CACAU, sil=CORAL, ws=None, cls="logo", extra=""):
    ws = ws or txt
    return (f'<svg class="{cls}" viewBox="14 8 316 140" role="img" aria-label="Helen Waxing Studio"{extra}>'
            f'<path class="lg-sil" d="{L["SIL"]}" fill="none" style="stroke:{sil}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path class="lg-hel" d="{L["HEL"]}" fill="none" style="stroke:{txt}" stroke-width="2.9" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path class="lg-leaf" d="{L["LEAF"]}" fill="none" style="stroke:{sil}" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path class="lg-ws" d="{L["W"]}" style="fill:{ws}"/></svg>')


# Selo: a silhueta e o galho dentro de um círculo rosa-pó (favicon, perfil, canto dos posts).
SELO_IN = (f'<circle cx="60" cy="60" r="57" fill="{PO}" stroke="{CORAL}" stroke-width="3"/>'
           f'<g transform="translate(12 14) scale(.74)"><path d="{L["SIL"]}" fill="none" stroke="{VINHO}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></g>'
           f'<g transform="translate(-106 16) scale(.64)"><path d="{L["LEAF"]}" fill="none" stroke="{CORAL}" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></g>')
MARCA = f'<svg viewBox="0 0 120 120" aria-hidden="true">{SELO_IN}</svg>'

I = {
 "MARCA": MARCA,
 "LOGO": logo(),
 "LOGO_INTRO": logo(cls="logo-in"),
 "LOGO_CLARO": logo(txt="#FFFFFF", sil="#F2A9B4", cls="logo"),
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "CAL": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 "SETA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">{SELO_IN}</svg>', encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(logo().replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
