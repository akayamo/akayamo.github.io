# Static site generator for akayamo.github.io. Run from the repo root: python3 _build/build.py
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import UI, AKAYAMO, ASIL, PRIVACY, SUPPORT, TERMS, DONATE, DEV, DATE

LANGS = ["en", "ar", "fr"]
NAMES = {"en": "English", "ar": "العربية", "fr": "Français"}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CSS = """:root{--bg:#f7f5ee;--fg:#18302a;--mut:#5b6b66;--acc:#1f6f5c;--gold:#b8892f;--card:#fff;--bd:#e3dfd2}
@media(prefers-color-scheme:dark){:root{--bg:#0e1d19;--fg:#eaf1ee;--mut:#a3b5ae;--acc:#5fc2a8;--gold:#e0b45a;--card:#152824;--bd:#25403a}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:17px/1.7 system-ui,-apple-system,"Segoe UI",Tahoma,"Noto Sans Arabic",sans-serif}
.wrap{max-width:820px;margin:0 auto;padding:0 18px}main{overflow-wrap:anywhere}
header{border-bottom:1px solid var(--bd)}header .wrap{display:flex;align-items:center;gap:14px;flex-wrap:wrap;padding-top:14px;padding-bottom:12px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:1.1rem;color:var(--fg);text-decoration:none;margin-inline-end:auto}
.brand img{width:34px;height:34px;border-radius:9px}
nav{display:flex;flex-wrap:wrap;gap:2px 16px;flex-basis:100%;min-width:0}nav a{white-space:nowrap;text-decoration:none;font-weight:600;color:var(--acc)}nav a.on{color:var(--fg)}
nav a.give{color:#1d2b33;background:linear-gradient(135deg,#ffffff 0%,#d9dee3 35%,#aeb6bf 60%,#eef1f4 100%);border:1px solid #9aa3ad;border-radius:99px;padding:0 14px;box-shadow:0 1px 4px rgba(0,0,0,.18),inset 0 1px 0 #fff}nav a.give.on{outline:2px solid var(--acc);outline-offset:1px}
.lang{font-size:14px}.lang a{margin-inline-start:10px;color:var(--mut);text-decoration:none}.lang a.on{color:var(--fg);font-weight:700}
a{color:var(--acc)}h1{font-size:2rem;line-height:1.25;margin:1em 0 .3em}h2{font-size:1.2rem;margin:1.6em 0 .3em;color:var(--acc)}
.hero{display:flex;gap:22px;align-items:center;margin:34px 0 10px;flex-wrap:wrap}.hero img{width:112px;height:112px;border-radius:26px;box-shadow:0 6px 24px rgba(0,0,0,.18)}
.hero h1{margin:0}.tag{color:var(--mut);font-size:1.1rem;margin:.3em 0}
.badges span{display:inline-block;border:1px solid var(--gold);color:var(--gold);border-radius:99px;padding:1px 12px;margin:6px 6px 0 0;font-size:14px;font-weight:600}
.grid{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));margin:18px 0}
.card{background:var(--card);border:1px solid var(--bd);border-radius:14px;padding:14px 18px}.card h3{margin:.1em 0 .2em;font-size:1.02rem;color:var(--acc)}.card p{margin:0;font-size:.95rem;color:var(--mut)}
a.card{display:flex;gap:16px;align-items:center;text-decoration:none;color:var(--fg)}a.card img{width:64px;height:64px;border-radius:15px}
.note{background:var(--card);border-inline-start:4px solid var(--gold);border-radius:10px;padding:10px 16px;margin:18px 0}
.btn{display:inline-block;background:linear-gradient(135deg,#f6da8b,#d9a441,#c48e2a);color:#0e3f3a;font-weight:800;text-decoration:none;border-radius:99px;padding:10px 26px}
.meta{color:var(--mut);font-size:14px}ul{padding-inline-start:1.3em}li{margin:.35em 0}
footer{border-top:1px solid var(--bd);margin-top:44px;color:var(--mut);font-size:14px}footer .wrap{padding-top:18px;padding-bottom:36px}footer a{margin-inline-end:14px;display:inline-block;white-space:nowrap}"""

# Default (English) pages send a visitor whose browser prefers Arabic or French to that version, once,
# unless they came from this site or already picked a language.
REDIRECT = """<script>(function(){try{var c=localStorage.getItem('lang');if(c==='en'||document.referrer.indexOf(location.origin)===0)return;
var l=c||(navigator.language||'').slice(0,2);if(l==='ar'||l==='fr')location.replace('%s'.replace('{l}',l));}catch(e){}})();</script>"""

def esc(s): return html.escape(s, quote=True)

def url(section, lang, page=""):
    """section: '' (Akayamo) or 'asil'. page: '' or 'privacy' etc. English has no language segment."""
    parts = [p for p in [section, None if lang == "en" else lang, page] if p]
    return "/" + "/".join(parts) + ("/" if parts else "")

def out(path, text):
    p = os.path.join(ROOT, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(ROOT, path.strip("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f: f.write(text)

def page(lang, section, pg, title, desc, body, brand, icon, nav):
    u = UI[lang]
    langs = "".join(f'<a href="{url(section, l, pg)}" hreflang="{l}" lang="{l}"{" class=on" if l == lang else ""} onclick="try{{localStorage.setItem(\'lang\',\'{l}\')}}catch(e){{}}">{NAMES[l]}</a>' for l in LANGS)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="https://akayamo.github.io{url(section, l, pg)}">' for l in LANGS)
    navh = "".join(f'<a href="{h}" class="{"on " if k == pg else ""}{"give" if k == "donate" else ""}">{esc(t)}</a>' for k, h, t in nav)
    redir = REDIRECT % url(section, "{l}", pg) if lang == "en" else ""
    foot_links = "".join(f'<a href="{h}">{esc(t)}</a>' for k, h, t in nav if k)
    return f"""<!doctype html>
<html lang="{lang}" dir="{u['dir']}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">
<link rel="icon" href="{icon}">{alts}{redir}
<style>{CSS}</style></head><body>
<header><div class="wrap"><a class="brand" href="{url(section, lang)}"><img src="{icon}" alt="">{esc(brand)}</a>
<nav>{navh}</nav><div class="lang">{langs}</div></div></header>
<main class="wrap">{body}</main>
<footer><div class="wrap">{foot_links}<p>© 2026 Akayamo · {esc(u['rights'])} · <a href="{url('', lang)}">Akayamo</a></p></div></footer>
</body></html>
"""

def sections(lst):
    h = ""
    for head, paras in lst:
        if head: h += f"<h2>{esc(head)}</h2>"
        for p in paras: h += p if p.startswith(("<ul>", "<p>")) else f"<p>{p}</p>"
    return h

for lang in LANGS:
    u, a, s = UI[lang], AKAYAMO[lang], ASIL[lang]
    # Akayamo home
    body = (f'<div class="hero"><div><h1>{esc(a["title"])}</h1><p class="tag">{esc(a["tag"])}</p></div></div>'
            f'<p>{esc(a["about"])}</p><h2>{esc(u["apps"])}</h2><div class="grid">'
            f'<a class="card" href="{url("asil", lang)}"><img src="/asil/icon.png" alt=""><div><h3>{esc(s["full"])}</h3><p>{esc(s["tag"])}</p></div></a></div>'
            f'<p>{a["contact"]}</p>')
    out(url("", lang), page(lang, "", "", "Akayamo", a["tag"], body, "Akayamo", "/asil/icon.png", [("", url("", lang), u["home"])]))

    nav = [("", url("asil", lang), s["name"]), ("privacy", url("asil", lang, "privacy"), u["privacy"]),
           ("support", url("asil", lang, "support"), u["support"]), ("terms", url("asil", lang, "terms"), u["terms"]),
           ("donate", url("asil", lang, "donate"), u["donate"])]
    mk = lambda pg, title, desc, body: out(url("asil", lang, pg), page(lang, "asil", pg, title, desc, body, s["name"], "/asil/icon.png", nav))
    # Asil landing
    feats = "".join(f'<div class="card"><h3>{esc(t)}</h3><p>{esc(d)}</p></div>' for t, d in s["features"])
    body = (f'<div class="hero"><img src="/asil/icon.png" alt="{esc(s["name"])}"><div><h1>{esc(s["full"])}</h1><p class="tag">{esc(s["tag"])}</p>'
            f'<div class="badges">' + "".join(f"<span>{esc(b)}</span>" for b in s["badges"]) + '</div></div></div>'
            f'<p>{esc(s["intro"])}</p>'
            f'<h2>{esc(s["feat_h"])}</h2><div class="grid">{feats}</div>'
            f'<h2>{esc(DEV[lang][0])}</h2><p class="note">{esc(DEV[lang][1])} <a href="{url("asil", lang, "support")}">{esc(u["support"])}</a></p>'
            f'<h2>{esc(s["priv_h"])}</h2><p>{esc(s["priv"])} <a href="{url("asil", lang, "privacy")}">{esc(u["privacy"])}</a></p>'
            f'<p class="meta">{esc(u["dev"])}</p>')
    mk("", s["full"], s["tag"], body)
    for pg, data in (("privacy", PRIVACY), ("support", SUPPORT), ("terms", TERMS), ("donate", DONATE)):
        t, lst = data[lang]
        meta = f'<p class="meta">{esc(s["full"])} · {esc(u["updated"])}: {DATE[lang]}</p>' if pg in ("privacy", "terms") else f'<p class="meta">{esc(s["full"])}</p>'
        mk(pg, f'{t} · {s["name"]}', f'{t} · {s["full"]}', f"<h1>{esc(t)}</h1>{meta}{sections(lst)}")

# 404
out("404.html", page("en", "", "", "Page not found · Akayamo", "", '<h1>Page not found</h1><p><a href="/">Akayamo</a> · <a href="/asil/">Asil</a></p>', "Akayamo", "/asil/icon.png", [("", "/", "Home")]))
print("ok")
