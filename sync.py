#!/usr/bin/env python3
"""Regenerate AURORA share-preview pages from products.json.
Usage: python3 sync.py [products.json]  (then git add/commit/push)
Each p/{id}.html carries OG/Twitter tags (photo+name, NO price) for
WhatsApp/Facebook crawlers and instantly redirects humans to the shop."""
import json, html, os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
DESC = "AURORA — টাঙ্গাইল তাঁতের জামদানি থ্রি-পিস"
SHOP = "https://aurora600.rf.gd"
PAGES = "https://abak600.github.io/aurora-share"
def page(title, desc, img, url, dest):
    e = html.escape
    return f"""<!DOCTYPE html>
<html lang="bn"><head><meta charset="utf-8">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AURORA">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(url)}">
<meta property="og:image" content="{e(img)}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{e(img)}">
<meta http-equiv="refresh" content="0;url={e(dest)}">
<script>location.replace({json.dumps(dest)});</script>
</head><body><a href="{e(dest)}">{e(title)} — AURORA</a></body></html>
"""
def weserv(path):
    return f"https://images.weserv.nl/?url=aurora600.rf.gd/{path}&w=1200&output=jpg"
def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "products.json")
    products = json.load(open(src, encoding="utf-8"))
    os.makedirs(os.path.join(ROOT, "p"), exist_ok=True)
    for p in products:
        dest = f"{SHOP}/p/{p['id']}"
        out = page(p["name"], DESC, weserv(p["image"].lstrip("/")),
                   f"{PAGES}/p/{p['id']}.html", dest)
        open(os.path.join(ROOT, "p", f"{p['id']}.html"), "w", encoding="utf-8").write(out)
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(
        page("AURORA — টাঙ্গাইল তাঁতের জামদানি থ্রি-পিস", DESC,
             weserv("img/hero1.jpg"), PAGES + "/", SHOP + "/"))
    open(os.path.join(ROOT, ".nojekyll"), "w").write("")
    print(f"generated {len(products)} product pages + index.html")
if __name__ == "__main__":
    main()
