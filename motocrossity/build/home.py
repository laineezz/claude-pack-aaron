from parts import *


def level(num, name, for_, track, bike, fmt, price, unit, cta_txt, href, cls=""):
    t = 'target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f'''<article class="level {cls} rv"><span class="lv-num">{num}</span><h3>{name}</h3><p class="lv-for">{for_}</p>
<dl><div><dt>Pista</dt><dd>{track}</dd></div><div><dt>Moto</dt><dd>{bike}</dd></div><div><dt>Formato</dt><dd>{fmt}</dd></div></dl>
<div class="price"><div><small>Desde</small><strong>{price}</strong>{unit}</div><a class="btn btn--primary" href="{href}" {t}>{cta_txt}</a></div></article>'''


def track(stats, title, text, photo, alt):
    st = "".join(f'<div><strong>{a}</strong><span>{b}</span></div>' for a, b in stats)
    return f'''<div class="track"><div class="photo"><img src="img/{photo}" alt="{alt}" loading="lazy"></div>
<div><h3 style="font-size:2.6rem">{title}</h3><p class="muted">{text}</p><div class="stats">{st}</div>
<a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener">Reservar tanda</a></div></div>'''


def how(icon, title, text):
    return f'<div class="how-step rv"><span class="ico">{I[icon]}</span><h3>{title}</h3><p>{text}</p></div>'


PLAY = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M7 4v16l13-8z"/></svg>'


def page():
    gal = [("galria-motocrossity-n-03.webp", "Pilotos celebrando en la pista", "tall"), ("motocrossity_136.webp", "Grupo de pilotos con sus motos", "wide"),
           ("video-19.webp", "Piloto en pleno salto", ""), ("video-17.webp", "Piloto saludando en la pista", ""),
           ("video-3.webp", "Recepción y lounge de Motocrossity", "wide"), ("galeria-motocrossity-n-01.webp", "Piloto junto a la flota de motos", ""),
           ("galria-motocrossity-n-06.webp", "Evento en Motocrossity", "wide"), ("video-16.webp", "Piloto preparándose para salir", "mw")]
    gal_html = "".join(f'<a class="{c}" href="img/{f}"><img src="img/{f}" alt="{a}" loading="lazy"></a>' for f, a, c in gal)

    return head("Motocrossity · Circuito indoor de motocross eléctrico en Madrid (Torrejón de Ardoz)",
                "El primer circuito de motocross urbano del mundo. Motos eléctricas, monitores y equipo incluido. Sin experiencia previa, desde 6 años. Torrejón de Ardoz, a 20 min de Madrid.", "index.html") + f'''
<section class="hero">
  <div class="hero-grid">
    <div class="hero-media">
      <img src="img/video-13.webp" alt="Pilotos en la pista indoor de Motocrossity" fetchpriority="high">
      <video muted loop playsinline preload="none" poster="img/video-13.webp" data-d="video/hero-loop.mp4" data-m="video/hero-loop-m.mp4" aria-hidden="true"></video>
      <span class="live"><i></i>Torrejón de Ardoz · Madrid</span>
      <span class="hero-price"><small>Tandas desde</small>17,99€</span>
    </div>
    <div class="hero-text">
      <span class="eyebrow">Seguro · Eléctrico · Emocionante</span>
      <h1>Motocross<br><span class="hl">sin salir</span><br>de Madrid</h1>
      <p class="hero-sub">El primer circuito de motocross urbano del mundo. Sin experiencia y con todo el equipo incluido.</p>
      <div class="btns"><a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener">{I["cal"]}Reserva tu tanda</a><a class="btn btn--ghost" href="#niveles">Ver precios</a></div>
    </div>
  </div>
  <div class="hero-facts">
    <div><strong>Equipo incluido</strong><span>moto, casco y protecciones</span></div>
    <div><strong>+6 años</strong><span>motos para peques y adultos</span></div>
    <div><strong>Eléctrico</strong><span>cero emisiones</span></div>
    <div><strong>20 min</strong><span>desde Madrid</span></div>
  </div>
</section>

{partners()}

<section class="sec" id="niveles"><div class="wrap">
  <div class="head-row"><div class="sec-head rv"><span class="eyebrow">Elige y reserva</span><h2>¿Has montado <span class="hl">alguna vez?</span></h2><p class="lead">Elige tu nivel: moto, casco y protecciones incluidos.</p></div>
  <a class="btn btn--ghost" href="tarifas.html">Todas las tarifas {I["arrow"]}</a></div>
  <div class="levels">
    {level("01 · Nunca has montado", "Principiantes", "Aprende con los monitores", "Cero / Principal", "E Ride Pro", "Briefing + 15 min", "25,50€", "", "Reservar", BOOK)}
    {level("02 · Ya has montado", "Intermedio", "Compite por el mejor tiempo", "Principal", "E Ride Pro", "Briefing + 10 min", "17,99€", "", "Reservar", BOOK)}
    {level("03 · Motocross o enduro", "Expertos", "Compite por el mejor tiempo", "Principal", "Stark Varg o E Ride Pro", "Briefing + 10 min", "21,99€", "", "Reservar", BOOK)}
    {level("Escuela", "Academy", "Método Jorge Zaragoza", "Cero / Principal", "E Ride Pro o Stark Varg", "1 o 2 clases / semana", "139€", '<small style="display:inline;margin-left:4px">/ mes</small>', "Ver", "academy.html", "dark-card")}
  </div>
</div></section>

<section class="promo"><img src="img/video-25.webp" alt="" loading="lazy"><div class="wrap"><div class="promo-in rv">
  <div><span class="eyebrow" style="color:#fff">Todos los miércoles</span><h2>Rider Day</h2><p>El mejor precio de la semana.</p>
  <div class="btns" style="margin-top:20px"><a class="btn btn--dark" href="{BOOK}" target="_blank" rel="noopener">Reservar miércoles</a><a class="btn btn--ghost" href="tarifas.html">Ver precios</a></div></div>
  <div class="big"><small>Tandas desde</small>17,99€</div>
</div></div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head rv"><span class="eyebrow">Cómo funciona</span><h2>De cero a la pista <span class="hl">en 4 pasos</span></h2></div>
  <div class="how">
    {how("cal", "Reserva", "Elige día y hora online.")}
    {how("users", "Briefing", "5 minutos con un monitor.")}
    {how("shield", "Equípate", "Casco y protecciones O'Neal.")}
    {how("bolt", "¡A rodar!", "10 o 15 minutos de pista.")}
  </div>
</div></section>

<section class="sec sec--dark dark"><div class="wrap split">
  <div class="rv"><span class="eyebrow">Míralo en acción</span><h2>Así se vive <span class="hl">una tanda</span></h2>
  <p class="lead">Pista, saltos y salidas reales en Motocrossity.</p></div>
  <button class="vid rv" data-video="video/hero.mp4" aria-label="Ver vídeo de Motocrossity"><img src="img/video-29.webp" alt="Vista desde la moto en la pista" loading="lazy"><span class="play">{PLAY}</span><span class="vid-l">Ver vídeo · 0:31</span></button>
</div></section>
<div class="vmodal" role="dialog" aria-label="Vídeo"><button class="x" aria-label="Cerrar">{I["x"]}</button><video controls playsinline preload="none"></video></div>

{bikes_slider('Elige tu <span class="hl">moto</span>', "Automáticas y con frenos en las manos.")}

<section class="sec sec--dark dark" id="pistas"><div class="wrap">
  <div class="sec-head rv"><span class="eyebrow">Las pistas</span><h2>Un circuito, <span class="hl">tres pistas</span></h2></div>
  <div data-tabs>
    <div class="tabs" role="tablist"><button class="tab on" role="tab" aria-selected="true">Principal</button><button class="tab" role="tab" aria-selected="false">Cero</button><button class="tab" role="tab" aria-selected="false">Junior</button></div>
    <div class="panel on">{track([("2","Saltos"),("12","Peraltes"),("4","Dubies")], "Pista Principal", "Para amateurs, expertos y Academy.", "galria-motocrossity-n-05.webp", "Pista Principal vista desde arriba")}</div>
    <div class="panel">{track([("Plana","Pista"),("Abiertos","Peraltes"),("Cerrada","Zona")], "Pista Cero", "Para tu primera vez en moto.", "video-1.webp", "Pista de iniciación")}</div>
    <div class="panel">{track([("1.000","Metros"),("20","Saltos"),("1","Zona niños")], "Pista Junior", "Para los más pequeños, siempre con marshalls.", "galria-motocrossity-n-08.webp", "Pilotos junior en la pista")}</div>
  </div>
</div></section>

<section class="band"><img src="img/video-23.webp" alt="Pilotos en la salida de la pista indoor" loading="lazy"><div class="wrap rv">
  <span class="eyebrow" style="color:#fff">Llueva o truene</span>
  <h2>Pista cubierta,<br><span class="hl">de lunes a domingo</span></h2>
  <p>Rueda todo el año, haga el tiempo que haga.</p>
  <div class="btns" style="margin-top:22px"><a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener">Reservar tanda</a><a class="btn btn--ghost" href="#visitanos">Horarios</a></div>
</div></section>

<section class="sec" id="bonos"><div class="wrap">
  <div class="sec-head rv"><span class="eyebrow">Tarjetas regalo</span><h2>Regala <span class="hl">adrenalina</span></h2><p class="lead">Saldo digital para usar en una o varias veces. Válido 4 meses.</p></div>
  <div class="grid g3">
    <div class="bono rv"><div class="bn-name">Bono Rider 60</div><span class="bn-gift">+10€ de regalo</span><div class="bn-price"><strong>50€</strong><span>= 60€ de saldo</span></div><p>Para dos tandas.</p><a class="btn btn--ghost btn--block" href="{VOUCHERS}" target="_blank" rel="noopener">{I["gift"]}Comprar</a></div>
    <div class="bono hot rv"><div class="bn-name">Bono Crew 100</div><span class="bn-gift">+20€ de regalo</span><div class="bn-price"><strong>80€</strong><span>= 100€ de saldo</span></div><p>Para ir con tus colegas.</p><a class="btn btn--primary btn--block" href="{VOUCHERS}" target="_blank" rel="noopener">{I["gift"]}Comprar</a></div>
    <div class="photo rv" style="min-height:280px"><img src="img/galria-motocrossity-n-07.webp" alt="Grupo de amigos en Motocrossity" loading="lazy"></div>
  </div>
</div></section>

<section class="sec sec--dark dark"><div class="wrap split">
  <div class="photo rv" style="aspect-ratio:4/5"><img src="img/video-21.webp" alt="Entrega de premios en un evento de Motocrossity" loading="lazy" style="object-position:60% center"><span class="tag">Grupos y empresas</span></div>
  <div class="rv"><span class="eyebrow">Eventos</span><h2>Tu evento, <span class="hl">a todo gas</span></h2>
    <p class="lead">Teambuilding, incentivos y celebraciones.</p>
    <ul class="ticks" style="margin-top:22px"><li>Carreras con trofeos</li><li>Catering Tuna Time</li><li>Sala de conferencias</li></ul>
    <div class="btns"><a class="btn btn--primary" href="eventos.html">Organizar evento</a><a class="btn btn--ghost" href="docs/tarifas-eventos.pdf" target="_blank">Tarifas (PDF)</a></div>
    <p class="muted" style="margin:30px 0 8px;font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;font-weight:600">Nuestros partners</p>
    <div class="logos-row"><img src="img/tuna-time-white.svg" alt="Tuna Time" loading="lazy"><img src="img/oasiz-white.svg" alt="Oasiz" loading="lazy"><img src="img/msport-white.svg" alt="MSport" loading="lazy"></div>
  </div>
</div></section>

<section class="sec sec--white"><div class="wrap">
  <div class="sec-head rv"><span class="eyebrow">Además</span><h2>Mucho más que <span class="hl">una pista</span></h2></div>
  <div class="grid g3">
    <a class="svc rv" href="tuna-time.html"><img src="img/carmine-1.webp" alt="Chef de Tuna Time preparando platos" loading="lazy"><div class="svc-in"><h3>Tuna Time</h3><p>Street food del chef Carmine Bavuso.</p><span class="more">Ver la carta {I["arrow"]}</span></div></a>
    <a class="svc rv" href="motos.html#equipacion"><img src="img/guardaropa.webp" alt="Equipaciones O'Neal en Motocrossity" loading="lazy"><div class="svc-in"><h3>Equipaciones</h3><p>Equipo O'Neal de la XS a la XL.</p><span class="more">Ver equipo {I["arrow"]}</span></div></a>
    <a class="svc rv" href="academy.html"><img src="img/jorge-motos.webp" alt="Jorge Zaragoza con una moto eléctrica" loading="lazy"><div class="svc-in"><h3>Academy</h3><p>Con el campeón del mundo Jorge Zaragoza.</p><span class="more">Conocer {I["arrow"]}</span></div></a>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="head-row"><div class="sec-head rv"><span class="eyebrow">Galería</span><h2>Vive <span class="hl">Motocrossity</span></h2></div>
  <a class="btn btn--ghost" href="{IG}" target="_blank" rel="noopener">{I["ig"]}@motocrossity</a></div>
  <div class="gallery rv">{gal_html}</div>
</div></section>
<div class="lb" role="dialog" aria-label="Foto ampliada"><button class="x" aria-label="Cerrar">{I["x"]}</button><button class="pv" aria-label="Anterior">{I["left"]}</button><img alt=""><button class="nx" aria-label="Siguiente">{I["right"]}</button></div>

<section class="sec sec--white"><div class="wrap split" style="align-items:start">
  <div class="rv"><span class="eyebrow">Dudas rápidas</span><h2>Antes de <span class="hl">venir</span></h2>
  <p class="lead">Lo que más nos preguntan.</p>
  <div class="btns" style="margin-top:22px"><a class="btn btn--ghost" href="faqs.html">Todas las preguntas {I["arrow"]}</a><a class="btn btn--primary" href="tel:{TEL}">{I["phone"]}{TEL_TXT}</a></div></div>
  <div class="rv">
    <details class="acc" open><summary>¿Necesito haber hecho motocross antes?</summary><div class="acc-b"><p>Para nada. Antes de recibir tu moto verás un vídeo briefing en el que explicamos cómo posicionarte en la moto y las reglas de la pista.</p></div></details>
    <details class="acc"><summary>¿Hay que saber cambiar las marchas?</summary><div class="acc-b"><p>No. Todas nuestras motos son automáticas y tienen los frenos en las manos, igual que tu bici de toda la vida.</p></div></details>
    <details class="acc"><summary>¿Puedo llevar a mi hij@?</summary><div class="acc-b"><p>Por supuesto. Tenemos motos para que disfruten de este deporte desde los 6 años, con la atención especial de nuestros marshalls en todo momento.</p></div></details>
    <details class="acc"><summary>¿Es segura la experiencia?</summary><div class="acc-b"><p>La potencia de nuestras motos es regulable y la adaptamos a tu nivel. Además te prestamos toda la equipación de piloto necesaria.</p></div></details>
    <details class="acc"><summary>¿Puedo ir y no montar?</summary><div class="acc-b"><p>Desde luego. Tenemos pantallas con carreras todo el día, cronometraje, ambiente racing y hasta un simulador de motocross.</p></div></details>
  </div>
</div></section>

{visit()}
{cta("¿Listo para tu primera tanda?", "Moto, equipo y monitores incluidos.")}
''' + foot()
