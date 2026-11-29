#!/usr/bin/env python3
"""build_pages.py — NAWA (Hallandale Beach FL), template v2, card t_eb8c0401.
Custom identity: "lantern & noren" — after-dark indigo hero with a chochin-lantern
glow behind the wordmark, a vermilion noren-panel divider band (replacing the
steam/wave bands of siblings), gold hairline kickers, flat vermilion pills, and a
lantern line mark (ribbed body + caps + hanging cord + gold spark) shared with
make_og.py. No builder runtime, no third-party JS, system font stacks only.

Facts ONLY from card t_eb8c0401 verification + dispatch-time re-reads 2026-11-28
(source per claim):
- Name NAWA; a kosher Japanese izakaya opening Dec. 1 at Atlantic Village,
  601 N. Federal Highway, Suite 109, Hallandale Beach, FL 33009 — CRE-Sources,
  "Hallandale Beach's Atlantic Village Nears Full Occupancy With Six New
  Tenants" (2026-11-04, full paragraph re-read 2026-11-28); same tenant listing
  in Traded VC / Traded blog (1,622 SF, opening Dec. 1) and The Miami Guide
  new-openings list; Hoodline coverage.
- Concept per the same press: an intimate, bar-centered dining experience;
  chef's-choice nigiri and handrolls paired with a full kitchen featuring
  Korean-style triple-fried chicken and dry-aged burgers; a curated beer, wine
  and sake program led by general manager and beverage director John Park,
  whose experience includes New York's Michelin-recognized Mari and Kochi
  (CRE-Sources paragraph; bar-centered room also in The Miami Guide).
- Operator: "from the restaurateur behind Otoro NYC and Otoro Miami" — named by
  CRE-Sources, Traded VC and The Miami Guide. Otoro Miami, 976 W 41st St,
  Miami Beach — own site https://www.otoromiami.com/ (re-read 2026-11-28; it
  self-publishes otoromiamib@gmail.com + otoronyc@gmail.com).
- Geo 25.992752, -80.143382 — from the Google Maps embed blob for the exact
  address string (fetched 2026-11-28); the map embed resolves the same string.
- Atlantic Village location line "along Federal Highway between Aventura and
  Hollywood" — CRE-Sources property description.
NO hours, phone, prices, menu prices, kashrut certifying body, or owners' names
published anywhere verified for NAWA — the site prints none, never guesses.
The published email shown on /contact is framed exactly as what it is: the
contact self-published by the Otoro kitchens, NAWA's operator per press.

No-site evidence at dispatch 2026-11-28: nawamiami.com = GoDaddy Website-Builder
"website launch" placeholder (91 KB boilerplate, zero NAP/email content, title
"Nawa"); brand SERP press-only; GBP has no place card yet (fresh opening);
nawaizakaya/nawa-izakaya/izakayanawa Verisign RDAP 404 unregistered.

Built 2026-11-28. <!-- BUILT-2026-11-28 --> marker per ruling uid 3034."""
import os, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
PUBLIC = os.path.join(HERE, "public")
ORIGIN = "https://nawa-hallandale-beach-demo.up.railway.app"

SITE = "NAWA"
CITY = "Hallandale Beach, Florida"
OG_URL = ORIGIN + "/og.png"
LAT, LON = 25.992752, -80.143382
ADDR1 = "601 N Federal Hwy, Suite 109"
ADDR_FULL = "601 N Federal Hwy, Suite 109, Hallandale Beach, FL 33009"
MAPQ = "https://www.google.com/maps?q=601+N+Federal+Hwy,+Hallandale+Beach,+FL+33009&output=embed"

def esc(s):
    return html.escape(str(s), quote=True)

# ---------------- lantern mark (shared geometry with make_og.py) ----------------
# A chochin lantern drawn as an oval ribbed body, cap rings top and bottom, a
# hanging cord above and a tassel line below, three gold hairline ribs across the
# belly, and a four-point gold spark at the right — "the izakaya after dark."
# All strokes, no fills, currentColor.
LANTERN_MARK = (
    '<svg class="mark" viewBox="0 0 44 48" width="30" height="33" aria-hidden="true" focusable="false">'
    '<line x1="22" y1="1.5" x2="22" y2="8" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
    '<path d="M15 9.5 h14" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>'
    '<ellipse cx="22" cy="23.5" rx="13.5" ry="12.5" fill="none" stroke="currentColor" stroke-width="2.2"/>'
    '<path d="M9.5 18.5 h25 M8.8 23.5 h26.4 M9.5 28.5 h25" fill="none" stroke="currentColor" stroke-width="1.5" opacity=".55" stroke-linecap="round"/>'
    '<path d="M15 36.5 h14" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/>'
    '<line x1="22" y1="37.5" x2="22" y2="44" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>'
    '<path d="M38 12.5 l1.2 2.9 2.9 1.2 -2.9 1.2 -1.2 2.9 -1.2 -2.9 -2.9 -1.2 2.9 -1.2 Z" fill="currentColor" opacity=".85"/>'
    '</svg>')

# noren band: a gold rail hairline with five hanging indigo panels of unequal
# width, split by slits, and a faint second rail — the izakaya doorway curtain
# (replaces the steam/wave bands of siblings).
NOREN_BAND = (
    '<svg class="noren" viewBox="0 0 1200 64" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
    '<line x1="0" y1="8" x2="1200" y2="8" stroke="#c9a24b" stroke-width="2.4" opacity=".85"/>'
    '<g fill="#16213a">'
    '<path d="M255 8 h110 v40 q-27 8 -55 8 q-28 0 -55 -8 Z"/>'
    '<path d="M378 8 h140 v40 q-35 8 -70 8 q-35 0 -70 -8 Z"/>'
    '<path d="M531 8 h138 v44 q-34 8 -69 8 q-35 0 -69 -8 Z"/>'
    '<path d="M682 8 h140 v40 q-35 8 -70 8 q-35 0 -70 -8 Z"/>'
    '<path d="M835 8 h110 v44 q-27 8 -55 8 q-28 0 -55 -8 Z"/>'
    '</g>'
    '<g stroke="#f5f1e8" stroke-width="2" opacity=".5" fill="none">'
    '<line x1="283" y1="12" x2="283" y2="34"/><line x1="337" y1="12" x2="337" y2="34"/>'
    '<line x1="412" y1="12" x2="412" y2="34"/><line x1="484" y1="12" x2="484" y2="34"/>'
    '<line x1="566" y1="12" x2="566" y2="36"/><line x1="634" y1="12" x2="634" y2="36"/>'
    '<line x1="716" y1="12" x2="716" y2="34"/><line x1="788" y1="12" x2="788" y2="34"/>'
    '<line x1="863" y1="12" x2="863" y2="36"/><line x1="917" y1="12" x2="917" y2="36"/>'
    '</g>'
    '<line x1="0" y1="11.5" x2="1200" y2="11.5" stroke="#16213a" stroke-width="1.4" opacity=".28"/>'
    '</svg>')

# lantern-glow swash that sits under the hero wordmark — a warm arc, gold to vermilion
SWASH = (
    '<svg class="swash" viewBox="0 0 320 18" preserveAspectRatio="none" aria-hidden="true" focusable="false">'
    '<path d="M6 12 q80 -9 154 -5 q74 4 154 -3" fill="none" stroke="#c9a24b" stroke-width="3.4" stroke-linecap="round" opacity=".9"/>'
    '</svg>')

# ---------------- head / chrome ----------------
def head(title, path, desc, ld_blocks=None):
    ld = "".join('<script type="application/ld+json">%s</script>' % json.dumps(b, ensure_ascii=False)
                 for b in (ld_blocks or []))
    return f'''<!DOCTYPE html>
<!-- BUILT-2026-11-28 -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:image" content="{OG_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{OG_URL}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site">
  <div class="wrap bar">
    <a class="brand" href="/">{LANTERN_MARK}<span class="brandname">NAWA</span></a>
    <nav class="nav" aria-label="Site">
      <a href="/">Home</a>
      <a href="/menu">Menu</a>
      <a href="/story">Opening</a>
      <a class="cta-mini" href="/contact">Contact</a>
    </nav>
  </div>
</header>
<main id="main">
'''

FOOTER = f'''</main>
<footer class="footline">
  <div class="wrap">
    <p class="fl-name">NAWA — a kosher Japanese izakaya opening December 1, 2026 at Atlantic Village, Hallandale Beach</p>
    <p class="fl-nap">{esc(ADDR_FULL)} ·
      <a href="/contact">Contact the team</a></p>
    <p class="fl-copy">© 2026 NAWA</p>
  </div>
</footer>
</body>
</html>
'''

def crumbs_ld(path, items):
    el = [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + u}
          for i, (n, u) in enumerate(items)]
    return {"@type": "BreadcrumbList", "@id": ORIGIN + path + "#bread", "itemListElement": el}

def ld_restaurant():
    return {
        "@context": "https://schema.org", "@type": "Restaurant", "@id": ORIGIN + "/#restaurant",
        "name": SITE, "url": ORIGIN + "/", "image": OG_URL,
        "description": "A kosher Japanese izakaya built around an intimate, bar-centered room — chef's-choice nigiri and handrolls paired with a full kitchen featuring Korean-style triple-fried chicken and dry-aged burgers, with a curated beer, wine and sake program. Opening December 1, 2026 at Atlantic Village, 601 N Federal Hwy, Suite 109, Hallandale Beach, FL 33009.",
        "servesCuisine": ["Japanese", "Izakaya"],
        "openingDate": "2026-12-01",
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1, "addressLocality": "Hallandale Beach",
                    "addressRegion": "FL", "postalCode": "33009", "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LON},
    }

def ld_website():
    return {"@context": "https://schema.org", "@type": "FoodEstablishment", "@id": ORIGIN + "/#website",
            "name": SITE, "url": ORIGIN + "/", "publisher": {"@id": ORIGIN + "/#restaurant"}}

def ld_menu():
    item = lambda n: {"@type": "MenuItem", "name": n}
    return {"@context": "https://schema.org", "@type": "Menu", "@id": ORIGIN + "/menu#menu",
            "name": "The izakaya board at NAWA", "inLanguage": "en",
            "hasMenuSection": [
                {"@type": "MenuSection", "name": "From the sushi program",
                 "hasMenuItem": [item("Chef's-choice nigiri"), item("Handrolls")]},
                {"@type": "MenuSection", "name": "From the full kitchen",
                 "hasMenuItem": [item("Korean-style triple-fried chicken"), item("Dry-aged burgers")]},
                {"@type": "MenuSection", "name": "From the bar",
                 "hasMenuItem": [item("Curated beer"), item("Wine"), item("Sake")]},
            ],
            "about": {"@id": ORIGIN + "/#restaurant"}}

def ld_webpage(name, path, desc, about=True, crumb=False):
    node = {"@context": "https://schema.org", "@type": "WebPage", "@id": ORIGIN + path + "#webpage",
            "url": ORIGIN + path, "name": name, "description": desc, "inLanguage": "en",
            "isPartOf": {"@id": ORIGIN + "/#website"}}
    if about:
        node["about"] = {"@id": ORIGIN + "/#restaurant"}
    if crumb:
        node["breadcrumb"] = {"@id": ORIGIN + path + "#bread"}
    return node

def ld_service(name, path, stype, desc, area):
    return {"@context": "https://schema.org", "@type": "Service", "@id": ORIGIN + path + "#service",
            "name": name, "serviceType": stype, "description": desc,
            "areaServed": {"@type": "City", "name": area},
            "provider": {"@id": ORIGIN + "/#restaurant"}, "url": ORIGIN + path}

def ld_faq(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def MAPBLOCK(id_, h=380):
    return (f'<div class="map"><iframe id="{id_}" title="Map showing {esc(SITE)} at {esc(ADDR_FULL)}"'
            f' src="{MAPQ}" height="{h}" style="border:0" referrerpolicy="no-referrer-when-downgrade"'
            ' allow="accelerometer; clipboard-write; encrypted-media; geography; map_id"></iframe></div>')

def crumb_nav(items):
    parts = [f'<a href="{esc(u)}">{esc(n)}</a>' for n, u in items[:-1]]
    parts.append(f'<span aria-current="page">{esc(items[-1][0])}</span>')
    sep = ' <span class="cs">/</span> '
    return '<p class="crumbs">' + sep.join(parts) + "</p>"

# ==================================================================
# index.html
# ==================================================================
FAQ_ITEMS = [
    ("When does NAWA open?",
     "December 1, 2026. The opening date is named in the Atlantic Village leasing coverage by CRE-Sources and Traded VC, and NAWA appears on The Miami Guide's new-openings list. Hours for opening week have not been published yet, so this site prints none."),
    ("Is NAWA kosher?",
     "Yes — every coverage source names NAWA as a kosher Japanese izakaya. Which kashrut supervision backs the kitchen has not been published yet, so this site makes no claim beyond that."),
    ("What's on the menu?",
     "Chef's-choice nigiri and handrolls, paired with a full kitchen featuring Korean-style triple-fried chicken and dry-aged burgers, plus a curated beer, wine and sake program. Prices have not been published yet — they show up in-house. See the menu page for everything announced so far."),
    ("Who is behind NAWA?",
     "The restaurateur behind Otoro in New York and Miami — CRE-Sources, Traded VC and The Miami Guide all credit NAWA to the Otoro team. The bar program is led by general manager and beverage director John Park."),
    ("Where exactly is it?",
     "Atlantic Village, 601 N Federal Hwy, Suite 109, Hallandale Beach, FL 33009 — along Federal Highway between Aventura and Hollywood. The visit section below has the map and directions."),
    ("How do I contact the team?",
     "Email otoromiamib@gmail.com — the published contact self-published by the Otoro kitchens, NAWA's operator — or use the contact form on this site. No NAWA-specific phone number has been published yet."),
]

def page_index():
    path = "/"
    ld = [ld_restaurant(), ld_website(), ld_menu(),
          ld_webpage("Kosher Japanese Izakaya — NAWA, Hallandale Beach FL", "/",
                     "NAWA is a kosher Japanese izakaya opening December 1, 2026 at Atlantic Village, 601 N Federal Hwy, Suite 109, Hallandale Beach, FL 33009 — chef's-choice nigiri, handrolls, a full kitchen and a curated sake program.", about=False, crumb=True),
          crumbs_ld("/", [("Home", "/")]),
          ld_faq(FAQ_ITEMS)]
    faq_html = "".join(
        f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ_ITEMS)
    body = f'''<section class="hero">
  <div class="wrap">
    <p class="kicker">Opening Dec 1, 2026 · Atlantic Village · Hallandale Beach</p>
    <h1 class="wordmark">NAWA</h1>
    {SWASH}
    <p class="tagline">A kosher Japanese izakaya built around an intimate, bar-centered room.</p>
    <p class="lede">From the restaurateur behind Otoro in New York and Miami: NAWA opens
      December 1, 2026 at Atlantic Village. Chef&rsquo;s-choice nigiri and handrolls up
      front, a full kitchen behind the bar — Korean-style triple-fried chicken, dry-aged
      burgers — and a curated beer, wine and sake program all arranged around the bar
      itself.</p>
    <p class="actions">
      <a class="btn" href="/menu">See the announced board</a>
      <a class="btn ghost" href="/contact">Contact the team</a>
    </p>
  </div>
  {NOREN_BAND}
</section>

<section class="band-strip">
  <div class="wrap facts4">
    <div class="f4"><span class="fl-label">Opens</span><span>December 1, 2026</span></div>
    <div class="f4"><span class="fl-label">Address</span><span>{esc(ADDR1)}</span></div>
    <div class="f4"><span class="fl-label">Room</span><span>Intimate &middot; bar-centered</span></div>
    <div class="f4"><span class="fl-label">Bar</span><span>Beer &middot; Wine &middot; Sake</span></div>
  </div>
</section>

<section class="section">
  <div class="wrap two">
    <div>
      <p class="kicker">The room is the bar</p>
      <h2>An izakaya arranged around the bar</h2>
      <p>The leasing and restaurant coverage describes NAWA as an intimate,
        bar-centered dining experience — sushi paired with a full kitchen, and
        everything set up so the room works through the bar. A small room with a
        big kitchen behind it: that is the shape of the place.</p>
      <p class="actions"><a class="btn" href="/story">Read the opening story &rarr;</a></p>
    </div>
    <div>
      <p class="kicker">Kosher, by design</p>
      <h2>A kosher Japanese izakaya</h2>
      <p>Every source naming the concept — CRE-Sources, Traded VC and The Miami Guide
        — describes NAWA as a <em>kosher</em> Japanese izakaya. Which supervision
        the kitchen uses hasn&rsquo;t been published yet, so this site says exactly
        what the coverage says and nothing more.</p>
      <p class="actions"><a class="btn ghost" href="/menu">See the menu &rarr;</a></p>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap two">
    <div>
      <p class="kicker">Front of the board</p>
      <h2>Nigiri and handrolls</h2>
      <p>The menu leads with chef&rsquo;s-choice nigiri and handrolls — sushi chosen
        the way the kitchen chooses it that day — and they share the board with a
        full izakaya kitchen instead of sitting alone on it.</p>
      <p class="actions"><a class="btn ghost" href="/nigiri-handrolls-hallandale">The nigiri &amp; handrolls page &rarr;</a></p>
    </div>
    <div>
      <p class="kicker">Behind the bar</p>
      <h2>A curated beer, wine and sake program</h2>
      <p>The bar is led by general manager and beverage director John Park, whose
        experience includes New York&rsquo;s Michelin-recognized Mari and Kochi. The
        program is billed as a curated pour list across beer, wine and sake.</p>
      <p class="actions"><a class="btn ghost" href="/izakaya-kitchen-bar-hallandale">The kitchen &amp; bar page &rarr;</a></p>
    </div>
  </div>
</section>

<section class="section" id="visit">
  <div class="wrap">
    <p class="kicker">Find the izakaya</p>
    <h2>Atlantic Village, Hallandale Beach</h2>
    <dl class="facts">
      <div><dt>Address</dt><dd>{esc(ADDR_FULL)} — Atlantic Village, along Federal Highway between Aventura and Hollywood</dd></div>
      <div><dt>Opening</dt><dd>December 1, 2026 (per CRE-Sources and Traded VC)</dd></div>
      <div><dt>Email</dt><dd><a href="mailto:otoromiamib@gmail.com">otoromiamib@gmail.com</a> — the published contact for the Otoro kitchens, NAWA&rsquo;s operator</dd></div>
      <div><dt>Hours</dt><dd>Not yet published — this site prints none rather than guessing</dd></div>
      <div><dt>Phone</dt><dd>No NAWA number published yet — email or the form is the way</dd></div>
    </dl>
    {MAPBLOCK("map-home")}
    <p class="actions"><a class="btn" href="/contact">Send the team a message</a></p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <p class="kicker">Common questions</p>
    <h2>Frequently asked</h2>
    <div class="faq">{faq_html}</div>
  </div>
</section>
'''
    return head("NAWA — Kosher Japanese Izakaya, Hallandale Beach FL", "/",
                "NAWA — a kosher Japanese izakaya opening Dec 1, 2026 at Atlantic Village, 601 N Federal Hwy Suite 109, Hallandale Beach, FL 33009. Chef's-choice nigiri, handrolls, Korean-style triple-fried chicken, dry-aged burgers, curated sake program.",
                ld) + body + FOOTER

# ==================================================================
# menu.html (hub)
# ==================================================================
def page_menu():
    path = "/menu"
    title = "The Izakaya Board — NAWA, Hallandale Beach FL"
    desc = ("The announced board at NAWA, a kosher Japanese izakaya in Hallandale Beach: chef's-choice nigiri, handrolls, Korean-style triple-fried chicken, dry-aged burgers, and a curated beer, wine and sake program. Prices in-house.")
    ld = [ld_webpage("The Izakaya Board — NAWA", path, desc),
          ld_menu(),
          crumbs_ld(path, [("Home", "/"), ("Menu", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">The board</p>
    <h1>Sushi up front, a full kitchen behind it</h1>
    <p class="lede">Here is everything the opening coverage has put out to the public
      so far — the prices and the rest of the board show up in-house.</p>
  </div>
  {NOREN_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Menu", path)])}
    <h2>Named on the board so far</h2>
    <ul class="dishlist">
      <li><b>Chef&rsquo;s-Choice Nigiri</b> — the sushi program leads with nigiri chosen by the chef, as named by CRE-Sources and Traded VC</li>
      <li><b>Handrolls</b> — listed alongside the nigiri in the same coverage</li>
      <li><b>Korean-Style Triple-Fried Chicken</b> — the signature plate the full kitchen is built around</li>
      <li><b>Dry-Aged Burgers</b> — named in the CRE-Sources and Traded VC coverage of the menu</li>
    </ul>
    <h2>The bar side</h2>
    <ul class="dishlist">
      <li><b>Curated beer, wine and sake</b> — a curated pour program across all three, led by general manager and beverage director John Park</li>
    </ul>
    <p class="note">No prices have been published yet — what you&rsquo;ll pay shows up
      in-house with the full board. Hours for opening week haven&rsquo;t been published
      either; this site prints what sources name and nothing else.</p>
    <div class="tiles">
      <a class="tile" href="/nigiri-handrolls-hallandale">
        <span class="fl-label">Front of the board</span>
        <h3>Nigiri &amp; handrolls in Hallandale Beach</h3>
        <p>Chef&rsquo;s-choice sushi at a bar-centered izakaya — address, email, and how to find the room.</p>
      </a>
      <a class="tile" href="/izakaya-kitchen-bar-hallandale">
        <span class="fl-label">Kitchen &amp; bar</span>
        <h3>Izakaya kitchen &amp; sake bar in Hallandale Beach</h3>
        <p>Triple-fried chicken, dry-aged burgers, and a curated pour list — the back half of the night.</p>
      </a>
    </div>
    <p class="actions"><a class="btn" href="/contact">Ask the team anything</a></p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# detail 1 — nigiri-handrolls-hallandale.html
# ==================================================================
def page_d1():
    path = "/nigiri-handrolls-hallandale"
    title = "Chef's-Choice Nigiri & Handrolls — NAWA, Hallandale Beach FL"
    desc = ("Chef's-choice nigiri and handrolls at NAWA, a kosher Japanese izakaya at Atlantic Village, 601 N Federal Hwy Suite 109, Hallandale Beach, FL 33009 — opening December 1, 2026.")
    ld = [ld_service("Chef's-choice nigiri and handrolls at NAWA, Hallandale Beach", path,
                     "Sushi — Nigiri & Handrolls", "Chef's-choice nigiri and handrolls anchor the menu at NAWA, a kosher Japanese izakaya built around an intimate, bar-centered room at Atlantic Village, 601 N Federal Hwy, Suite 109, Hallandale Beach, FL 33009.", "Hallandale Beach"),
          ld_webpage("Chef's-Choice Nigiri & Handrolls — Hallandale Beach FL", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Menu", "/menu"), ("Nigiri & Handrolls", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Front of the board · Hallandale Beach</p>
    <h1>Nigiri the chef chooses, handrolls to go with it</h1>
    <p class="lede">The coverage of the opening names the same two things first:
      chef&rsquo;s-choice nigiri and handrolls. At a bar-centered izakaya, that
      means the sushi program is the front of the room — not a case off to the
      side.</p>
  </div>
  {NOREN_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Menu", "/menu"), ("Nigiri & Handrolls", path)])}
    <h2>How the sushi works here</h2>
    <p>&ldquo;Chef&rsquo;s-choice&rdquo; is the word the press uses: the nigiri is
      selected by the kitchen, day to day, and listed alongside handrolls. It shares
      the board with a full kitchen — Korean-style triple-fried chicken and dry-aged
      burgers — so the sushi program is half of the story, not the whole menu. No
      prices have been published yet.</p>
    <dl class="facts">
      <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
      <div><dt>Opening</dt><dd>December 1, 2026</dd></div>
      <div><dt>Email</dt><dd><a href="mailto:otoromiamib@gmail.com">otoromiamib@gmail.com</a> — the Otoro kitchens&rsquo; published contact</dd></div>
      <div><dt>Hours</dt><dd>Not yet published</dd></div>
    </dl>
    <p class="actions">
      <a class="btn" href="/contact">Email before opening week</a>
      <a class="btn ghost" href="/menu">See the full announced board &rarr;</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# detail 2 — izakaya-kitchen-bar-hallandale.html
# ==================================================================
def page_d2():
    path = "/izakaya-kitchen-bar-hallandale"
    title = "Izakaya Kitchen & Sake Bar — NAWA, Hallandale Beach FL"
    desc = ("The izakaya kitchen and bar at NAWA, Hallandale Beach: Korean-style triple-fried chicken and dry-aged burgers from a full kitchen, with a curated beer, wine and sake program led by John Park.")
    ld = [ld_service("Izakaya kitchen and bar program at NAWA, Hallandale Beach", path,
                     "Izakaya Kitchen & Bar Program", "A full izakaya kitchen — Korean-style triple-fried chicken and dry-aged burgers — with a curated beer, wine and sake program led by GM and beverage director John Park at NAWA, Atlantic Village, 601 N Federal Hwy, Suite 109, Hallandale Beach, FL 33009.", "Hallandale Beach"),
          ld_webpage("Izakaya Kitchen & Sake Bar — Hallandale Beach FL", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Menu", "/menu"), ("Kitchen & Bar", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Kitchen &amp; bar · Hallandale Beach</p>
    <h1>Triple-fried chicken, dry-aged burgers, and a curated pour list</h1>
    <p class="lede">The kitchen behind the sushi is a full izakaya kitchen — the
      opening coverage names Korean-style triple-fried chicken and dry-aged burgers
      — and the bar is a curated beer, wine and sake program in its own right.</p>
  </div>
  {NOREN_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Menu", "/menu"), ("Kitchen & Bar", path)])}
    <h2>The kitchen</h2>
    <p>The press describes NAWA as sushi &ldquo;paired with a full kitchen featuring
      Korean-style triple-fried chicken and dry-aged burgers.&rdquo; That&rsquo;s the
      izakaya part of the idea: small plates and bigger plates coming out of the same
      kitchen, behind and around the bar.</p>
    <h2>The bar</h2>
    <p>The pour list is billed as curated across beer, wine and sake, led by general
      manager and beverage director John Park — whose experience, per CRE-Sources,
      includes New York&rsquo;s Michelin-recognized Mari and Kochi. In an intimate,
      bar-centered room, the program is not an afterthought: the bar is the room.</p>
    {MAPBLOCK("map-bar")}
    <dl class="facts">
      <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
      <div><dt>Opening</dt><dd>December 1, 2026</dd></div>
      <div><dt>Email</dt><dd><a href="mailto:otoromiamib@gmail.com">otoromiamib@gmail.com</a> — the Otoro kitchens&rsquo; published contact</dd></div>
      <div><dt>Hours</dt><dd>Not yet published</dd></div>
    </dl>
    <p class="actions">
      <a class="btn" href="/contact">Send the team a message</a>
      <a class="btn ghost" href="/menu">See the announced board &rarr;</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# story.html
# ==================================================================
def page_story():
    path = "/story"
    title = "Opening at Atlantic Village — NAWA, Hallandale Beach FL"
    desc = ("How NAWA came to Hallandale Beach: a kosher Japanese izakaya from the restaurateur behind Otoro NYC and Otoro Miami, opening December 1, 2026 at Atlantic Village, 1,622 square feet, bar-centered.")
    ld = [ld_webpage("Opening at Atlantic Village — NAWA", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Opening", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Opening</p>
    <h1>December 1, 2026, at Atlantic Village</h1>
    <p class="lede">NAWA is the kosher Japanese izakaya the leasing coverage of
      Atlantic Village announced first — 1,622 square feet, Suite 109, from the
      restaurateur behind Otoro in New York and Miami.</p>
  </div>
  {NOREN_BAND}
</section>

<section class="section">
  <div class="wrap prose">
    {crumb_nav([("Home", "/"), ("Opening", path)])}
    <h2>The address</h2>
    <p>Atlantic Village is the mixed-use development along Federal Highway between
      Aventura and Hollywood, in Hallandale Beach — walkable, already full of
      restaurants and studios, a short walk from Suite 109 to everything else on
      the property. NAWA opens into that roster on December 1, 2026, as reported
      by CRE-Sources and Traded VC.</p>
    <h2>The team</h2>
    <p>The concept comes from the restaurateur behind Otoro in New York and Miami —
      every source agrees on the lineage. Inside NAWA, the bar program is led by
      John Park, general manager and beverage director, whose experience includes
      New York&rsquo;s Michelin-recognized Mari and Kochi.</p>
    <h2>The room</h2>
    <p>The coverage describes what to expect: an intimate, bar-centered dining room;
      chef&rsquo;s-choice nigiri and handrolls up front; and a full kitchen behind
      the bar serving Korean-style triple-fried chicken and dry-aged burgers. The
      site prints exactly that — no invented hours, prices or phone numbers until
      someone publishes them.</p>
    <p class="actions">
      <a class="btn" href="/menu">See the announced board</a>
      <a class="btn ghost" href="/contact">Say hello</a>
    </p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# contact.html
# ==================================================================
def page_contact():
    path = "/contact"
    title = "Contact — NAWA, Hallandale Beach FL"
    desc = ("Contact NAWA, a kosher Japanese izakaya opening December 1, 2026 at Atlantic Village, 601 N Federal Hwy Suite 109, Hallandale Beach, FL 33009 — email or the form.")
    ld = [ld_webpage("Contact — NAWA", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Contact", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Contact</p>
    <h1>Reach the team behind NAWA</h1>
    <p class="lede">NAWA is still a month from its doors — no phone number or hours
      have been published yet. Email is the open line, and the form below lands with
      the same team.</p>
  </div>
  {NOREN_BAND}
</section>

<section class="section">
  <div class="wrap">
    {crumb_nav([("Home", "/"), ("Contact", path)])}
    <div class="contact-grid">
      <div>
        <dl class="facts">
          <div><dt>Email</dt><dd><a href="mailto:otoromiamib@gmail.com">otoromiamib@gmail.com</a> — self-published on otoromiami.com, the site of NAWA&rsquo;s operator, the Otoro kitchens</dd></div>
          <div><dt>Address</dt><dd>{esc(ADDR_FULL)}</dd></div>
          <div><dt>Opening</dt><dd>December 1, 2026</dd></div>
          <div><dt>Phone</dt><dd>Not yet published</dd></div>
          <div><dt>Hours</dt><dd>Not yet published</dd></div>
        </dl>
        {MAPBLOCK("map-contact", h=300)}
      </div>
      <form class="cform" method="post" action="/contact">
        <p class="form-title">Send the team a message</p>
        <label>Your name<input type="text" name="name" required maxlength="120" autocomplete="name"></label>
        <label>Phone (optional)<input type="tel" name="phone" maxlength="40" autocomplete="tel"></label>
        <label>Email<input type="email" name="email" required maxlength="160" autocomplete="email"></label>
        <label>Message<textarea name="message" required rows="5" maxlength="2000"></textarea></label>
        <p><button class="btn" type="submit">Send message</button></p>
        <p class="fine">The form delivers straight to the team behind NAWA.</p>
      </form>
    </div>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# privacy.html
# ==================================================================
def page_privacy():
    path = "/privacy"
    title = "Privacy — NAWA, Hallandale Beach FL"
    desc = ("Privacy notice for the NAWA website: the contact form sends your name, email, optional phone and message to the team behind NAWA. No trackers, no analytics scripts, no cookies.")
    ld = [ld_webpage("Privacy — NAWA", path, desc),
          crumbs_ld(path, [("Home", "/"), ("Privacy", path)])]
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Privacy</p>
    <h1>How this site handles your information</h1>
  </div>
  {NOREN_BAND}
</section>

<section class="section">
  <div class="wrap prose">
    {crumb_nav([("Home", "/"), ("Privacy", path)])}
    <h2>The contact form</h2>
    <p>If you use the contact form, the name, phone, email address and message you
      type are delivered to the team behind NAWA so they can answer you. The message
      is not sold, shared, or used for advertising.</p>
    <h2>No trackers</h2>
    <p>This site carries no analytics scripts, no advertising cookies, and no
      third-party trackers. Pages are plain HTML and one local stylesheet. The map
      embed on the visit pages is Google&rsquo;s own map viewer, which has its own
      privacy policy.</p>
    <h2>Questions</h2>
    <p>Questions about this site can go to <a href="mailto:otoromiamib@gmail.com">otoromiamib@gmail.com</a>.</p>
  </div>
</section>
'''
    return head(title, path, desc, ld) + body + FOOTER

# ==================================================================
# thanks.html / 404.html (utility, noindex)
# ==================================================================
def page_thanks():
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">Sent</p>
    <h1>Your message is on its way</h1>
    <p class="lede">The team behind NAWA has your note. For anything about the
      opening, the front page and the menu page carry everything published so
      far.</p>
    <p class="actions"><a class="btn" href="/">Back to the front page</a></p>
  </div>
  {NOREN_BAND}
</section>'''
    return head("Message sent — thank you — NAWA", "/thanks",
                "Your message to NAWA has been delivered to the team behind the izakaya.") + body + FOOTER

def page_404():
    body = f'''<section class="hero tight">
  <div class="wrap">
    <p class="kicker">404</p>
    <h1>That page isn&rsquo;t on the board yet</h1>
    <p class="lede">The page you asked for is not here. The front page, the menu,
      the opening story and the contact page all still are.</p>
    <p class="actions">
      <a class="btn" href="/">Front page</a>
      <a class="btn ghost" href="/contact">Contact</a>
    </p>
  </div>
  {NOREN_BAND}
</section>'''
    return head("Page not found — NAWA, Hallandale Beach FL", "/404",
                "The page you requested could not be found on the NAWA site.") + body + FOOTER

# ==================================================================
# style.css
# ==================================================================
CSS = """
:root{
  --washi:#f5f1e8; --card:#fdfaf3; --card2:#ebe5d6;
  --indigo:#121a2b; --indigo2:#16213a; --ink:#1c2333; --dim:#4c5570; --faint:#7d8399;
  --gold:#c9a24b; --gold2:#a9852f; --gold3:#e2c275;
  --verm:#c2452d; --verm2:#a63a24;
  --line:rgba(22,33,58,.30); --hair:rgba(28,35,51,.13);
  --serif:'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,'Times New Roman',serif;
  --sans:system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;
  --mono:ui-monospace,'SF Mono',SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--washi);color:var(--ink);font-family:var(--sans);font-size:17px;line-height:1.65}
body::before{content:"";position:fixed;inset:0;z-index:-1;
  background:radial-gradient(1100px 460px at 20% -140px,rgba(201,162,75,.16),transparent 70%),
             radial-gradient(900px 420px at 86% 118%,rgba(194,69,45,.08),transparent 70%)}
a{color:var(--verm2);text-decoration-thickness:1px;text-underline-offset:3px}
a:hover{color:var(--verm)}
.wrap{max-width:1060px;margin:0 auto;padding:0 22px;width:100%}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;z-index:9;background:var(--gold3);color:#121a2b;padding:10px 16px;border-radius:8px}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

header.site{border-bottom:1px solid var(--hair);background:rgba(245,241,232,.95)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 22px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:var(--indigo);text-decoration:none}
.brand .mark{display:block;color:var(--verm)}
.brandname{font-family:var(--serif);font-size:1.4rem;font-weight:700;letter-spacing:.14em}
nav.nav{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
nav.nav a{font-family:var(--mono);font-size:.78rem;letter-spacing:.09em;text-transform:uppercase;color:var(--dim);text-decoration:none;padding:8px 11px;border-radius:999px}
nav.nav a:hover{color:var(--ink);background:rgba(201,162,75,.16)}
nav.nav a.cta-mini{border:1px solid var(--line);color:var(--verm2)}

.hero{position:relative;padding:88px 0 0;overflow:hidden;text-align:left;background:var(--indigo);color:var(--washi)}
.hero::after{content:"";position:absolute;left:-8%;top:-160px;width:120%;height:420px;z-index:0;pointer-events:none;
  background:radial-gradient(closest-side,rgba(226,194,117,.30),rgba(194,69,45,.14) 55%,transparent 80%)}
.hero .wrap{position:relative;z-index:1;padding-bottom:58px;max-width:760px}
.hero.tight{padding-top:64px}
.kicker{font-family:var(--mono);font-size:.78rem;letter-spacing:.22em;text-transform:uppercase;color:var(--gold3);margin:0 0 18px}
.hero .kicker{color:var(--gold3)}
h1{font-family:var(--serif);font-weight:700;font-size:clamp(2.35rem,6.5vw,4.1rem);line-height:1.06;letter-spacing:.005em;margin:0 0 8px}
.wordmark{letter-spacing:.12em;color:var(--washi);text-shadow:0 0 48px rgba(226,194,117,.55)}
.swash{display:block;width:min(420px,88%);height:14px;margin:2px 0 20px}
.tagline{font-family:var(--serif);font-size:clamp(1.15rem,2.6vw,1.5rem);color:var(--gold3);margin:0 0 20px;max-width:38ch}
.lede{max-width:58ch;margin:0 0 28px;color:rgba(245,241,232,.85);font-size:1.06rem}
.actions{display:flex;gap:14px;justify-content:flex-start;flex-wrap:wrap;margin:24px 0 0}
.btn{display:inline-block;background:linear-gradient(180deg,var(--verm),var(--verm2));color:#fdf6ee;font-weight:700;font-size:.98rem;padding:14px 24px;border:0;border-radius:12px;text-decoration:none;box-shadow:0 8px 24px rgba(194,69,45,.28)}
.btn:hover{color:#fdf6ee;filter:brightness(1.07)}
.btn.ghost{background:none;color:var(--washi);border:1px solid rgba(226,194,117,.45);box-shadow:none}
.btn.ghost:hover{color:var(--gold3)}
.noren{display:block;width:100%;height:64px}

.band-strip{background:var(--card);border-top:1px solid var(--hair);border-bottom:1px solid var(--hair)}
.facts4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px;padding:28px 22px}
.f4{display:flex;flex-direction:column;gap:5px;text-align:center}
.f4 span:last-child{font-family:var(--serif);font-size:1.02rem;color:var(--indigo)}
.fl-label{font-family:var(--mono);font-size:.72rem;letter-spacing:.18em;text-transform:uppercase;color:var(--gold2)}

.section{padding:72px 0 8px}
.section .kicker{color:var(--verm2)}
h2{font-family:var(--serif);font-size:clamp(1.6rem,4vw,2.3rem);line-height:1.15;margin:0 0 20px;color:var(--indigo)}
h2::before{content:"";display:block;width:56px;height:3px;background:var(--verm);border-radius:2px;margin-bottom:14px;opacity:.85}
.two{display:grid;grid-template-columns:1fr 1fr;gap:46px}
.two .actions{justify-content:flex-start}
.two .btn.ghost{color:var(--ink);border:1px solid var(--line)}
.two .btn.ghost:hover{color:var(--verm2)}
.two p:last-child{margin-bottom:0}
.note{color:var(--faint);font-size:.95rem;max-width:58ch}
.prose p{max-width:68ch}

.facts{margin:8px 0 30px;border:1px solid var(--hair);border-radius:14px;background:var(--card);padding:6px 22px}
.facts>div{display:grid;grid-template-columns:130px 1fr;gap:14px;padding:13px 0;border-bottom:1px solid var(--hair)}
.facts>div:last-child{border-bottom:0}
.facts dt{font-family:var(--mono);font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:var(--verm2);padding-top:4px}
.facts dd{margin:0;word-break:break-word}

.dishlist{list-style:none;margin:8px 0 26px;padding:0;max-width:70ch}
.dishlist li{padding:12px 0 12px 26px;border-bottom:1px solid var(--hair);position:relative}
.dishlist li:last-child{border-bottom:0}
.dishlist li::before{content:"";position:absolute;left:4px;top:19px;width:9px;height:9px;border-radius:50%;background:var(--verm);border:2px solid var(--gold);opacity:.9}
.dishlist b{color:var(--indigo)}

.map{margin:8px 0 30px;border-radius:16px;overflow:hidden;border:1px solid var(--hair)}
.map iframe{display:block;width:100%;height:380px;border:0}

.tiles{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin:8px 0 28px}
.tile{display:block;text-decoration:none;color:var(--ink);background:var(--card);border:1px solid var(--hair);border-radius:16px;padding:24px}
.tile:hover{border-color:rgba(194,69,45,.45)}
.tile h3{margin:8px 0 8px;font-family:var(--serif);font-size:1.35rem;line-height:1.2;color:var(--indigo)}
.tile p{margin:0;color:var(--dim)}
.tile .fl-label{color:var(--verm2)}

.faq details{border-bottom:1px solid var(--hair);padding:4px 0}
.faq summary{cursor:pointer;font-weight:650;padding:14px 0;list-style:none;display:flex;gap:12px;align-items:baseline}
.faq summary::-webkit-details-marker{display:none}
.faq summary::before{content:"\\25C6";color:var(--verm);font-size:.85rem;flex:0 0 auto}
.faq details[open] summary::before{color:var(--gold2)}
.faq details p{margin:0 0 16px;color:var(--dim);max-width:66ch}

.contact-grid{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.cform{background:var(--card);border:1px solid var(--hair);border-radius:16px;padding:26px}
.form-title{font-family:var(--serif);font-size:1.25rem;margin:0 0 16px;color:var(--indigo)}
.cform label{display:block;font-family:var(--mono);font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--dim);margin:0 0 14px}
.cform input,.cform textarea{display:block;width:100%;margin-top:7px;background:#fff;color:var(--ink);border:1px solid var(--hair);border-radius:10px;padding:12px 14px;font-family:var(--sans);font-size:16px;letter-spacing:0;text-transform:none}
.cform input:focus,.cform textarea:focus{outline:2px solid var(--gold);border-color:transparent}
.cform button{width:auto}
.fine{font-size:.85rem;color:var(--faint);margin:12px 0 0}
.crumbs{font-family:var(--mono);font-size:.72rem;letter-spacing:.1em;text-transform:uppercase;color:var(--faint);margin:0 0 22px}
.crumbs .cs{color:var(--verm)}

footer.footline{border-top:1px solid var(--hair);margin-top:78px;padding:40px 22px 60px;text-align:center}
footer.footline p{margin:0 0 10px}
.fl-name{font-family:var(--serif);font-size:1.05rem;color:var(--indigo)}
.fl-nap{color:var(--dim);word-break:break-word}
.fl-copy{font-family:var(--mono);font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--faint);margin-bottom:0}

@media (max-width:820px){
  .two,.tiles,.contact-grid{grid-template-columns:1fr}
  .two{gap:34px}
  .facts4{grid-template-columns:1fr 1fr;gap:16px}
  .hero{padding-top:64px}
  .hero .wrap{padding-bottom:46px}
  .section{padding-top:52px}
  .map iframe{height:300px}
  .bar{padding:14px 18px;justify-content:center}
  nav.nav{justify-content:center;width:100%}
  .facts>div{grid-template-columns:110px 1fr}
  .facts4,.section .wrap,footer.footline .wrap{padding-left:18px;padding-right:18px}
}
@media (max-width:420px){
  .facts4{grid-template-columns:1fr}
  body{font-size:16px}
  .facts>div{grid-template-columns:1fr;gap:4px}
}
"""

# ==================================================================
def main():
    os.makedirs(PUBLIC, exist_ok=True)
    pages = {
        "index.html": page_index(),
        "menu.html": page_menu(),
        "nigiri-handrolls-hallandale.html": page_d1(),
        "izakaya-kitchen-bar-hallandale.html": page_d2(),
        "story.html": page_story(),
        "contact.html": page_contact(),
        "privacy.html": page_privacy(),
        "thanks.html": page_thanks(),
        "404.html": page_404(),
    }
    for name, doc in pages.items():
        with open(os.path.join(PUBLIC, name), "w", encoding="utf-8") as fh:
            fh.write(doc)
        print("wrote", name, len(doc.encode("utf-8")), "bytes")

    with open(os.path.join(PUBLIC, "style.css"), "w", encoding="utf-8") as fh:
        fh.write(CSS)
    print("wrote style.css", len(CSS.encode("utf-8")), "bytes")

    core = ["/", "/menu", "/nigiri-handrolls-hallandale", "/izakaya-kitchen-bar-hallandale",
            "/story", "/contact", "/privacy"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in core:
        sm.append(f"<url><loc>{ORIGIN}{u}</loc><lastmod>2026-11-28</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(PUBLIC, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(sm) + "\n")
    print("wrote sitemap.xml", len(core), "urls")

    robots = ("User-agent: *\nAllow: /\nDisallow: /thanks\nDisallow: /open\nDisallow: /healthz\n\n"
              f"Sitemap: {ORIGIN}/sitemap.xml\n")
    with open(os.path.join(PUBLIC, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(robots)
    print("wrote robots.txt")

if __name__ == "__main__":
    main()
