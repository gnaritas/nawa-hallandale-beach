# DEPLOY — nawa-hallandale-beach (NAWA, Hallandale Beach FL)

Built 2026-11-28 (t_eb8c0401). 9-page facts-only site per card; no invented facts — hours/phone/prices omitted ("Not yet published").

## Live
- Preview: https://nawa-hallandale-beach-demo.up.railway.app (noindex on every page incl. 404/thanks + X-Robots-Tag)
- Railway: project 5be9a2cb-4597-48ed-9368-e8fb587aa71b ("honeyspell-cafe" dead-shell co-host, account project cap), service b4d66eec-c32d-4dfd-bd1d-3466f6d69725 "nawa-hallandale-beach", env production f96cf84f-dc58-422f-af76-fa6d5e9e79e1, deploys 3bab1e3c (final) ← b7ac6137 (first)
- GH: github.com/gnaritas/nawa-hallandale-beach (public, no secrets)
- BREVO_API_KEY set on service (v3 line-1 token, live-validated GET /v3/account 200 before set)

## Verified gates (all 2026-11-28, on live host)
- _verify.py ALL GATES PASS (per-page identity_clean, noindex, canonical/og:url == live host, sitemap-vs-origin)
- Curl walk: 17×200 (9 pages + style.css 200B, og.png 200 84,649B, favicon.svg, robots.txt, sitemap.xml, healthz, /open?t= 200 image/gif 43B, pixel.gif) + /nope.html 404 custom page
- Form relay: POST /contact 303 → /thanks 200; service logs MAILSENT 201 twice (Brevo accepted, Message-IDs logged)
- Pixel token: OPEN line logs real `t` value — fixed clone-lineage bug (raw node http has no req.query; siblings log "OPEN none"). Fix commit in server.js (u.searchParams). Sibling repair owed — flagged on card.
- Render sweep: 18 full-page shots (9 pages × 1280px/390px, Chrome headless executable_path, system Chrome channel); overflow_px 0 on every shot (scrollWidth==clientWidth gate in sweep-results.json); vision battery (og.png + desktop montage + 3 mobile montages native-390 + home zoom) → no defects; map-embed gray boxes = known capture artifact (excluded per skill).
- Email token otoromiamib@gmail.com exact on-site ×10 (vision OCR transposition noted, grep-verified against card canonical).

## Facts discipline
Name/concept/room/kitchen/beverage/press: CRE-Sources, Traded VC + Traded blog, Hoodline, The Miami Guide. Operator/email: self-published on otoromiami.com (sister tie, 4 press sources). Hours/phone/prices omitted everywhere.
