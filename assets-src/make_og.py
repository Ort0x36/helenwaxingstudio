"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py"""
import json, pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
L = json.loads((HERE / "logo.json").read_text(encoding="utf-8"))
LOGO = (f'<svg viewBox="14 8 316 140" style="width:520px;height:auto"><path d="{L["SIL"]}" fill="none" stroke="#DE7C8A" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="{L["HEL"]}" fill="none" stroke="#321C14" stroke-width="2.9" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="{L["LEAF"]}" fill="none" stroke="#DE7C8A" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/><path d="{L["W"]}" fill="#321C14"/></svg>')
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poltawski+Nowy:ital,wght@0,600;1,600&family=Host+Grotesk:wght@500;600&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}} body{{width:1200px;height:630px;overflow:hidden;background:#F6E7DF;font-family:"Host Grotesk";color:#321C14;position:relative}}
.esq{{position:absolute;left:64px;top:56px;width:620px}}
h1{{font:600 50px/1.08 "Poltawski Nowy";margin:26px 0 0}} h1 em{{color:#921C4A}}
.selos{{display:flex;gap:12px;margin-top:30px;flex-wrap:wrap}}
.selos span{{background:#fff;border:2px solid #E6CFC5;border-radius:999px;padding:12px 20px;font:600 22px/1 "Host Grotesk"}}
.selos b{{color:#921C4A}}
.arco{{position:absolute;right:70px;top:46px;width:380px;height:540px;border-radius:999px 999px 30px 30px;overflow:hidden;border:8px solid #fff;background:#EFD9CF}}
.arco img{{width:100%;height:100%;object-fit:cover;object-position:50% 18%}}
.cal{{position:absolute;right:250px;bottom:26px;background:#FBEAF3;border-left:7px solid #D2477A;border-radius:14px;padding:14px 18px;width:300px}}
.cal small{{display:block;font-size:17px;color:#5B4238}} .cal strong{{display:block;font-size:21px;color:#6B1A55}}
</style></head><body>
<div class="esq">{LOGO}<h1>Brazilian waxing<br>on <em>Dame Street,</em> Dublin 2</h1>
<div class="selos"><span><b>5.0</b> · 560 reviews on Fresha</span><span>For her and for him</span></div></div>
<div class="arco"><img src="{IMG}/helen.jpg"></div>
<div class="cal"><small>Plan your next wax</small><strong>Brazilian Wax at Helen Waxing</strong></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
