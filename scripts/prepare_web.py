#!/usr/bin/env python3
"""app/index.html  ->  www/  (Capacitor uchun tayyorlash).

Asl fayl o'zgarmaydi. www/ papkasiga quyidagilar bilan chiqadi:
  1. safe-area (status bar / pastki panel) — Android 15+ edge-to-edge uchun moslangan
  2. hls.js — CDN o'rniga ilova ichidan (internet sekin bo'lsa ham pleyer ishlaydi)
"""
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "app" / "index.html"
OUT = ROOT / "www"

html = SRC.read_text(encoding="utf-8")
size_before = len(html)

# 1) Safe-area: Capacitor 8 eski WebView'larda env() o'rniga --safe-area-inset-* beradi.
#    max() ikkalasini ham qamraydi (qiymatlar ikki marta qo'shilmaydi).
n = 0
for side in ("top", "bottom", "left", "right"):
    old = f"env(safe-area-inset-{side},0px)"
    new = f"max(env(safe-area-inset-{side},0px),var(--safe-area-inset-{side},0px))"
    n += html.count(old)
    html = html.replace(old, new)
print(f"[web] safe-area almashtirildi: {n} ta joy")

# 2) hls.js ni lokal nusxaga o'tkazish
OUT.mkdir(exist_ok=True)
hls_src = ROOT / "node_modules" / "hls.js" / "dist" / "hls.min.js"
cdn = 'src="https://cdnjs.cloudflare.com/ajax/libs/hls.js/1.5.17/hls.min.js"'
if hls_src.exists() and cdn in html:
    shutil.copy(hls_src, OUT / "hls.min.js")
    html = html.replace(cdn, 'src="hls.min.js"')
    print("[web] hls.js lokal qilindi")
else:
    print("[web] OGOHLANTIRISH: hls.js lokal qilinmadi, CDN qoladi", file=sys.stderr)

(OUT / "index.html").write_text(html, encoding="utf-8")
print(f"[web] www/index.html tayyor ({size_before} -> {len(html)} bayt)")
