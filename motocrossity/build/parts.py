# Piezas comunes: cabecera, pie, iconos y datos reales de Motocrossity
BOOK = "https://book.racefacer.com/es/motocrossity"
VOUCHERS = "https://vouchers.racefacer.com/motocrossity/c/bonos"
TEL = "+34652600848"
TEL_TXT = "652 600 848"
MAIL = "info@motocrossity.com"
ADDR = "Av. Premios Nobel, 5 · Local A28"
CITY = "28850 Torrejón de Ardoz, Madrid"
MAPS = "https://www.google.com/maps/search/?api=1&query=Motocrossity+Av.+Premios+Nobel+5+Torrej%C3%B3n+de+Ardoz"
MAP_EMBED = "https://maps.google.com/maps?q=Motocrossity%2C%20Av.%20Premios%20Nobel%205%2C%2028850%20Torrej%C3%B3n%20de%20Ardoz&z=15&output=embed"
IG = "https://www.instagram.com/motocrossity/"
TT = "https://www.tiktok.com/@motocrossity"
FB = "https://www.facebook.com/profile.php?id=61570858515131"

HOURS = [("Lunes", 1, "16:00 – 21:00h"), ("Martes", 2, "16:00 – 21:00h"), ("Miércoles", 3, "16:00 – 21:00h"),
         ("Jueves", 4, "16:00 – 21:00h"), ("Viernes", 5, "16:00 – 21:00h"), ("Sábado", 6, "12:00 – 22:00h"),
         ("Domingo", 0, "12:00 – 21:00h")]

I = {
 "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/></svg>',
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
 "clock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg>',
 "arrow": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "left": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 18l-6-6 6-6"/></svg>',
 "right": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18l6-6-6-6"/></svg>',
 "x": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M18 6 6 18M6 6l12 12"/></svg>',
 "cal": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
 "gift": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12v10H4V12M2 7h20v5H2zM12 22V7M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7zM12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"/></svg>',
 "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>',
 "users": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/></svg>',
 "trophy": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 21h8M12 17v4M7 4h10v5a5 5 0 0 1-10 0V4zM17 5h3v2a3 3 0 0 1-3 3M7 5H4v2a3 3 0 0 0 3 3"/></svg>',
 "food": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 2v7a3 3 0 0 0 3 3v10M9 2v7a3 3 0 0 1-3 3M6 2v5M18 22V2c-2.5 1-4 3.5-4 7v4h4"/></svg>',
 "screen": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/></svg>',
 "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M13 2 3 14h9l-1 8 10-12h-9z"/></svg>',
 "leaf": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 20A7 7 0 0 1 4 13c0-6 6-10 16-10 0 10-4 16-10 16zM4 21c3-5 6-7 10-9"/></svg>',
 "ig": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="2" width="20" height="20" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "tt": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 5.8A4.3 4.3 0 0 1 15.5 3h-3.1v12.4a2.6 2.6 0 1 1-2.6-2.6c.3 0 .5 0 .8.1V9.7a5.8 5.8 0 1 0 5 5.7V9.1a7.4 7.4 0 0 0 4.3 1.4V7.4a4.3 4.3 0 0 1-3.3-1.6z"/></svg>',
 "fb": '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M14 8V6.1c0-.9.2-1.4 1.6-1.4H17V1.2A23 23 0 0 0 14.6 1C12 1 10.3 2.6 10.3 5.4V8H7.5v3.6h2.8V23H14V11.6h2.9l.4-3.6z"/></svg>',
}

NAV = [("tarifas.html", "Tandas y precios"), ("motos.html", "Motos"), ("academy.html", "Academy"),
       ("eventos.html", "Eventos"), ("tuna-time.html", "Tuna Time"), ("faqs.html", "FAQs"), ("contacto.html", "Contacto")]


def head(title, desc, page):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#111214">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/video-23.webp">
<meta property="og:locale" content="es_ES">
<link rel="icon" href="img/favicon.webp" type="image/webp">
<link rel="apple-touch-icon" href="img/favicon-apple.webp">
<link rel="preload" href="fonts/barlow-condensed-latin-800-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/barlow-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<meta name="robots" content="noindex, nofollow">
<link rel="stylesheet" href="css/style.css">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"SportsActivityLocation","name":"Motocrossity","description":"Circuito indoor de motocross eléctrico en Torrejón de Ardoz (Madrid)","telephone":"{TEL}","email":"{MAIL}","url":"https://www.motocrossity.com/","address":{{"@type":"PostalAddress","streetAddress":"Av. Premios Nobel, 5, Local A28","postalCode":"28850","addressLocality":"Torrejón de Ardoz","addressRegion":"Madrid","addressCountry":"ES"}},"openingHoursSpecification":[{{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"16:00","closes":"21:00"}},{{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"12:00","closes":"22:00"}},{{"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"12:00","closes":"21:00"}}],"sameAs":["{IG}","{TT}","{FB}"]}}</script>
</head>
<body>
<div class="topbar"><div class="wrap">
  <div class="tb-left"><span class="status"><i></i><b>Horario de hoy</b></span><span class="tb-hide-m">Torrejón de Ardoz · A 20 min de Madrid</span></div>
  <div class="tb-right"><a href="tel:{TEL}">Tel. {TEL_TXT}</a><a href="mailto:{MAIL}">{MAIL}</a></div>
</div></div>
<header class="header"><div class="wrap">
  <a class="logo" href="index.html" aria-label="Motocrossity, inicio"><img src="img/logo-motocrossity-black-1e25202e.webp" alt="Motocrossity" width="200" height="50"></a>
  <nav class="nav" aria-label="Principal">{"".join(f'<a href="{h}"{" class=active" if h==page else ""}>{t}</a>' for h,t in NAV)}</nav>
  <div class="h-actions">
    <a class="btn btn--ghost h-call" href="tel:{TEL}">{I["phone"]}{TEL_TXT}</a>
    <a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener">Reservar</a>
    <button class="burger" aria-label="Abrir menú" aria-expanded="false"><span></span></button>
  </div>
</div></header>
<nav class="mnav" aria-label="Menú móvil">
  <a class="ml" href="index.html">Inicio</a>
  {"".join(f'<a class="ml" href="{h}">{t}</a>' for h,t in NAV)}
  <a class="ml" href="nosotros.html">Sobre nosotros</a>
  <div class="mnav-info"><p><strong>{ADDR}</strong><br>{CITY}</p><p>Lunes a viernes 16:00 – 21:00h<br>Sábado 12:00 – 22:00h · Domingo 12:00 – 21:00h</p></div>
  <div class="btns"><a class="btn btn--ghost" href="tel:{TEL}">Llamar</a><a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener">Reservar</a></div>
</nav>
<main>
'''


def foot():
    hours = "".join(f'<li><span>{d}</span><span>{h}</span></li>' for d, _, h in HOURS)
    return f'''</main>
<footer class="footer"><div class="wrap">
  <div class="f-big" aria-hidden="true">E-asy riding</div>
  <div class="f-grid">
    <div class="f-logo"><img src="img/logo-motocrossity-white-1c1c670d.webp" alt="Motocrossity" width="200" height="50" loading="lazy">
      <p>El primer circuito de motocross urbano del mundo.</p>
      <div class="social"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{I["ig"]}</a><a href="{TT}" target="_blank" rel="noopener" aria-label="TikTok">{I["tt"]}</a><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{I["fb"]}</a></div>
    </div>
    <div><h4>E-Motocross</h4><ul><li><a href="tarifas.html">Tandas y precios</a></li><li><a href="tarifas.html#bonos">Bonos regalo</a></li><li><a href="motos.html">Nuestras motos</a></li><li><a href="index.html#pistas">Las pistas</a></li><li><a href="academy.html">Academy</a></li><li><a href="academy.html#federados">Federados</a></li></ul></div>
    <div><h4>Motocrossity</h4><ul><li><a href="eventos.html">Eventos y empresas</a></li><li><a href="tuna-time.html">Restaurante Tuna Time</a></li><li><a href="nosotros.html">Sobre nosotros</a></li><li><a href="faqs.html">Preguntas frecuentes</a></li><li><a href="faqs.html#seguro">Seguro de accidentes</a></li><li><a href="contacto.html">Contacto</a></li></ul></div>
    <div><h4>Horarios</h4><ul class="f-hours">{hours}</ul>
      <p style="margin-top:16px"><a href="{MAPS}" target="_blank" rel="noopener">{ADDR}<br>{CITY}</a><br><a href="tel:{TEL}">Tel. {TEL_TXT}</a> · <a href="mailto:{MAIL}">{MAIL}</a></p></div>
  </div>
  <div class="f-bottom"><span>© <span class="year">2026</span> Motocrossity. Todos los derechos reservados.</span>
    <nav><a href="https://www.motocrossity.com/aviso-legal/">Aviso legal</a><a href="https://www.motocrossity.com/politica-privacidad/">Privacidad</a><a href="https://www.motocrossity.com/politica-cookies/">Cookies</a><a href="https://www.motocrossity.com/terminos-condiciones/">Términos y condiciones</a><a href="https://www.motocrossity.com/subvenciones/">Subvenciones</a></nav></div>
</div></footer>
<div class="mbar">
  <a href="tel:{TEL}">{I["phone"]}Llamar</a>
  <a href="{MAPS}" target="_blank" rel="noopener">{I["pin"]}Cómo llegar</a>
  <a class="go" href="{BOOK}" target="_blank" rel="noopener">{I["cal"]}Reservar</a>
</div>
<script src="js/main.js" defer></script>
</body>
</html>
'''


def phero(img, title, text, crumb):
    return f'''<section class="phero"><img src="img/{img}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="index.html">Inicio</a><span>/</span>{crumb}</div>
<h1>{title}</h1><p>{text}</p></div></section>'''


def cta(title, text, img="video-27.webp"):
    return f'''<section class="cta"><div class="wrap">
<div><h2>{title}</h2><p>{text}</p></div>
<div class="btns"><a class="btn btn--dark" href="{BOOK}" target="_blank" rel="noopener">{I["cal"]}Reservar online</a><a class="btn btn--ghost" href="tel:{TEL}">{I["phone"]}{TEL_TXT}</a></div>
</div></section>'''


# Precio "desde" de cada día (tarifas de la web actual: miércoles Rider Day 17,99€; L-M-J 19,99€; V-S-D 23,99€)
DAY_PRICE = {1: "19,99€", 2: "19,99€", 3: "17,99€", 4: "19,99€", 5: "23,99€", 6: "23,99€", 0: "23,99€"}
DAY_SHORT = {"Lunes": "Lun", "Martes": "Mar", "Miércoles": "Mié", "Jueves": "Jue", "Viernes": "Vie", "Sábado": "Sáb", "Domingo": "Dom"}


def visit():
    days = "".join(f'<button class="day{" on" if n==1 else ""}" type="button" data-d="{n}" data-name="{d}" data-h="{h}" data-p="{DAY_PRICE[n]}" aria-pressed="{"true" if n==1 else "false"}">{DAY_SHORT[d]}</button>' for d, n, h in HOURS)
    return f'''<section class="sec" id="visitanos"><div class="wrap">
<div class="sec-head rv"><span class="eyebrow">Reserva</span><h2>Elige tu <span class="hl">día</span></h2>
<p class="lead">Mira el horario y el precio. La hora y las plazas libres, en la reserva online.</p></div>
<div class="planner">
  <div class="pl-card rv" data-planner>
    <span class="status pl-status"><i></i><b>Horario de hoy</b></span>
    <div class="days" aria-label="Día de la semana">{days}</div>
    <div class="pl-day"><span class="pl-name">Lunes</span><span class="pl-today">Hoy</span><span class="pl-rd">Rider Day</span></div>
    <div class="pl-info">
      <div>{I["clock"]}<small>Horario</small><strong class="pl-h">16:00 – 21:00h</strong></div>
      <div>{I["bolt"]}<small>Tandas desde</small><strong class="pl-p">19,99€</strong></div>
    </div>
    <a class="btn btn--primary btn--block" href="{BOOK}" target="_blank" rel="noopener">{I["cal"]}Ver horas libres</a>
    <p class="pl-note">¿Grupo de 15 o más? <a href="contacto.html">Pide precio especial</a> · <a href="tarifas.html">Todas las tarifas</a></p>
  </div>
  <div class="pl-side rv">
    <ul class="pl-contact">
      <li><a href="{MAPS}" target="_blank" rel="noopener">{I["pin"]}<span><small>Dirección</small>{ADDR}<br>{CITY}</span></a></li>
      <li><a href="tel:{TEL}">{I["phone"]}<span><small>Teléfono</small>{TEL_TXT}</span></a></li>
      <li><a href="mailto:{MAIL}">{I["mail"]}<span><small>Email</small>{MAIL}</span></a></li>
    </ul>
    <div class="map"><iframe src="{MAP_EMBED}" loading="lazy" title="Mapa de Motocrossity en Torrejón de Ardoz" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
    <a class="btn btn--dark btn--block" href="{MAPS}" target="_blank" rel="noopener">{I["pin"]}Cómo llegar</a>
  </div>
</div></div></section>'''


PARTNER_LOGOS = ["oneal.svg", "dunlop.svg", "stark-future.svg", "logo-monster.webp", "repsol-logo-2.webp", "living.svg", "oasiz.svg", "seakings.svg", "tuna-time.svg"]


def partners():
    imgs = "".join(f'<img src="img/{l}" alt="{l.split(".")[0].replace("-", " ")}" loading="lazy">' for l in PARTNER_LOGOS)
    return f'<section class="partners" aria-label="Nuestros partners"><div class="marquee">{imgs}{imgs}</div></section>'


# Flota (datos de la web actual)
BIKES = [
 dict(n="Stark Varg", lvl="Experto", c="exp", f="exp", img="stark-varg-l.webp", age="+16", w="118 kg", p="80 CV",
      pl="Potencia", seat="947 mm", dim="2350 × 1200 mm", pw="50 – 100 kW"),
 dict(n="Talaria Sting Pro", lvl="Experto", c="exp", f="exp", img="talaria-sting-pro-l.webp", age="+15", w="76 kg", p="13,4 kW",
      pl="Potencia máx.", seat="840 mm", dim="1880 × 1088 mm", pw="5,5 – 13,4 kW"),
 dict(n="Eride Pro SS", lvl="Intermedio", c="", f="int", img="eride-pro-ss-edited.webp", age="+14", w="65 kg", p="8 kW",
      pl="Potencia máx.", seat="840 mm", dim="1890 × 1155 mm", pw="4 – 8 kW"),
 dict(n="Talaria Sting R", lvl="Todos", c="", f="int", img="talaria-sting-r-3.webp", age="+14", w="65 kg", p="8 kW", pl="Potencia máx."),
 dict(n="Talaria XXX", lvl="Todos", c="", f="ini", img="talaria-xxx.webp", age="+11", w="53 kg", p="6 kW", pl="Potencia máx."),
 dict(n="Eride Pro Mini", lvl="Junior", c="jun", f="ini jun", img="eride-pro-mini-edited.webp", age="9 – 14", w="35 kg", p="1,5 kW",
      pl="Potencia", seat="640 mm", dim="1350 × 845 mm", pw="1,5 kW"),
 dict(n="Torrot MX2", lvl="Junior", c="jun", f="jun", img="torrot.webp", age="6 – 10", w="36 kg", p="1,5 kW", pl="Potencia"),
]


def bike_card(b):
    return f'''<article class="bike"><div class="bike-img"><img src="img/{b["img"]}" alt="Moto eléctrica {b["n"]}" loading="lazy"></div>
<div class="bike-body"><span class="lvl {b["c"]}">Nivel {b["lvl"]}</span><h3>{b["n"]}</h3>
<div class="specs"><div><span>Edad</span><strong>{b["age"]}</strong></div><div><span>Peso</span><strong>{b["w"]}</strong></div><div><span>{b["pl"]}</span><strong>{b["p"]}</strong></div></div></div></article>'''


def bikes_slider(title_html, lead, light=True):
    cards = "".join(bike_card(b) for b in BIKES)
    return f'''<section class="sec {"sec--white" if light else ""}" id="motos"><div class="wrap" data-slider>
<div class="head-row"><div class="sec-head rv"><span class="eyebrow">Nuestras motos</span><h2>{title_html}</h2><p class="lead">{lead}</p></div>
<div class="slider-nav"><button data-dir="prev" aria-label="Anterior">{I["left"]}</button><button data-dir="next" aria-label="Siguiente">{I["right"]}</button></div></div>
<div class="bikes">{cards}</div>
<p style="margin-top:22px"><a class="btn btn--dark" href="motos.html">Ver fichas completas {I["arrow"]}</a></p>
</div></section>'''
