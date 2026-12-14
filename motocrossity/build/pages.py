from parts import *


def ext(href):
    return 'target="_blank" rel="noopener"' if href.startswith("http") else ""


# ---------------- TARIFAS ----------------
def ptable(cols, rows, note=""):
    th = "".join(f"<th>{c}</th>" for c in cols)
    tr = ""
    for r in rows:
        tr += "<tr>" + "".join(f'<td{" class=na" if v=="N/D" else ""}>{v}</td>' for v in r) + "</tr>"
    return f'<table class="ptable"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>{note}'


def pdesc(items, cta_txt="Reservar tanda"):
    dl = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in items)
    return f'<div class="pdesc"><h3>Descripción</h3><dl>{dl}</dl><a class="btn btn--primary btn--block" href="{BOOK}" target="_blank" rel="noopener">{I["cal"]}{cta_txt}</a></div>'


WED = '<small>Rider Day</small>Miércoles'
LMJ = "Lunes, martes y jueves"
VSD = "Viernes, sábado y domingo"


def tarifas():
    t_ini = ptable(["Tarifa", "Niños", "Adultos"], [[WED, "N/D", "25,50€"], [LMJ, "N/D", "27,00€"], [VSD, "N/D", "29,59€"], ["Clases privadas", "59,99€", "59,99€"]])
    t_int = ptable(["Tarifa", "Niños", "Adultos"], [[WED, "17,99€", "21,99€"], [LMJ, "19,99€", "24,99€"], [VSD, "23,99€", "27,99€"]])
    t_exp = ptable(["Tarifa", "E Ride Pro", "Stark"], [[WED, "21,99€", "28,99€"], [LMJ, "24,99€", "32,99€"], [VSD, "27,99€", "35,99€"], ["Clases privadas", "59,99€", "59,99€"]])
    t_pro = ptable(["Promoción", "Niños", "Adultos"], [["<small>Jueves a domingo</small>Tanda Intermedio + Menú", "N/D", "29,90€"]])
    d_ini = pdesc([("Nivel", "Para los que nunca han montado en moto"), ("Edad", "Niños: 9-15 años · Adultos: +16 años"), ("Pista", "Cero y Principal"), ("Formato", "5 min de briefing · 15 min de pista"), ("Moto", "E Ride Pro"), ("Objetivo", "Aprende con nuestros monitores")])
    d_int = pdesc([("Nivel", "Para los peques que han montado en moto"), ("Edad", "Niñ@s: 9-15 años · Adultos: +16 años"), ("Pista", "Principal"), ("Formato", "5 min de briefing · 10 min en la pista"), ("Moto", "E Ride Pro"), ("Objetivo", "Compite por el mejor tiempo")])
    d_exp = pdesc([("Nivel", "Para los que ya han hecho motocross o enduro"), ("Edad", "+15"), ("Pista", "Principal"), ("Formato", "5 min de briefing · 10 min en la pista"), ("Moto", "Talaria"), ("Objetivo", "Compite por el mejor tiempo")])
    d_pro = pdesc([("Nivel", "Intermedio o Experto"), ("Edad", "+9 años o +140 cm de altura"), ("Pista", "Principal"), ("Formato", "Tanda"), ("Moto", "E Ride Pro o Stark Future")], "Reservar promoción")
    panels = [(t_ini, d_ini), (t_int, d_int), (t_exp, d_exp), (t_pro, d_pro)]
    ph = "".join(f'<div class="panel{" on" if i==0 else ""}"><div class="price-wrap"><div>{t}</div>{d}</div></div>' for i, (t, d) in enumerate(panels))

    return head("Tandas y precios · Motocrossity", "Precios de las tandas de motocross eléctrico en Motocrossity: principiantes, intermedio, expertos, promociones, grupos y bonos regalo.", "tarifas.html") + \
        phero("video-25.webp", 'Tandas y <span class="hl">precios</span>', "Elige tu nivel y reserva online. Moto y equipo incluidos.", "Tandas y precios") + f'''
<section class="sec sec--white"><div class="wrap">
  <div class="sec-head rv"><span class="eyebrow">Tandas individuales</span><h2>Elige tu <span class="hl">nivel</span></h2><p class="lead">Los miércoles son Rider Day: el mejor precio de la semana.</p></div>
  <div data-tabs class="rv">
    <div class="tabs" role="tablist"><button class="tab on" role="tab">Principiantes</button><button class="tab" role="tab">Intermedio</button><button class="tab" role="tab">Expertos</button><button class="tab" role="tab">Promos</button></div>
    {ph}
  </div>
</div></section>

<section class="sec"><div class="wrap grid g3">
  <div class="feat rv"><span class="ico">{I["users"]}</span><div><h3>Tandas de grupos</h3><p>Precios especiales desde 15 personas.</p><p style="margin-top:14px"><a class="hl-t" href="contacto.html">Contacta con nosotros →</a></p></div></div>
  <div class="feat rv"><span class="ico">{I["trophy"]}</span><div><h3>Pilotos pros</h3><p>Paquetes por horas para entrenar en pista.</p><p style="margin-top:14px"><a class="hl-t" href="academy.html#federados">Más información →</a></p></div></div>
  <div class="feat rv"><span class="ico">{I["shield"]}</span><div><h3>Seguro de accidentes</h3><p>Seguro diario opcional por 7,90€.</p><p style="margin-top:14px"><a class="hl-t" href="faqs.html#seguro">Ver qué cubre →</a></p></div></div>
</div></section>

<section class="sec sec--alt" id="bonos"><div class="wrap split">
  <div class="photo rv" style="aspect-ratio:4/3"><img src="img/galeria-motocrossity-n-01.webp" alt="Pilotos en la pista de Motocrossity" loading="lazy"></div>
  <div class="rv"><span class="eyebrow">Bonos y tarjetas regalo</span><h2>Más saldo, <span class="hl">más tandas</span></h2>
  <p class="lead">Saldo 100% digital para usar en una o varias veces.</p>
  <div class="grid g2" style="margin-top:24px">
    <div class="bono"><div class="bn-name">Bono Rider 60</div><span class="bn-gift">10€ de regalo</span><div class="bn-price"><strong>50€</strong><span>60€ de acción</span></div><p>Para dos tandas. Válido 4 meses.</p><a class="btn btn--ghost btn--block" href="{VOUCHERS}" target="_blank" rel="noopener">Comprar</a></div>
    <div class="bono hot"><div class="bn-name">Bono Crew 100</div><span class="bn-gift">20€ de regalo</span><div class="bn-price"><strong>80€</strong><span>100€ de acción</span></div><p>Para ir con tus colegas. Válido 4 meses.</p><a class="btn btn--primary btn--block" href="{VOUCHERS}" target="_blank" rel="noopener">Comprar</a></div>
  </div></div>
</div></section>
{cta("Reserva tu tanda online", "Elige día y hora en un minuto.")}
''' + foot()


# ---------------- MOTOS ----------------
def motos():
    xl = ""
    for b in BIKES:
        if "seat" in b:
            xl += f'''<article class="bike-xl rv" data-lvl="{b["f"]}"><div class="bike-img"><img src="img/{b["img"]}" alt="Moto eléctrica {b["n"]}" loading="lazy"></div>
<div class="bx-body"><span class="lvl {b["c"]}">Nivel {b["lvl"]}</span>
<h3 style="margin-top:12px">{b["n"]}</h3>
<div class="sheet"><div><span>Edad</span><strong>{b["age"]}</strong></div><div><span>Peso</span><strong>{b["w"]}</strong></div><div><span>Potencia</span><strong>{b["pw"]}</strong></div>
<div><span>Motor</span><strong>Eléctrico</strong></div><div><span>Transmisión</span><strong>Automática</strong></div><div><span>Altura asiento</span><strong>{b["seat"]}</strong></div>
<div><span>Dimensiones</span><strong>{b["dim"]}</strong></div><div><span>Frenos</span><strong>De mano</strong></div><div><span>Marchas</span><strong>Sin embrague</strong></div></div>
<a class="btn btn--primary" href="{BOOK}" target="_blank" rel="noopener">Reservar con esta moto</a></div></article>'''
    rest = "".join(bike_card(b).replace('<article class="bike"', f'<article class="bike rv" data-lvl="{b["f"]}"', 1) for b in BIKES if "seat" not in b)
    return head("Nuestras motos eléctricas · Motocrossity", "Flota de motos eléctricas de motocross: Stark Varg, Talaria Sting Pro, Eride Pro SS, Eride Pro Mini, Talaria XXX, Talaria Sting R y Torrot MX2.", "motos.html") + \
        phero("video-7.webp", 'Nuestras <span class="hl">e-bikes</span>', "Automáticas, con frenos en las manos y potencia regulable. E-ASY RIDING!", "Motos") + f'''
<section class="sec sec--white"><div class="wrap">
  <div class="sec-head rv"><span class="eyebrow">Fichas técnicas</span><h2>Una moto para <span class="hl">cada nivel</span></h2>
  </div>
  <div class="filters"><button class="chip on" data-f="all">Todas</button><button class="chip" data-f="ini">Principiante</button><button class="chip" data-f="int">Intermedio</button><button class="chip" data-f="exp">Experto</button><button class="chip" data-f="jun">Junior</button></div>
  {xl}
  <div class="grid g3" style="margin-top:24px">{rest}</div>
</div></section>

<section class="sec" id="equipacion"><div class="wrap split">
  <div class="rv"><span class="eyebrow">Equipaciones O'Neal</span><h2>La seguridad <span class="hl">es lo primero</span></h2>
  <p class="lead">Casco, botas, peto, rodilleras, coderas, gafas, guantes y ropa O'Neal.</p>
  <ul class="ticks"><li>Tallas desde XS hasta XL</li><li>Todo incluido en tu tanda</li><li>Equipo revisado y listo para salir</li></ul>
  <img src="img/oneal.svg" alt="O'Neal" style="height:40px;margin-top:10px" loading="lazy"></div>
  <div class="photo rv" style="aspect-ratio:676/719"><img src="img/servicios-tienda-1.webp" alt="Equipaciones O'Neal colgadas en Motocrossity" loading="lazy"></div>
</div></section>

<section class="sec sec--alt"><div class="wrap">
  <div class="sec-head center rv"><span class="eyebrow">Partners</span><h2>Las mejores <span class="hl">marcas</span></h2>
  <p class="lead">Torrot, Talaria, Eride y Stark Varg.</p></div>
  <div class="photo rv" style="aspect-ratio:977/465"><img src="img/motos-partners.webp" alt="Flota de motos Motocrossity" loading="lazy"></div>
</div></section>
{cta("Elige moto y sal a la pista", "Te damos la moto ideal para tu nivel.")}
''' + foot()


# ---------------- ACADEMY ----------------
def academy():
    adv = [("bolt", "Más fácil de aprender", [("", "Sin embrague ni marchas. Aceleración suave.")]),
           ("shield", "Todo incluido", [("", "Moto y equipación premium.")]),
           ("screen", "Tecnología", [("", "Potencia ajustable a tu nivel.")]),
           ("leaf", "Cero emisiones", [("", "Sin humos y con menos ruido.")])]
    adv_html = "".join(f'<div class="feat rv"><span class="ico">{I[i]}</span><div><h3>{t}</h3>' + "".join(f'<p>{b}</p>' for a, b in l) + '</div></div>' for i, t, l in adv)

    fed = [("Pista indoor", "Cubierta y siempre en buen estado."),
           ("Motos", "5 modelos eléctricos listos para rodar."),
           ("Cerca de la ciudad", "A 20 minutos de Madrid."),
           ("Instalaciones profesionales", "Vestuarios, duchas y taller."),
           ("Equipación de seguridad", "Equipo O'Neal completo.")]
    fed_html = "".join(f'<div class="feat rv"><span class="ico">{I["right"]}</span><div><h3>{a}</h3><p>{b}</p></div></div>' for a, b in fed)

    return head("Academy · Escuela de motocross eléctrico · Motocrossity", "Aprende motocross con el método de Jorge Zaragoza, campeón del mundo de e-motocross. Sesión Cero 59€ y cursos desde 139€/mes.", "academy.html") + \
        phero("video-31.webp", 'Motocrossity <span class="hl">Academy</span>', "Aprende a montar con nosotros, a cualquier edad y nivel.", "Academy") + f'''
<section class="sec"><div class="wrap">
  <div class="sec-head rv"><span class="eyebrow">Por qué eléctrico</span><h2>Revolucionando el <span class="hl">motocross</span></h2>
  </div>
  <div class="grid g2">{adv_html}</div>
</div></section>

<section class="sec sec--alt"><div class="wrap person">
  <div class="photo rv"><img src="img/about-us-jorge-bg.webp" alt="Jorge Zaragoza, director de la escuela" loading="lazy" style="object-position:20% center"></div>
  <div class="rv"><span class="eyebrow">Metodología de nuestra academia</span><h2>Jorge <span class="hl">Zaragoza</span></h2>
  <p class="role">Director de la escuela · Campeón mundial de e-motocross</p>
  <p class="lead">Un método creado por un piloto profesional, con monitores que te acompañan paso a paso. Formación cercana, divertida y progresiva.</p></div>
</div></section>

<section class="sec"><div class="wrap split">
  <div><div class="sec-head rv"><span class="eyebrow">Tipología de clases</span><h2>Así es una <span class="hl">clase</span></h2></div>
  <div class="steps rv"><div class="step"><h4>Calentamiento</h4></div><div class="step"><h4>Entrenamiento</h4></div><div class="step"><h4>Tanda final</h4></div><div class="step"><h4>Vuelta a la calma</h4></div></div></div>
  <div class="info-card rv"><h3>Ejemplo de clase</h3><ul class="ticks teal-t" style="margin:0">
    <li>Calentamiento offbike · 5 min</li><li>3 vueltas de reconocimiento de pista</li><li>Colocación de los pies en recta y saltos · 10 min</li><li>Colocación de los pies en curva · 10 min</li><li>Juego con conos · 10 min</li><li>Tanda final de 4 vueltas</li><li>Estiramientos</li></ul></div>
</div></section>

<section class="sec sec--white" id="planes"><div class="wrap">
  <div class="sec-head center rv"><span class="eyebrow">Planes</span><h2>Empieza <span class="hl">hoy</span></h2><p class="lead">Moto adaptada al nivel y equipación completa incluidas.</p></div>
  <div class="grid g2" style="max-width:940px;margin:0 auto">
    <div class="plan rv"><div class="plan-h"><small>Nivel principiante</small><h3>Sesión Cero</h3><p>Para personas que quieran probar el método o rodar en moto por primera vez.</p></div>
      <div class="plan-b"><div class="plan-price">59€</div><dl><div><dt>Horario</dt><dd>Jueves a domingo</dd></div><div><dt>Tipo de clase</dt><dd>Individual</dd></div><div><dt>Entrenamientos</dt><dd>1 sesión</dd></div><div><dt>Duración</dt><dd>20 min</dd></div><div><dt>Incluye</dt><dd>Moto adaptada y equipación completa</dd></div></dl>
      <a class="btn btn--primary btn--block" href="{BOOK}" target="_blank" rel="noopener">Reservar</a></div></div>
    <div class="plan rv"><div class="plan-h"><small>Todos los niveles</small><h3>Curso trimestral</h3><p>Curso con sesión semanal adaptado a cualquier perfil, edad o nivel.</p></div>
      <div class="plan-b"><div class="plan-price">139€ <small>/ mes · 1x semana</small></div><p style="font:600 1.3rem/1.2 Oswald,sans-serif;margin:0 0 10px">239€ <small style="color:#77787d;font:500 .9rem Montserrat,sans-serif">/ mes · 2x semana</small></p>
      <dl><div><dt>Horario</dt><dd>Lunes a jueves · 18:00 o 19:00h</dd></div><div><dt>Tipo de clase</dt><dd>Grupos de máx. 8 pilotos</dd></div><div><dt>Duración</dt><dd>1 hora</dd></div><div><dt>Welcome Pack</dt><dd>Seguro anual y camiseta personalizada</dd></div></dl>
      <a class="btn btn--dark btn--block" href="https://www.motocrossity.com/academy/reserva/" target="_blank" rel="noopener">Pre-reservar plaza</a></div></div>
  </div>
</div></section>

<section class="band" id="federados"><img src="img/pista-federados.webp" alt="Pista indoor para federados vista desde arriba" loading="lazy"><div class="wrap rv">
  <span class="eyebrow" style="color:var(--teal)">Federados</span><h2>Llueva o truene, <span class="teal">de lunes a domingo</span></h2>
  <p>Sesiones de 1 o 2 horas con todo incluido. Pases diurnos y nocturnos con descuento.</p>
  <div class="btns" style="margin-top:20px"><a class="btn btn--primary" href="contacto.html">Contacta con nosotros</a></div>
</div></section>
<section class="sec"><div class="wrap grid g3">{fed_html}<div class="feat rv" style="background:var(--orange);border-color:var(--orange)"><span class="ico" style="background:#fff;color:var(--orange)">{I["phone"]}</span><div><h3>Pide tu pase</h3><p style="color:#fff">Llámanos y te lo preparamos.</p><p style="margin-top:12px"><a href="tel:{TEL}" style="font:600 1.3rem Oswald,sans-serif;color:#fff">{TEL_TXT}</a></p></div></div></div></section>
{cta("Te estamos esperando", "Empieza a formar parte de la familia Motocrossity Academy.", "jorge-motos.webp")}
''' + foot()


# ---------------- EVENTOS ----------------
def eventos():
    ev = [["<small>10:00 – 17:00h</small>Lunes – Martes", "34€", "31€", "12€", "10€"], ["<small>10:00 – 17:00h</small>Miércoles – Viernes", "32€", "29€", "11€", "9€"],
          ["<small>11:00 – 17:00h</small>Sábado – Domingo", "35€", "32€", "13€", "11€"], ["<small>17:00 – 22:00h</small>Sábado – Domingo", "37€", "34€", "15€", "13€"]]
    ex = [["<small>10:00 – 17:00h</small>Lunes – Martes", "300€", "500€", "200€", "800€", "400€"], ["<small>10:00 – 17:00h</small>Miércoles – Viernes", "200€", "400€", "200€", "500€", "300€"],
          ["<small>11:00 – 17:00h</small>Sábado – Domingo", "350€", "600€", "200€", "1.000€", "500€"], ["<small>17:00 – 22:00h</small>Sábado – Domingo", "400€", "700€", "200€", "1.500€", "600€"]]
    return head("Eventos y teambuilding · Motocrossity", "Eventos corporativos, teambuilding y celebraciones en el circuito indoor de motocross eléctrico Motocrossity, con catering y sala de conferencias.", "eventos.html") + \
        phero("video-21.webp", 'Eventos <span class="hl">corporativos</span>', "Teambuilding, incentivos y celebraciones sobre dos ruedas.", "Eventos") + f'''
<section class="sec"><div class="wrap split">
  <div class="rv"><span class="eyebrow">Para empresas</span><h2>Una experiencia que <span class="hl">une equipos</span></h2>
  <p class="lead">Un plan diferente que motiva y une a tu equipo.</p>
  <ul class="ticks"><li>Mejora la comunicación del equipo</li><li>Aprenden algo nuevo juntos</li><li>Rompe la rutina y motiva</li><li>Retos seguros y supervisados</li></ul>
  <div class="btns"><a class="btn btn--primary" href="#presupuesto">Pedir presupuesto</a><a class="btn btn--ghost" href="docs/tarifas-eventos.pdf" target="_blank">Descargar tarifas (PDF)</a></div></div>
  <div class="photo rv" style="aspect-ratio:4/5"><img src="img/galria-motocrossity-n-07.webp" alt="Grupo de empresa en Motocrossity" loading="lazy"></div>
</div></section>

<section class="sec sec--alt"><div class="wrap">
  <div class="sec-head center rv"><span class="eyebrow">Seguridad</span><h2>Todo <span class="hl">bajo control</span></h2></div>
  <div class="grid g4">
    <div class="feat rv"><span class="ico">{I["shield"]}</span><div><h3>Equipación</h3><p>Casco, protecciones y ropa.</p></div></div>
    <div class="feat rv"><span class="ico">{I["bolt"]}</span><div><h3>Motos eléctricas</h3><p>Silenciosas y ecológicas.</p></div></div>
    <div class="feat rv"><span class="ico">{I["users"]}</span><div><h3>Monitores</h3><p>Supervisan cada sesión.</p></div></div>
    <div class="feat rv"><span class="ico">{I["screen"]}</span><div><h3>Briefing</h3><p>Antes de cada actividad.</p></div></div>
  </div>
</div></section>

<section class="sec"><div class="wrap grid g3">
  <div class="svc rv"><img src="img/galria-motocrossity-n-04.webp" alt="Carrera de grupo en la pista" loading="lazy"><div class="svc-in"><h3>Carreras</h3><p>Por equipos, con trofeos y medallas.</p></div></div>
  <div class="svc rv"><img src="img/canned-tuna-salad-with-fresh-vegetables-capers-an-2023-11-27-05-13-42-utc-1.webp" alt="Catering de Tuna Time" loading="lazy"><div class="svc-in"><h3>Catering</h3><p>Ensaladas, bowls y snacks de Tuna Time.</p></div></div>
  <div class="svc rv"><img src="img/galria-motocrossity-n-06.webp" alt="Espacio para conferencias y eventos" loading="lazy"><div class="svc-in"><h3>Espacio para conferencias</h3><p>Junto a la pista, con pantallas y sonido.</p></div></div>
</div></section>

<section class="sec sec--white" id="tarifas-eventos"><div class="wrap">
  <div class="sec-head rv"><span class="eyebrow">Nuestras tarifas</span><h2>Precios de <span class="hl">eventos</span></h2><p class="lead">Precios válidos hasta 10 personas. Descuentos sobre el total: −5% de 10 a 15 personas, −10% de 16 a 20 y −15% a partir de 21.</p></div>
  <div style="overflow-x:auto" class="rv">{ptable(["Día y horario", "Tanda 20' + menú", "Tanda 20' + snack", "Solo menú", "Solo snack"], ev)}</div>
  <p class="note" style="color:#55565c">Tanda + menú: moto, plato, snack y bebida. Tanda + snack: moto, snack y bebida. Solo menú: plato, snack y bebida. Solo snack: snack y 2 bebidas.</p>
  <h3 style="margin-top:40px">Extras</h3>
  <div style="overflow-x:auto" class="rv">{ptable(["Día y horario", "DJ (sesión 2h)", "Banda live", "Karaoke", "Espacio exclusivo", "Team building race"], ex)}</div>
  <p class="note" style="color:#55565c">Incluidos: LED corporativo, escenario y sala de briefing. Azafatas y trofeos: consultar. Condiciones de pago: abono del 50% por adelantado. Precios sujetos a cambios.</p>
</div></section>

<section class="sec" id="presupuesto"><div class="wrap split">
  <div class="rv"><span class="eyebrow">Presupuesto a medida</span><h2>Cuéntanos tu <span class="hl">evento</span></h2><p class="lead">Fecha, personas y qué quieres incluir.</p>
  <ul class="info-list" style="margin-top:24px"><li>{I["phone"]}<div><small>Teléfono</small><a href="tel:{TEL}">{TEL_TXT}</a></div></li><li>{I["mail"]}<div><small>Email</small><a href="mailto:{MAIL}">{MAIL}</a></div></li></ul></div>
  <div class="info-card rv">{form("Evento de empresa")}</div>
</div></section>
''' + foot()


def form(default="Reserva de tanda"):
    opts = ["Reserva de tanda", "Evento de empresa", "Cumpleaños o grupo", "Academy", "Federados / pilotos pros", "Otra consulta"]
    o = "".join(f'<option{" selected" if x==default else ""}>{x}</option>' for x in opts)
    return f'''<form class="form" novalidate>
<div class="row2"><div><label for="f-n">Nombre *</label><input id="f-n" name="nombre" required autocomplete="name"></div>
<div><label for="f-t">Teléfono *</label><input id="f-t" name="telefono" type="tel" required autocomplete="tel"></div></div>
<div class="row2"><div><label for="f-e">Email *</label><input id="f-e" name="email" type="email" required autocomplete="email"></div>
<div><label for="f-m">Motivo</label><select id="f-m" name="motivo">{o}</select></div></div>
<div><label for="f-x">Mensaje</label><textarea id="f-x" name="mensaje" placeholder="Fecha, número de personas, edades…"></textarea></div>
<label class="check"><input type="checkbox" required> Acepto la política de privacidad</label>
<button class="btn btn--primary btn--block" type="submit">Enviar mensaje {I["arrow"]}</button>
<div class="ok">Se ha abierto tu correo con el mensaje preparado. Si no se abre, escríbenos a {MAIL}.</div>
</form>'''


# ---------------- TUNA TIME ----------------
def tuna():
    def dishes(lst):
        return "".join(f'<div class="dish rv"><img src="img/{i}" alt="{n}" loading="lazy"><div><h4>{n}<em>{p}</em></h4><p>{d}</p></div></div>' for i, n, p, d in lst)
    snacks = [("sexton-sweets.webp", "Sexton Sweets", "4,50€", "Boniato dulce crujiente acompañado de mayochipotle."), ("friese-fries.webp", "Friese Fries", "4,50€", "Patatas spicy crisscut con salsa barbacoa homemade."),
              ("spicy-skewers.webp", "Dungey Spicy Skewers", "5,90€", "Brochetas de pollo en salsa yakitori con cebollino y sésamo blanco."), ("roczen.webp", "Roczen Kickstarts", "4,50€", "Tiras de pollo rebozado con mayonesa al curry.")]
    mains = [("bubba.webp", "Bubba Subba", "11,90€", "Pan perrito chato con carrillera de cerdo, mayo de trufa, queso Idiazábal, cebollino, patata rejilla crujiente y salsa barbacoa."),
             ("perrido-1.webp", "Hot Dogger", "9€", "Pan perrito chato con salchicha, ketchup, mostaza y salsa barbacoa, con patata rejilla crujiente. Disponible sin gluten."),
             ("pizza-de-atun.webp", "Pizza", "6€", "Pizza de 4 trozos, elaborada con jamón, atún o solo queso."),
             ("focaccia.webp", "Tuna Tomac + patatas", "10,50€", "Focaccia italiana de ventresca de atún en conserva, cebolla pochada al vino tinto, queso feta, tomates secos, rúcula y vinagreta."),
             ("hamburguesa-sin-refresco.webp", "Hamburguesa + patatas", "9,90€", "Deliciosa hamburguesa con patatas.")]
    desserts = [("postre-1.webp", "Ricky Tartmichael", "4€", "Tarta de queso cremosa con un toque de vainilla y cobertura de polvo de frutos rojos."), ("postre-2.webp", "Lolly Cairoli", "4€", "Base de bizcocho rellena de dulce de leche y cubierta con un toque de caramelo.")]
    promos = [("trozo-pizza-de-atun-con-refresco.webp", "Pizza slice + bebida", "4€", "Trozo de pizza con agua, refresco o cerveza."), ("menu-hamburguesa2.webp", "Hamburguesa + patatas + bebida", "11,90€", "Hamburguesa jugosa con patatas fritas y bebida a elegir."),
              ("pizza-entera-de-atun-con-refresco.webp", "Pizza entera + bebida", "7,90€", "Pizza entera recién horneada con bebida a elegir."), ("postre-cafe.webp", "Café + postre", "4,50€", "Café servido junto a un postre para disfrutar sin prisas.")]

    def dl(title, items):
        return f'<div><h3>{title}</h3><ul>' + "".join(f'<li><span>{a}{f"<small>{c}</small>" if c else ""}</span><strong>{b}</strong></li>' for a, b, c in items) + '</ul></div>'
    drinks = dl("Refrescos y zumos", [("Coca Cola", "3,20€", "Normal, Zero, Light"), ("Aquarius", "3,20€", "Naranja, limón"), ("Fanta", "3,20€", "Naranja, limón"), ("Sprite", "3,20€", "Normal, Zero, Light"), ("Fuze Tea limón", "3,20€", ""), ("Zumo", "2,20€", "Piña, naranja"), ("Tónica", "3,20€", "")]) + \
        dl("Cervezas", [("Mahou Roja", "3,20€", ""), ("Mahou Alhambra", "3,60€", ""), ("Mahou sin Filtrar", "3,20€", ""), ("Mahou Rose", "3,20€", ""), ("Mahou sin Gluten", "3,20€", ""), ("Paulaner", "3,60€", ""), ("Mahou IPA", "3,20€", "")]) + \
        dl("Vinos", [("Copa vino tinto", "2,50€", ""), ("Copa vino blanco", "2,50€", ""), ("Botella vino tinto", "24€", ""), ("Botella vino blanco", "24€", "")]) + \
        dl("Café y té", [("Café con leche", "1,60€", ""), ("Café solo", "1,60€", ""), ("Café cortado", "1,60€", ""), ("Té", "1,60€", "")])
    panels = [dishes(snacks), dishes(mains), dishes(desserts), dishes(promos)]
    ph = "".join(f'<div class="panel{" on" if i==0 else ""}"><div class="menu-grid">{p}</div></div>' for i, p in enumerate(panels))
    return head("Tuna Time · Restaurante y cafetería · Motocrossity", "Carta de Tuna Time, el restaurante y cafetería de Motocrossity: street food, snacks, hamburguesas, pizzas, postres y bebidas.", "tuna-time.html") + \
        phero("portada-2-1-1.webp", 'Carta <span class="teal">Tuna Time</span>', "Restaurante y cafetería junto a la pista.", "Tuna Time") + f'''
<section class="sec"><div class="wrap split">
  <div class="rv"><img src="img/tuna-time.svg" alt="Tuna Time" style="height:56px;margin-bottom:22px" loading="lazy"><h2>La mejor <span class="hl">street food</span></h2>
  <p class="lead">Del chef Carmine Bavuso, con el atún como protagonista. Cómela en el lounge viendo la pista.</p></div>
  <div class="photo rv" style="aspect-ratio:1198/1022"><img src="img/carmine-1.webp" alt="Chef Carmine Bavuso emplatando" loading="lazy"></div>
</div></section>
<section class="sec sec--alt"><div class="wrap">
  <div class="sec-head rv"><span class="eyebrow">La carta</span><h2>Para <span class="hl">recargar</span></h2></div>
  <div data-tabs><div class="tabs" role="tablist"><button class="tab on">Snacks</button><button class="tab">Principales</button><button class="tab">Postres</button><button class="tab">Promos</button></div>{ph}</div>
</div></section>
<section class="sec"><div class="wrap"><div class="sec-head rv"><span class="eyebrow">Bebidas</span><h2>Para <span class="hl">brindar</span></h2></div><div class="drinks rv">{drinks}</div></div></section>
{cta("Pilota y luego, a comer", "Y quédate en el lounge viendo las carreras.", "video-3.webp")}
''' + foot()


# ---------------- FAQS + SEGURO ----------------
def faqs():
    def acc(q, a):
        return f'<details class="acc"><summary>{q}</summary><div class="acc-b"><p>{a}</p></div></details>'
    g1 = acc("¿Es segura la experiencia Motocrossity?", "Nunca el motocross fue tan seguro: la potencia de nuestras motos es regulable y la adaptamos a tu nivel. Además te prestamos toda la equipación de piloto necesaria para que estés protegid@ durante tus tandas.") + \
        acc("¿Necesito haber hecho motocross antes para salir a la pista?", "Para nada. Antes de recibir tu moto verás un vídeo briefing en el que explicamos cómo posicionarte en la moto y las reglas de la pista, para que la experiencia sea emocionante pero segura.") + \
        acc("¿Puedo llevar a mi hij@ a montar a Motocrossity?", "Por supuesto. Tenemos motos para que disfruten de este deporte desde los 6 años, con la atención especial de nuestros marshalls en todo momento en la Pista Cero, adaptada para los niveles de iniciación.") + \
        acc("¿Qué ocurre si hay un accidente?", 'Si quieres estar completamente cubierto puedes contratar el <a href="#seguro">seguro diario de accidentes</a> por 7,90€ en recepción. Además, el centro Quirón Henares está a cuatro minutos de nuestras instalaciones para una atención rápida.')
    g2 = acc("¿Hay e-bikes para todos los niveles?", "Claro que sí. Tenemos motos que parecen bicis (si sabes mantener el equilibrio sobre dos ruedas, puedes salir a la pista) y motos con prestaciones de 4 tiempos de gasolina, que adaptamos a tu nivel según los datos de tu inscripción.") + \
        acc("¿De qué marca son las e-bikes?", "Contamos con los mejores partners: Torrot con sus MX2 (6-10 años) para los más pequeños; Talaria con sus modelos XXX y Sting R, los de iniciación para adultos; y Stark Varg, lo más parecido a una moto de cross de gasolina.") + \
        acc("¿Hay que saber cambiar las marchas?", "No. Todas nuestras motos son automáticas y tienen los frenos en las manos, igual que tu bici de toda la vida. Por eso nuestro lema es E-ASY RIDING!")
    g3 = acc("¿Es muy difícil la pista?", "No te preocupes: tenemos una pista de iniciación si no has montado antes y otra más avanzada en la que en muy poco tiempo te verás montando.") + \
        acc("¿Puedo ir a Motocrossity y no montar?", "Desde luego. Tenemos pantallas con carreras todo el día, cronometraje de lo que pasa en pista, ambiente racing… y hasta un simulador de motocross.") + \
        acc("¿Puedo comer algo cuando vaya?", 'Sí, en <a href="tuna-time.html">Tuna Time</a>, nuestra cafetería, con la mejor street food y un lounge desde el que verás toda la acción de las pistas.')
    s = acc("¿Es obligatorio contratar el seguro opcional?", "No. Todas nuestras actividades ya cuentan con la cobertura obligatoria de responsabilidad civil. El seguro adicional es para quien quiere una protección extra.") + \
        acc("¿Pueden estar cubiertos los menores?", "Sí, la póliza contempla cobertura para menores con condiciones específicas.") + \
        acc("¿Cómo lo contrato?", "Directamente en la recepción antes de tu sesión.")
    return head("Preguntas frecuentes y seguro · Motocrossity", "Resolvemos tus dudas: seguridad, edades, motos, pistas, restaurante y seguro de accidentes de Motocrossity.", "faqs.html") + \
        phero("video-13.webp", 'Preguntas <span class="hl">frecuentes</span>', "Todo lo que necesitas saber antes de tu primera tanda.", "FAQs") + f'''
<section class="sec"><div class="wrap split" style="align-items:start">
  <div><div class="faq-group rv"><h3>Seguridad</h3>{g1}</div><div class="faq-group rv"><h3>E-bikes</h3>{g2}</div><div class="faq-group rv"><h3>Espacio</h3>{g3}</div></div>
  <div class="info-card rv" style="position:sticky;top:110px"><h3>¿Sigues con dudas?</h3><p class="muted">Llámanos o escríbenos y te ayudamos a elegir tu tanda.</p>
  <ul class="info-list"><li>{I["phone"]}<div><small>Teléfono</small><a href="tel:{TEL}">{TEL_TXT}</a></div></li><li>{I["mail"]}<div><small>Email</small><a href="mailto:{MAIL}">{MAIL}</a></div></li><li>{I["clock"]}<div><small>Horario</small>L-V 16:00 – 21:00h · S 12:00 – 22:00h · D 12:00 – 21:00h</div></li></ul>
  <a class="btn btn--primary btn--block" href="{BOOK}" target="_blank" rel="noopener">Reservar tanda</a></div>
</div></section>

<section class="sec sec--white" id="seguro"><div class="wrap split" style="align-items:start">
  <div class="rv"><span class="eyebrow">Seguridad y cobertura</span><h2>Tu seguridad es <span class="hl">nuestra prioridad</span></h2>
  
  <ul class="ticks"><li>Equipamiento de protección homologado</li><li>Briefing de seguridad antes de cada tanda</li><li>Personal de pista formado y siempre presente</li><li>Motos eléctricas adaptadas a todos los niveles</li></ul>
  <p>Todas las actividades incluyen seguro de responsabilidad civil.</p></div>
  <div class="plan rv"><div class="plan-h"><small>Opcional</small><h3>Seguro diario de accidentes</h3><p>Una capa extra de protección durante tu actividad en el circuito.</p></div>
  <div class="plan-b"><div class="plan-price">7,90€ <small>/ día</small></div>
  <ul class="ticks" style="margin-top:12px"><li>Asistencia médica especializada hasta 18 meses tras el accidente.</li><li>Atención sanitaria ilimitada en centros médicos concertados.</li><li>Cobertura por lesiones, invalidez permanente o fallecimiento derivados de un accidente.</li></ul>
  <p style="color:#55565c;font-size:.9rem">Se contrata en recepción.</p>
  <a class="btn btn--dark btn--block" href="docs/poliza-seguro-accidentes.pdf" target="_blank">Descargar póliza (PDF)</a></div></div>
</div>
<div class="wrap" style="margin-top:40px"><div class="faq-group rv"><h3>Sobre el seguro</h3>{s}</div></div></section>
''' + foot()


# ---------------- NOSOTROS ----------------
def nosotros():
    return head("Sobre nosotros · Motocrossity", "Pioneros en convertir el motocross en ocio urbano. Conoce a Jorge Zaragoza y Marcos Miranda, los fundadores de Motocrossity.", "nosotros.html") + \
        phero("video-11.webp", 'Sobre <span class="hl">nosotros</span>', "Pioneros en convertir el motocross en ocio urbano.", "Sobre nosotros") + f'''
<section class="sec"><div class="wrap split">
  <div class="rv"><span class="eyebrow">Misión y visión</span><h2>El motocross, <span class="hl">en la ciudad</span></h2>
  <p class="lead">Acercamos el motocross a la ciudad para poder practicar a diario, sin ruido y sin emisiones.</p>
  </div>
  <div class="photo rv" style="aspect-ratio:960/642"><img src="img/galeria-motocrossity-n-02.webp" alt="Vista de la pista indoor de Motocrossity desde arriba" loading="lazy"></div>
</div></section>
<section class="sec sec--alt"><div class="wrap">
  <div class="person rv"><div class="photo round"><img src="img/jz3.webp" alt="Jorge Zaragoza" loading="lazy"></div>
  <div><span class="eyebrow">Fundador</span><h2>Jorge <span class="hl">Zaragoza</span></h2><p class="role">Primer campeón del mundo de la disciplina eléctrica de Off Road FIM X-plorer, en 2023</p>
  <p class="lead">Lleva años al frente de su escuela Qualymoto, lo que le ha permitido conocer a la perfección las dinámicas de trabajo asociadas a la enseñanza de este deporte.</p></div></div>
  <div class="person rev rv" style="margin-top:64px"><div class="photo round"><img src="img/marcos.webp" alt="Marcos Miranda" loading="lazy"></div>
  <div><span class="eyebrow">Fundador</span><h2>Marcos <span class="hl">Miranda</span></h2><p class="role">Empresario visionario y ex piloto de motocross</p>
  <p class="lead">Su amor por este deporte lo ha llevado a apoyar y patrocinar pilotos a lo largo de su trayectoria empresarial en el mundo del espectáculo y la alimentación.</p>
  </div></div>
</div></section>
{partners()}
{cta("Ven a conocernos", "Te esperamos en Torrejón de Ardoz, a 20 minutos de Madrid.")}
''' + foot()


# ---------------- CONTACTO ----------------
def contacto():
    return head("Contacto · Motocrossity", "Contacta con Motocrossity: Av. Premios Nobel 5, Local A28, Torrejón de Ardoz. Tel. 652 600 848 · info@motocrossity.com", "contacto.html") + \
        phero("video-1.webp", 'Hablemos', "Dinos qué necesitas y te responderemos lo antes posible.", "Contacto") + f'''
<section class="sec"><div class="wrap split" style="align-items:start">
  <div class="info-card rv"><h3>Escríbenos</h3><p class="muted">* Campos obligatorios para poder comunicarnos contigo.</p>{form()}</div>
  <div class="rv"><span class="eyebrow">Datos de contacto</span><h2>Estamos <span class="hl">aquí</span></h2>
  <ul class="info-list" style="margin-top:20px">
    <li>{I["pin"]}<div><small>Dirección</small><a href="{MAPS}" target="_blank" rel="noopener">{ADDR}<br>{CITY}</a></div></li>
    <li>{I["phone"]}<div><small>Teléfono</small><a href="tel:{TEL}">{TEL_TXT}</a></div></li>
    <li>{I["mail"]}<div><small>Email</small><a href="mailto:{MAIL}">{MAIL}</a></div></li>
    <li>{I["cal"]}<div><small>Reservas online</small><a href="{BOOK}" target="_blank" rel="noopener">book.racefacer.com/es/motocrossity</a></div></li>
  </ul>
  <div class="social" style="margin-bottom:26px"><a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{I["ig"]}</a><a href="{TT}" target="_blank" rel="noopener" aria-label="TikTok">{I["tt"]}</a><a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{I["fb"]}</a></div>
  <div class="photo" style="aspect-ratio:16/10"><img src="img/video-3.webp" alt="Recepción de Motocrossity" loading="lazy"></div></div>
</div></section>
{visit()}
''' + foot()
