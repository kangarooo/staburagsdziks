#!/usr/bin/env python3
"""Builds index.html (Latvian) and en/index.html (English) from one template.

Edit the facts in CO and the texts in T, then run:  python3 build.py
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent

# ---- Company facts (from the current staburagsdziks.lv) -----------------
CO = {
    "legal": 'Dzīvokļu īpašnieku kooperatīvā sabiedrība "Staburags"',
    "short": 'DzĪKS "Staburags"',
    "reg": "40003098847",
    "street": "Lokomotīves iela 44-62",
    "city": "Rīga, LV-1057",
    "tech": "+371 26011185",
    "acc": "+371 25911616",
    "duty": "+371 26768937",
    # TODO(client): the old site hides the e-mail address behind a script.
    # Put the real address here, e.g. "info@staburagsdziks.lv", and rebuild.
    "email": None,
    "banks": [
        ("AS SEB banka", "UNLALV2X", "LV61UNLA0002000607829"),
        ("AS Swedbank", "HABALV22", "LV50HABA0551044188534"),
    ],
    "url": "https://www.staburagsdziks.lv",
}

T = {
"lv": {
    "lang": "lv", "prefix": "", "other": "en/", "other_label": "EN", "other_name": "English",
    "title": 'DzĪKS "Staburags" — daudzdzīvokļu māju apsaimniekošana Rīgā',
    "desc": "Dzīvokļu īpašnieku kooperatīvs Rīgā: māju apsaimniekošana, inženiersistēmu apkope, dežūrējošais santehniķis 17:00–08:00, ūdens skaitītāju rādījumi un rekvizīti.",
    "skip": "Pāriet uz saturu", "nav_label": "Galvenā izvēlne", "menu_open": "Atvērt izvēlni", "menu_close": "Aizvērt izvēlni",
    "brand_sub": "Dzīvokļu īpašnieku kooperatīvs",
    "nav": [("kontakti", "Kontakti"), ("iedzivotajiem", "Skaitītāji un apkure"), ("pakalpojumi", "Pakalpojumi"), ("rekviziti", "Rekvizīti")],
    "eyebrow": 'DzĪKS "Staburags" · Rīga',
    "h1": "Daudzdzīvokļu māju apsaimniekošana Rīgā",
    "lead": "Dzīvokļu īpašnieku kooperatīvs, kas pats uztur savas mājas: inženiersistēmas, koplietošanas telpas un pagalmus, ievērojot normatīvo aktu prasības.",
    "cta_main": "Zvanīt dežurantam", "cta_alt": "Iesniegt skaitītāju rādījumus",
    "duty_line": "Dežūrējošais santehniķis 17:00–08:00",
    "photo_alt": 'Viena no DzĪKS "Staburags" apsaimniekotajām mājām',
    "standin_tag": "Birojs",
    "contacts_h": "Tālruņi un adrese",
    "contacts_p": "Darba laikā zvaniet tehniskajam dienestam vai grāmatvedībai. Avārijās vakarā un naktī — dežūrējošajam santehniķim.",
    "tech": ("Tehniskais dienests", "Remonti, bojājumi, apkope"),
    "acc": ("Grāmatvedība", "Rēķini un maksājumi"),
    "duty": ("Dežūrējošais santehniķis", "Katru dienu 17:00–08:00"),
    "addr_l": "Adrese", "email_l": "E-pasts", "reg_l": "Reģ. Nr.",
    "email_none": "Rakstiet uz kooperatīva e-pastu",
    "res_h": "Skaitītāji un apkure",
    "res_p": "Divas lietas, ko iedzīvotāji jautā visbiežāk.",
    "meter_big": "27.–3.", "meter_small": "katru mēnesi",
    "meter_h": "Ūdens skaitītāju rādījumi",
    "meter_p": "Rādījumus iesniedz no mēneša 27. datuma līdz nākamā mēneša 3. datumam pa e-pastu.",
    "meter_steps": ["Nolasiet aukstā un karstā ūdens skaitītājus.", "Uzrakstiet adresi, dzīvokļa numuru un rādījumus.", "Nosūtiet līdz mēneša 3. datumam."],
    "meter_btn": "Rakstīt e-pastu", "meter_btn_alt": "Zvanīt grāmatvedībai",
    "heat_big": "+12 °C", "heat_small": "āra temperatūra",
    "heat_h": "Apkures ieslēgšana un atslēgšana",
    "heat_p": 'Visās DzĪKS "Staburags" mājās ir automātiskie siltummezgli. Kad āra temperatūra sasniedz aptuveni +12 °C, apkure atslēdzas pati, un, kad kļūst vēsāks, ieslēdzas atkal.',
    "heat_p2": "Ja dzīvoklī ir auksti, kamēr ārā ir zem šīs robežas, zvaniet tehniskajam dienestam.",
    "heat_btn": "Zvanīt tehniskajam dienestam",
    "svc_h": "Apsaimniekošanas pakalpojumi",
    "svc_p": "Viss, kas vajadzīgs, lai mājas būtu drošas, siltas un kārtīgas.",
    "svcs": [
        ("Māju pārvaldīšana un administrēšana", "Mājas lietas, dokumenti, maksājumi un saziņa ar dzīvokļu īpašniekiem."),
        ("Māju fiziskā uzturēšana", "Konstrukciju, jumtu, fasāžu un kāpņu telpu uzturēšana kārtībā."),
        ("Inženiersistēmu apkope", "Ūdensvads, kanalizācija, apkure un elektroapgāde."),
        ("Koplietošanas telpu uzturēšana", "Kāpņu telpas, gaiteņi, pagrabi un bēniņi."),
        ("Teritorijas uzkopšana", "Pagalmi, celiņi un atkritumu laukumi visu gadu."),
        ("Teritorijas labiekārtošana", "Zālieni, apstādījumi un pagalmu aprīkojums."),
        ("Apsardze un piekļuves kontrole", "Durvis, slēdzenes un piekļuve mājām."),
    ],
    "det_h": "Rekvizīti un bankas konti",
    "det_p": "Apsaimniekošanas un komunālo rēķinu apmaksai.",
    "name_l": "Nosaukums", "copy": "Kopēt", "copied": "Nokopēts",
    "foot_rights": "Visas tiesības aizsargātas.",
},
"en": {
    "lang": "en", "prefix": "../", "other": "../", "other_label": "LV", "other_name": "Latviešu",
    "title": 'DzĪKS "Staburags" — apartment building management in Riga',
    "desc": "Apartment owners' cooperative in Riga: building management, engineering systems, on-duty plumber 17:00–08:00, water meter readings and payment details.",
    "skip": "Skip to content", "nav_label": "Main menu", "menu_open": "Open menu", "menu_close": "Close menu",
    "brand_sub": "Apartment owners' cooperative",
    "nav": [("kontakti", "Contacts"), ("iedzivotajiem", "Meters and heating"), ("pakalpojumi", "Services"), ("rekviziti", "Payment details")],
    "eyebrow": 'DzĪKS "Staburags" · Riga',
    "h1": "Apartment building management in Riga",
    "lead": "An apartment owners' cooperative that looks after its own buildings: engineering systems, shared areas and yards, in line with Latvian regulations.",
    "cta_main": "Call the on-duty plumber", "cta_alt": "Send meter readings",
    "duty_line": "On-duty plumber 17:00–08:00",
    "photo_alt": 'One of the buildings managed by DzĪKS "Staburags"',
    "standin_tag": "Office",
    "contacts_h": "Phones and address",
    "contacts_p": "During the day call the technical service or accounting. For emergencies in the evening and at night, call the on-duty plumber.",
    "tech": ("Technical service", "Repairs, faults, maintenance"),
    "acc": ("Accounting", "Invoices and payments"),
    "duty": ("On-duty plumber", "Every day 17:00–08:00"),
    "addr_l": "Address", "email_l": "E-mail", "reg_l": "Reg. No.",
    "email_none": "Write to the cooperative's e-mail",
    "res_h": "Meters and heating",
    "res_p": "The two things residents ask about most.",
    "meter_big": "27th–3rd", "meter_small": "every month",
    "meter_h": "Water meter readings",
    "meter_p": "Send your readings by e-mail between the 27th of the month and the 3rd of the next month.",
    "meter_steps": ["Read your cold and hot water meters.", "Write your address, apartment number and the readings.", "Send them by the 3rd of the month."],
    "meter_btn": "Write an e-mail", "meter_btn_alt": "Call accounting",
    "heat_big": "+12 °C", "heat_small": "outdoor temperature",
    "heat_h": "When the heating turns on and off",
    "heat_p": 'Every DzĪKS "Staburags" building has an automatic heating unit. When the outdoor temperature reaches about +12 °C the heating switches off by itself, and it switches back on when it gets colder.',
    "heat_p2": "If your apartment is cold while it is below that outside, call the technical service.",
    "heat_btn": "Call the technical service",
    "svc_h": "Building management services",
    "svc_p": "What it takes to keep the buildings safe, warm and in order.",
    "svcs": [
        ("Building management and administration", "Building affairs, documents, payments and contact with apartment owners."),
        ("Physical upkeep of the buildings", "Keeping structures, roofs, facades and stairwells in good repair."),
        ("Engineering systems maintenance", "Water supply, sewage, heating and electricity."),
        ("Upkeep of shared areas", "Stairwells, corridors, basements and attics."),
        ("Cleaning of the grounds", "Yards, paths and waste areas all year round."),
        ("Landscaping of the grounds", "Lawns, planting and yard equipment."),
        ("Security and access control", "Doors, locks and access to the buildings."),
    ],
    "det_h": "Company and bank details",
    "det_p": "For paying management and utility bills.",
    "name_l": "Name", "copy": "Copy", "copied": "Copied",
    "foot_rights": "All rights reserved.",
},
}

PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'


def tel(n):
    return "tel:" + n.replace(" ", "")


def e(s):
    return escape(s, quote=True)


def page(t):
    p = t["prefix"]
    email = CO["email"]
    nav = "".join(f'<a href="#{i}">{e(l)}</a>' for i, l in t["nav"])
    svcs = "".join(
        f'<li class="svc"><span class="n">{i:02d}</span><div><h3>{e(h)}</h3><p>{e(d)}</p></div></li>'
        for i, (h, d) in enumerate(t["svcs"], 1))
    steps = "".join(f"<li>{e(s)}</li>" for s in t["meter_steps"])
    banks = "".join(
        f'<div class="bank"><div class="name">{e(n)}</div><div class="swift">SWIFT {e(s)}</div>'
        f'<button class="copy" type="button" data-copy="{e(i)}" data-done="{e(t["copied"])}" aria-label="{e(t["copy"])} IBAN {e(n)}">{e(t["copy"])}</button>'
        f'<div class="iban">{e(" ".join(i[k:k+4] for k in range(0, len(i), 4)))}</div></div>'
        for n, s, i in CO["banks"])
    if email:
        email_dd = f'<a href="mailto:{e(email)}">{e(email)}</a>'
        meter_btn = f'<a class="btn btn-main" href="mailto:{e(email)}?subject=Skait%C4%ABt%C4%81ju%20r%C4%81d%C4%ABjumi">{e(t["meter_btn"])}</a>'
    else:
        email_dd = e(t["email_none"])
        meter_btn = f'<a class="btn btn-main" href="{tel(CO["acc"])}">{PHONE_SVG}{e(t["meter_btn_alt"])}</a>'
    year = 2026
    return f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{CO['url']}/{'' if t['lang']=='lv' else 'en/'}">
<meta property="og:locale" content="{'lv_LV' if t['lang']=='lv' else 'en_GB'}">
<meta name="theme-color" content="#1d4a40">
<link rel="alternate" hreflang="lv" href="{CO['url']}/">
<link rel="alternate" hreflang="en" href="{CO['url']}/en/">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{p}assets/fonts/schibsted-grotesk-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/site.css">
</head>
<body>
<a class="skip" href="#saturs">{e(t['skip'])}</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="#saturs"><span class="brand-mark" aria-hidden="true">St</span><span>Staburags<small>{e(t['brand_sub'])}</small></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{e(t['menu_open'])}" data-open="{e(t['menu_open'])}" data-close="{e(t['menu_close'])}"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="{e(t['nav_label'])}">{nav}<a class="lang" href="{t['other']}" hreflang="{'en' if t['lang']=='lv' else 'lv'}" lang="{'en' if t['lang']=='lv' else 'lv'}" aria-label="{e(t['other_name'])}">{t['other_label']}</a></nav>
  </div>
</header>

<main id="saturs">
<section class="hero" aria-labelledby="h1">
  <div class="wrap">
    <div class="hero-text">
      <p class="eyebrow">{e(t['eyebrow'])}</p>
      <h1 id="h1">{e(t['h1'])}</h1>
      <p class="lead">{e(t['lead'])}</p>
      <div class="actions">
        <a class="btn btn-main" href="{tel(CO['duty'])}">{PHONE_SVG}{e(t['cta_main'])}</a>
        <a class="btn btn-alt" href="#iedzivotajiem">{e(t['cta_alt'])}</a>
      </div>
      <div class="duty"><span class="duty-dot" aria-hidden="true"></span><p>{e(t['duty_line'])} · <a href="{tel(CO['duty'])}">{CO['duty']}</a></p></div>
    </div>
    <div class="photo">
      <div class="standin" aria-hidden="true"><span class="tag">{e(t['standin_tag'])}</span><span class="addr">Lokomotīves<br>iela 44<span>{e(CO['city'])}</span></span></div>
      <!-- CLIENT PHOTO: add assets/photos/maja.jpg — a daylight photo of one of the cooperative's own
           buildings (landscape or portrait, at least 1600 px on the long side). Until the file exists
           the green address panel above is shown instead. -->
      <img src="{p}assets/photos/maja.jpg" alt="{e(t['photo_alt'])}" width="1200" height="1500" fetchpriority="high">
    </div>
  </div>
</section>

<section class="band" id="kontakti" aria-labelledby="kontakti-h">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">{e(t['nav'][0][1])}</p><h2 id="kontakti-h">{e(t['contacts_h'])}</h2><p>{e(t['contacts_p'])}</p></div>
    <div class="phones">
      <a class="phone" href="{tel(CO['tech'])}"><div><div class="who">{e(t['tech'][0])}</div><div class="when">{e(t['tech'][1])}</div></div><div class="num">{CO['tech']}</div></a>
      <a class="phone" href="{tel(CO['acc'])}"><div><div class="who">{e(t['acc'][0])}</div><div class="when">{e(t['acc'][1])}</div></div><div class="num">{CO['acc']}</div></a>
      <a class="phone urgent" href="{tel(CO['duty'])}"><div><div class="who">{e(t['duty'][0])}</div><div class="when">{e(t['duty'][1])}</div></div><div class="num">{CO['duty']}</div></a>
    </div>
    <dl class="addr-row">
      <div><dt>{e(t['addr_l'])}</dt><dd>{e(CO['street'])}, {e(CO['city'])}</dd></div>
      <div><dt>{e(t['email_l'])}</dt><dd>{email_dd}</dd></div>
      <div><dt>{e(t['reg_l'])}</dt><dd>{CO['reg']}</dd></div>
    </dl>
  </div>
</section>

<section id="iedzivotajiem" aria-labelledby="res-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="res-h">{e(t['res_h'])}</h2><p>{e(t['res_p'])}</p></div>
    <div class="two">
      <article class="panel">
        <div class="big">{e(t['meter_big'])}<small>{e(t['meter_small'])}</small></div>
        <h3>{e(t['meter_h'])}</h3>
        <p>{e(t['meter_p'])}</p>
        <ol class="steps">{steps}</ol>
        <div class="spacer"></div>
        {meter_btn}
      </article>
      <article class="panel">
        <div class="big">{e(t['heat_big'])}<small>{e(t['heat_small'])}</small></div>
        <h3>{e(t['heat_h'])}</h3>
        <p>{e(t['heat_p'])}</p>
        <p style="margin-top:16px">{e(t['heat_p2'])}</p>
        <div class="spacer"></div>
        <a class="btn btn-alt" href="{tel(CO['tech'])}">{PHONE_SVG}{e(t['heat_btn'])}</a>
      </article>
    </div>
  </div>
</section>

<section id="pakalpojumi" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="svc-h">{e(t['svc_h'])}</h2><p>{e(t['svc_p'])}</p></div>
    <ul class="services" role="list" style="list-style:none;padding:0;margin:0">{svcs}</ul>
  </div>
</section>

<section id="rekviziti" aria-labelledby="det-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="det-h">{e(t['det_h'])}</h2><p>{e(t['det_p'])}</p></div>
    <div class="details">
      <dl>
        <div><dt>{e(t['name_l'])}</dt><dd>{e(CO['legal'])}</dd></div>
        <div><dt>{e(t['reg_l'])}</dt><dd>{CO['reg']}</dd></div>
        <div><dt>{e(t['addr_l'])}</dt><dd>{e(CO['street'])}, {e(CO['city'])}</dd></div>
      </dl>
      <div class="banks">{banks}</div>
    </div>
  </div>
</section>
</main>

<footer class="foot">
  <div class="wrap">
    <span>© {year} {e(CO['legal'])}. {e(t['foot_rights'])}</span>
    <span><a href="{tel(CO['duty'])}">{e(t['duty'][0])}: {CO['duty']}</a></span>
  </div>
</footer>
<script src="{p}assets/site.js" defer></script>
</body>
</html>
"""


if __name__ == "__main__":
    (ROOT / "index.html").write_text(page(T["lv"]), encoding="utf-8")
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(page(T["en"]), encoding="utf-8")
    print("built index.html, en/index.html")
