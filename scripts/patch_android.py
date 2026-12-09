#!/usr/bin/env python3
"""`npx cap add android` yaratgan loyihani IPTV uchun moslash.

  * http:// oqimlar uchun cleartext trafik ruxsati
  * versionCode / versionName (GitHub run raqamidan)
"""
import json
import os
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ANDROID = ROOT / "android" / "app"

# --- AndroidManifest.xml ---------------------------------------------------
manifest = ANDROID / "src" / "main" / "AndroidManifest.xml"
xml = manifest.read_text(encoding="utf-8")
if "usesCleartextTraffic" not in xml:
    xml = xml.replace("<application", '<application android:usesCleartextTraffic="true"', 1)
    manifest.write_text(xml, encoding="utf-8")
    print("[android] cleartext trafik yoqildi")

# --- versiya ---------------------------------------------------------------
base = json.loads((ROOT / "package.json").read_text())["version"]
run = os.environ.get("GITHUB_RUN_NUMBER", "1")
version_name = f"{base}.{run}"
gradle = ANDROID / "build.gradle"
g = gradle.read_text(encoding="utf-8")
g, c1 = re.subn(r"versionCode\s+\d+", f"versionCode {int(run)}", g)
g, c2 = re.subn(r'versionName\s+"[^"]*"', f'versionName "{version_name}"', g)
gradle.write_text(g, encoding="utf-8")
if not (c1 and c2):
    print("[android] OGOHLANTIRISH: build.gradle'da versiya topilmadi", file=sys.stderr)
print(f"[android] versionName={version_name} versionCode={run}")

# GitHub Actions'ga versiyani uzatish
out = os.environ.get("GITHUB_OUTPUT")
if out:
    with open(out, "a") as f:
        f.write(f"version={version_name}\n")
