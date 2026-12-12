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

# ---- Historic images (Wikimedia Commons, loaded from Commons) ------------
IMG = {
    # Public domain. Wilhelm Siegfried Stavenhagen, album of 1866.
    "engraving": "https://upload.wikimedia.org/wikipedia/commons/0/0f/Stefenhagens_Staburags.jpg",
    "engraving_page": "https://commons.wikimedia.org/wiki/File:Stefenhagens_Staburags.jpg",
    # CC BY-SA 4.0, Андрей Романенко, 2026 — the Daugava where the cliff lies under water.
    "today": "https://upload.wikimedia.org/wikipedia/commons/thumb/c/ce/Daugava_in_Staburags.jpg/1920px-Daugava_in_Staburags.jpg",
    "today_page": "https://commons.wikimedia.org/wiki/File:Daugava_in_Staburags.jpg",
}

T = {
"lv": {
    "lang": "lv", "prefix": "", "other": "en/", "other_label": "EN", "other_name": "English", "sep": ",",
    "title": 'DzĪKS "Staburags" — daudzdzīvokļu māju apsaimniekošana Rīgā',
    "desc": "Dzīvokļu īpašnieku kooperatīvs Rīgā: māju apsaimniekošana, inženiersistēmu apkope, dežūrējošais santehniķis 17:00–08:00, ūdens skaitītāju rādījumi un rekvizīti.",
    "skip": "Pāriet uz saturu", "nav_label": "Galvenā izvēlne", "menu_open": "Atvērt izvēlni", "menu_close": "Aizvērt izvēlni",
    "nav": [("kontakti", "Kontakti"), ("iedzivotajiem", "Skaitītāji un apkure"), ("staburags", "Staburags"), ("pakalpojumi", "Pakalpojumi"), ("rekviziti", "Rekvizīti")],
    "eyebrow": 'DzĪKS "Staburags" · Rīga',
    "h1": "Daudzdzīvokļu māju <em>apsaimniekošana</em> Rīgā",
    "lead": "Dzīvokļu īpašnieku kooperatīvs, kas uztur savas mājas: inženiersistēmas, koplietošanas telpas un pagalmus, ievērojot normatīvo aktu prasības.",
    "cta_main": "Zvanīt dežurantam", "cta_alt": "Iesniegt skaitītāju rādījumus",
    "duty_line": "Santehniķis dežurē 17:00–08:00",
    "engr_alt": "Staburaga klints Daugavas krastā, Vilhelma Štāfenhāgena zīmējums, 1866",
    "pause": "Apturēt kustību", "play": "Atsākt kustību",
    "contacts_h": "Tālruņi <em>un adrese</em>",
    "contacts_p": "Dienā zvaniet tehniskajam dienestam vai grāmatvedībai. Avārijās vakarā un naktī — dežūrējošajam santehniķim.",
    "tech": ("Tehniskais dienests", "Remonti, bojājumi, apkope"),
    "acc": ("Grāmatvedība", "Rēķini un maksājumi"),
    "duty": ("Dežūrējošais santehniķis", "Katru dienu 17:00–08:00"),
    "addr_l": "Adrese", "email_l": "E-pasts", "reg_l": "Reģ. Nr.",
    "email_none": "Rakstiet uz kooperatīva e-pastu",
    "res_h": "Skaitītāji <em>un apkure</em>",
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
    "story_eyebrow": "Mūsu vārds",
    "story_h": "Staburaga klints <em>stāsts</em>",
    "depth_l": "m zem ūdens",
    "chapters": [
        ("1866", "Raudošā klints", [
            "Staburags bija 18,5 metrus augsta klints Daugavas kreisajā krastā. To veidoja kaļķaini avoti, kas tecēja pār akmeni, tāpēc to sauca par raudošo klinti.",
            "Šis zīmējums no Vilhelma Štāfenhāgena 1866. gada albuma ir viens no vecākajiem klints attēliem."]),
        ("Teika", "Meitene, kas pārvērtās akmenī", [
            "Teika stāsta, ka klints reiz bijusi meitene, kas sērās pārvērtās akmenī.",
            "Andreja Pumpura eposā «Lāčplēsis» Staburadze ir dieviete, kas dzīvo kristāla pilī zem atvara pie klints pakājes."]),
        ("1958", "Paraksti pret applūdināšanu", [
            "Kad kļuva zināms, ka Pļaviņu HES ūdenskrātuve appludinās Staburagu, cilvēki vāca parakstus pret to. 1958. gada aprīlī Ministru Padome sasauca sēdi ar protestētājiem.",
            "Uz vietām, kas drīz pazudīs, no visas Latvijas brauca ļaudis, un mākslinieki steidza tās uzgleznot."]),
        ("1966", "Zem ūdens", [
            "Pļaviņu HES tomēr uzcēla plānotajā vietā, un klints pazuda ūdenskrātuvē.",
            "Kopā ar to zem ūdens palika Pērses ūdenskritums, Kokneses pilskalns un ap 70 viensētu."]),
    ],
    "today_eyebrow": "Daugava pie Staburaga",
    "today_h": "Staburaga vieta <em>šodien</em>",
    "today_p": "Klints guļ vairāku metru dziļumā Pļaviņu ūdenskrātuvē. Vietu iezīmē sarkana boja ar uzrakstu «Staburags», bet Vīgantes dabas parkā klinti piemin skulptūra «Dieva auss».",
    "today_marker": "Mūsu kooperatīvs nes šīs klints vārdu.",
    "today_alt": "Daugava pie Staburaga vietas, 2026",
    "svc_h": "Apsaimniekošanas <em>pakalpojumi</em>",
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
    "det_h": "Rekvizīti <em>un bankas konti</em>",
    "det_p": "Apsaimniekošanas un komunālo rēķinu apmaksai.",
    "name_l": "Nosaukums", "copy": "Kopēt", "copied": "Nokopēts",
    "foot_rights": "Visas tiesības aizsargātas.",
    "credits": 'Attēli no Wikimedia Commons: <a href="{e1}">Staburags</a>, Vilhelms Zigfrīds Štāfenhāgens, 1866, publisks īpašums; <a href="{e2}">Daugava pie Staburaga</a>, Андрей Романенко, 2026, <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.lv">CC BY-SA 4.0</a>.',
},
"en": {
    "lang": "en", "prefix": "../", "other": "../", "other_label": "LV", "other_name": "Latviešu", "sep": ".",
    "title": 'DzĪKS "Staburags" — apartment building management in Riga',
    "desc": "Apartment owners' cooperative in Riga: building management, engineering systems, on-duty plumber 17:00–08:00, water meter readings and payment details.",
    "skip": "Skip to content", "nav_label": "Main menu", "menu_open": "Open menu", "menu_close": "Close menu",
    "nav": [("kontakti", "Contacts"), ("iedzivotajiem", "Meters and heating"), ("staburags", "Staburags"), ("pakalpojumi", "Services"), ("rekviziti", "Payment details")],
    "eyebrow": 'DzĪKS "Staburags" · Riga',
    "h1": "Apartment building <em>management</em> in Riga",
    "lead": "An apartment owners' cooperative that looks after its own buildings: engineering systems, shared areas and yards, in line with Latvian regulations.",
    "cta_main": "Call the on-duty plumber", "cta_alt": "Send meter readings",
    "duty_line": "On-duty plumber 17:00–08:00",
    "engr_alt": "The Staburags cliff on the Daugava, drawing by Wilhelm Stavenhagen, 1866",
    "pause": "Pause motion", "play": "Resume motion",
    "contacts_h": "Phones <em>and address</em>",
    "contacts_p": "During the day call the technical service or accounting. For emergencies in the evening and at night, call the on-duty plumber.",
    "tech": ("Technical service", "Repairs, faults, maintenance"),
    "acc": ("Accounting", "Invoices and payments"),
    "duty": ("On-duty plumber", "Every day 17:00–08:00"),
    "addr_l": "Address", "email_l": "E-mail", "reg_l": "Reg. No.",
    "email_none": "Write to the cooperative's e-mail",
    "res_h": "Meters <em>and heating</em>",
    "res_p": "The two things residents ask about most.",
    "meter_big": "27–3", "meter_small": "every month",
    "meter_h": "Water meter readings",
    "meter_p": "Send your readings by e-mail between the 27th of the month and the 3rd of the next month.",
    "meter_steps": ["Read your cold and hot water meters.", "Write your address, apartment number and the readings.", "Send them by the 3rd of the month."],
    "meter_btn": "Write an e-mail", "meter_btn_alt": "Call accounting",
    "heat_big": "+12 °C", "heat_small": "outdoor temperature",
    "heat_h": "When the heating turns on and off",
    "heat_p": 'Every DzĪKS "Staburags" building has an automatic heating unit. When the outdoor temperature reaches about +12 °C the heating switches off by itself, and it switches back on when it gets colder.',
    "heat_p2": "If your apartment is cold while it is below that outside, call the technical service.",
    "heat_btn": "Call the technical service",
    "story_eyebrow": "Our name",
    "story_h": "The story of <em>the Staburags cliff</em>",
    "depth_l": "m under water",
    "chapters": [
        ("1866", "The weeping cliff", [
            "Staburags was an 18.5-metre cliff on the left bank of the Daugava. It was built up by lime-rich springs that ran over the rock, which is why it was called the weeping cliff.",
            "This drawing from Wilhelm Stavenhagen's 1866 album is one of the oldest pictures of it."]),
        ("Legend", "A girl turned to stone", [
            "Legend says the cliff was once a girl in mourning who turned to stone.",
            "In Andrejs Pumpurs' epic Lāčplēsis, Staburadze is a goddess living in a crystal palace beneath the whirlpool at the foot of the cliff."]),
        ("1958", "Signatures against the flood", [
            "When it became known that the Pļaviņas hydro power reservoir would flood Staburags, people collected signatures against it. In April 1958 the Council of Ministers called a meeting with the protesters.",
            "People travelled from all over Latvia to see the places before they disappeared, and painters hurried to paint them."]),
        ("1966", "Under water", [
            "The Pļaviņas hydro power plant was built where it was planned, and the cliff disappeared into the reservoir.",
            "The Pērse waterfall, the Koknese hillfort and around 70 farmsteads went under the water with it."]),
    ],
    "today_eyebrow": "The Daugava at Staburags",
    "today_h": "The Staburags site <em>today</em>",
    "today_p": "The cliff lies several metres deep in the Pļaviņas reservoir. A red buoy marked «Staburags» shows the spot, and the sculpture «God's Ear» in Vīgante nature park remembers it.",
    "today_marker": "Our cooperative carries the cliff's name.",
    "today_alt": "The Daugava at the Staburags site, 2026",
    "svc_h": "Building management <em>services</em>",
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
    "det_h": "Company <em>and bank details</em>",
    "det_p": "For paying management and utility bills.",
    "name_l": "Name", "copy": "Copy", "copied": "Copied",
    "foot_rights": "All rights reserved.",
    "credits": 'Images from Wikimedia Commons: <a href="{e1}">Staburags</a>, Wilhelm Siegfried Stavenhagen, 1866, public domain; <a href="{e2}">Daugava in Staburags</a>, Андрей Романенко, 2026, <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.',
},
}

PHONE_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'


def tel(n):
    return "tel:" + n.replace(" ", "")


def e(s):
    return escape(s, quote=True)


def strip(s):
    """Heading text without the <em> markup, for aria / meta use."""
    return s.replace("<em>", "").replace("</em>", "")


def page(t):
    p = t["prefix"]
    email = CO["email"]
    other_lang = "en" if t["lang"] == "lv" else "lv"
    nav = "".join(f'<a href="#{i}">{e(l)}</a>' for i, l in t["nav"])
    svcs = "".join(
        f'<li class="svc"><span class="n">{i:02d}</span><div><h3>{e(h)}</h3><p>{e(d)}</p></div></li>'
        for i, (h, d) in enumerate(t["svcs"], 1))
    steps = "".join(f"<li>{e(s)}</li>" for s in t["meter_steps"])
    chapters = "".join(
        f'<article class="chapter{" on" if k == 0 else ""}"><span class="yr">{e(y)}</span><h3>{e(h)}</h3>'
        + "".join(f"<p>{e(x)}</p>" for x in ps) + "</article>"
        for k, (y, h, ps) in enumerate(t["chapters"]))
    bars = "".join('<i class="on"></i>' if k == 0 else "<i></i>" for k in range(len(t["chapters"])))
    banks = "".join(
        f'<div class="bank"><div class="name">{e(n)}</div><div class="swift">SWIFT {e(s)}</div>'
        f'<button class="copy" type="button" data-copy="{e(i)}" data-done="{e(t["copied"])}" aria-label="{e(t["copy"])} IBAN {e(n)}">{e(t["copy"])}</button>'
        f'<div class="iban">{e(" ".join(i[k:k+4] for k in range(0, len(i), 4)))}</div></div>'
        for n, s, i in CO["banks"])
    if email:
        email_dd = f'<a href="mailto:{e(email)}">{e(email)}</a>'
        meter_btn = f'<a class="btn btn-alt" href="mailto:{e(email)}">{e(t["meter_btn"])}</a>'
    else:
        email_dd = e(t["email_none"])
        meter_btn = f'<a class="btn btn-alt" href="{tel(CO["acc"])}">{PHONE_SVG}{e(t["meter_btn_alt"])}</a>'
    credits = t["credits"].format(e1=IMG["engraving_page"], e2=IMG["today_page"])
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
<meta property="og:image" content="{IMG['today']}">
<meta property="og:url" content="{CO['url']}/{'' if t['lang']=='lv' else 'en/'}">
<meta property="og:locale" content="{'lv_LV' if t['lang']=='lv' else 'en_GB'}">
<meta name="theme-color" content="#0a1819">
<link rel="alternate" hreflang="lv" href="{CO['url']}/">
<link rel="alternate" hreflang="en" href="{CO['url']}/en/">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{p}assets/fonts/fraunces-latin-ext-900-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}assets/fonts/fraunces-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/site.css">
</head>
<body>
<a class="skip" href="#saturs">{e(t['skip'])}</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="#saturs" aria-label='DzĪKS "Staburags"'><span class="buoy buoy-pulse" aria-hidden="true"></span><b>Staburags</b><i>DzĪKS</i></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{e(t['menu_open'])}" data-open="{e(t['menu_open'])}" data-close="{e(t['menu_close'])}"><span></span><span></span><span></span></button>
    <nav class="nav" id="nav" aria-label="{e(t['nav_label'])}">{nav}<a class="lang" href="{t['other']}" hreflang="{other_lang}" lang="{other_lang}" aria-label="{e(t['other_name'])}">{t['other_label']}</a></nav>
  </div>
</header>

<main id="saturs">
<section class="hero dark" aria-labelledby="h1">
  <div class="wrap">
    <div class="hero-text">
      <p class="eyebrow">{e(t['eyebrow'])}</p>
      <h1 id="h1">{t['h1']}</h1>
      <p class="lead">{e(t['lead'])}</p>
      <div class="actions">
        <a class="btn btn-main" href="{tel(CO['duty'])}">{PHONE_SVG}{e(t['cta_main'])}</a>
        <a class="btn btn-alt" href="#iedzivotajiem">{e(t['cta_alt'])}</a>
      </div>
      <div class="duty"><span class="buoy buoy-pulse" aria-hidden="true"></span><p>{e(t['duty_line'])} · <a href="{tel(CO['duty'])}">{CO['duty']}</a></p></div>
    </div>
    <div class="cliff">
      <img src="{IMG['engraving']}" alt="{e(t['engr_alt'])}" width="433" height="600" fetchpriority="high">
      <div class="drips" aria-hidden="true"></div>
    </div>
  </div>
  <div class="name" aria-hidden="true"><span class="below">Staburags</span><span class="above">Staburags</span><i class="line"></i></div>
  <button class="motion-toggle" type="button" aria-pressed="false" data-pause="{e(t['pause'])}" data-play="{e(t['play'])}">{e(t['pause'])}</button>
</section>

<section id="kontakti" aria-labelledby="kontakti-h">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">{e(t['nav'][0][1])}</p><h2 id="kontakti-h">{t['contacts_h']}</h2><p>{e(t['contacts_p'])}</p></div>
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
    <div class="sec-head"><p class="eyebrow">{e(t['nav'][1][1])}</p><h2 id="res-h">{t['res_h']}</h2><p>{e(t['res_p'])}</p></div>
    <div class="two">
      <article class="panel water">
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

<section class="flood dark" id="staburags" aria-labelledby="story-h">
  <div class="flood-stick">
    <div class="wrap">
      <div class="flood-art">
        <img src="{IMG['engraving']}" alt="" width="433" height="600" loading="lazy">
        <div class="flood-water"></div>
        <div class="gauge" aria-hidden="true"><span>18,5</span><span>15</span><span>10</span><span>5</span><span>0 m</span></div>
        <div class="depth" aria-hidden="true"><b data-sep="{t['sep']}">0{t['sep']}0</b> {e(t['depth_l'])}</div>
      </div>
      <div>
        <div class="story-label"><p class="eyebrow">{e(t['story_eyebrow'])}</p><h2 id="story-h">{t['story_h']}</h2></div>
        <div class="chapters">{chapters}</div>
        <div class="progress" aria-hidden="true">{bars}</div>
      </div>
    </div>
  </div>
</section>

<section class="today" aria-labelledby="today-h">
  <img src="{IMG['today']}" alt="{e(t['today_alt'])}" width="1920" height="1446" loading="lazy">
  <div class="wrap">
    <div><p class="eyebrow" style="color:#cfe3e0">{e(t['today_eyebrow'])}</p><h2 id="today-h">{t['today_h']}</h2></div>
    <div><p>{e(t['today_p'])}</p><p class="marker"><span class="buoy" aria-hidden="true"></span>{e(t['today_marker'])}</p></div>
  </div>
</section>

<section id="pakalpojumi" aria-labelledby="svc-h">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">{e(t['nav'][3][1])}</p><h2 id="svc-h">{t['svc_h']}</h2><p>{e(t['svc_p'])}</p></div>
    <ul class="services" role="list">{svcs}</ul>
  </div>
</section>

<section id="rekviziti" aria-labelledby="det-h">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow">{e(t['nav'][4][1])}</p><h2 id="det-h">{t['det_h']}</h2><p>{e(t['det_p'])}</p></div>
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
    <span>© 2026 {e(CO['legal'])}. {e(t['foot_rights'])}</span>
    <span><a href="{tel(CO['duty'])}">{e(t['duty'][0])}: {CO['duty']}</a></span>
    <p class="credits">{credits}</p>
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
