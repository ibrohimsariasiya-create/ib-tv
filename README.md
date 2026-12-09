# 📺 IBROHIM IPTV — Android APK (GitHub Actions)

`app/index.html` — ilovaning o‘zi. GitHub Actions uni Capacitor bilan Android APK'ga o‘raydi.

## Birinchi marta ishga tushirish

1. GitHub'da yangi repo oching (Private bo‘lsa ham bo‘ladi).
2. Shu papkadagi **hamma fayllarni** (`.github` papkasi bilan) repoga yuklang.
3. **Settings → Actions → General → Workflow permissions** → `Read and write permissions` ni tanlang → Save.
4. `main` branch'ga push qiling (yoki **Actions → Build Android APK → Run workflow**).
5. ~5–8 daqiqadan keyin APK tayyor.

## APK'ni olish

- **Telefondan oson yo‘li:** repo bosh sahifasi → o‘ng tomonda **Releases → 🧪 Oxirgi test build** → `IBROHIM-TV-debug.apk` ni bosing.
- **Artifacts:** Actions → oxirgi run → pastda `IBROHIM-TV-v…` (zip ichida APK).

Telefonda APK'ni ochganda "Noma’lum manbalardan o‘rnatish"ga ruxsat bering.

## Ilovani yangilash

`app/index.html` ni yangi versiya bilan almashtiring va commit qiling — build o‘zi ishga tushadi.
Versiya: `package.json` dagi `version` + run raqami (masalan `1.0.12`).

## Nima avtomatik qilinadi

| Qadam | Tavsif |
|---|---|
| `scripts/prepare_web.py` | `app/index.html` → `www/`. Safe-area (status bar) tuzatiladi, `hls.js` ilova ichiga olinadi |
| `cap add android` | Android loyiha yaratiladi (repoda saqlanmaydi) |
| `capacitor-assets` | Ikonka va splash `assets/` dan yasaladi |
| `scripts/patch_android.py` | `http://` oqimlar uchun cleartext ruxsat, versiya raqami |
| Gradle | `assembleDebug` → APK |

Ilova ishlatadigan native qismlar: **CapacitorHttp** (CORS proksisiz yuklash), **App** (Orqaga tugmasi), **KeepAwake** (video paytida ekran o‘chmasligi).

## (Ixtiyoriy) Imzolangan release APK

Repo **Settings → Secrets and variables → Actions** ga qo‘shing:

| Secret | Qiymat |
|---|---|
| `KEYSTORE_BASE64` | `base64 -w0 my.jks` natijasi |
| `KEYSTORE_PASSWORD` | keystore paroli |
| `KEY_ALIAS` | kalit alias'i |
| `KEY_PASSWORD` | kalit paroli |

Kalit yaratish: `keytool -genkeypair -v -keystore my.jks -alias ibrohim -keyalg RSA -keysize 2048 -validity 10000`

Secrets bo‘lsa, `IBROHIM-TV-release.apk` ham chiqadi. `v1.0.0` kabi teg push qilsangiz — alohida Release yaratiladi.

## Muammo bo‘lsa

- **Actions ichida qizil ❌:** o‘sha qadamni oching, xatoni menga yuboring.
- **Eski telefonlarda tepada status bar ustiga chiqib ketsa:** Android System WebView'ni Play Market'dan yangilang.
- **Ba’zi kanal ochilmasa:** serverning o‘zi bloklagan bo‘lishi mumkin (ilovada "Proksi" rejimini sinab ko‘ring).
