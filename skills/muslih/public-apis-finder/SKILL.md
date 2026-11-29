---
name: public-apis-finder
description: Use when the user needs a free or public API for an app or prototype (weather, currency, maps, prayer times, Quran, open data, test data, etc.), from the public-apis list, verified live before recommending.
---

# Public APIs finder

Source: github.com/public-apis/public-apis (MIT) — community list of ~1,400+ free APIs in 50+ categories. Branch `master`.
Raw list: `https://raw.githubusercontent.com/public-apis/public-apis/master/README.md`

## Workflow
1. Clarify the need in one line if unclear: data type, region (Saudi/Arabic?), free tier vs paid OK, client-side (needs CORS) or server-side.
2. WebFetch the raw README and pull rows from the matching category. Row format: `| [Name](docs-url) | Description | Auth | HTTPS | CORS |`.
   - Auth: `No`, `apiKey`, `OAuth`, `X-Mashape-Key`, `User-Agent`.
   - CORS: `Yes` = callable from browser JS; `No/Unknown` = call from backend (Laravel/Node/edge function).
3. Shortlist 3–5. Prefer: HTTPS = Yes, no auth or simple apiKey, active docs.
4. **Verify each before recommending** (the list has many dead/changed entries): WebFetch the docs URL; confirm it loads, has a free tier, current endpoints, rate limits, terms (commercial use allowed?). Drop dead ones and say so.
5. Deliver: comparison (name, what it gives, auth, free limits, CORS, link) + a minimal working call for the user's stack.

## Categories
Animals, Anime, Anti-Malware, Art & Design, Authentication & Authorization, Blockchain, Books, Business, Calendar, Cloud Storage & File Sharing, Continuous Integration, Cryptocurrency, Currency Exchange, Data Validation, Development, Dictionaries, Documents & Productivity, Email, Entertainment, Environment, Events, Finance, Food & Drink, Games & Comics, Geocoding, Government, Health, Jobs, Machine Learning, Music, News, Open Data, Open Source Projects, Patent, Personality, Phone, Photography, Programming, Science & Math, Security, Shopping, Social, Sports & Fitness, Test Data, Text Analysis, Tracking, Transportation, URL Shorteners, Vehicle, Video, Weather. (Top section "APILayer Suite" is sponsored — treat as commercial.)

## Saudi / Arabic-relevant entries (verify before use)
- Open Government, Saudi Arabia — data.gov.sa (open data)
- Kite — Saudi property listings & neighborhood prices (apiKey)
- Quran Cloud (alquran.cloud), Quran-api (fawazahmed0, 400+ translations), Quran (quran.api-docs.io), Bayan (Arabic hadith/tafsir)
- SalahTable — prayer times (also consider Aladhan API, not in list)
- Fulusly — exchange rates, English & Arabic
- Sahifa — HTML/URL to PDF with Arabic RTL support (apiKey)
- DescriptorAPI — card statement lines to merchant data, Arabic script

## Example calls
```js
// browser (CORS: Yes)
const r = await fetch('https://api.alquran.cloud/v1/ayah/2:255/ar'); const j = await r.json();
```
```php
// Laravel (server-side, keep keys in .env)
$res = Http::timeout(10)->retry(2, 500)->get('https://api.example.com/v1/rates', ['base' => 'SAR', 'apikey' => config('services.example.key')]);
$data = $res->throw()->json();
```

## Rules
- Never put API keys in front-end code or chat; use env vars / server proxy. User creates keys himself.
- Add caching (e.g. Laravel `Cache::remember`) to respect rate limits.
- For production/commercial products (Al-Riyada products, client apps) check terms and prefer official or paid-reliable sources over hobby APIs; have a fallback.
- Report honestly when a listed API is down or changed.
