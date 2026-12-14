(function(){
  var $=function(s,c){return (c||document).querySelector(s)},$$=function(s,c){return [].slice.call((c||document).querySelectorAll(s))};

  // Menú móvil
  var b=$('.burger');
  if(b){b.addEventListener('click',function(){var o=document.body.classList.toggle('menu-open');b.setAttribute('aria-expanded',o)});
    $$('.mnav a').forEach(function(a){a.addEventListener('click',function(){document.body.classList.remove('menu-open')})});}

  // Horario de hoy (hora de Madrid)
  var H={0:[12,21],1:[16,21],2:[16,21],3:[16,21],4:[16,21],5:[16,21],6:[12,22]};
  var now=new Date(new Date().toLocaleString('en-US',{timeZone:'Europe/Madrid'}));
  var d=now.getDay(),h=now.getHours()+now.getMinutes()/60,t=H[d];
  var open=h>=t[0]&&h<t[1];
  $$('.status').forEach(function(s){
    s.classList.toggle('closed',!open);
    s.querySelector('b').textContent=open?'Abierto ahora · hasta las '+t[1]+':00h':'Cerrado ahora · hoy de '+t[0]+':00 a '+t[1]+':00h';
  });
  $$('[data-day="'+d+'"]').forEach(function(r){r.classList.add('today')});

  // Planificador: elegir día
  $$('[data-planner]').forEach(function(pl){
    var btns=$$('.day',pl);
    function pick(btn){
      btns.forEach(function(x){x.classList.toggle('on',x===btn);x.setAttribute('aria-pressed',x===btn)});
      $('.pl-name',pl).textContent=btn.dataset.name;
      $('.pl-h',pl).textContent=btn.dataset.h;
      $('.pl-p',pl).textContent=btn.dataset.p;
      pl.classList.toggle('is-today',+btn.dataset.d===d);
      pl.classList.toggle('is-rd',btn.dataset.d==='3');
    }
    btns.forEach(function(x){if(+x.dataset.d===d)x.classList.add('today');x.addEventListener('click',function(){pick(x)})});
    pick(btns.filter(function(x){return +x.dataset.d===d})[0]||btns[0]);
  });

  // Vídeo de portada: versión ligera en móvil
  var v=$('.hero-media video');
  if(v){var src=window.innerWidth<768?v.dataset.m:v.dataset.d;
    if(!window.matchMedia('(prefers-reduced-motion: reduce)').matches){v.src=src;v.play&&v.play().catch(function(){});}}

  // Pestañas
  $$('[data-tabs]').forEach(function(g){
    var tabs=$$('.tab',g),panels=$$('.panel',g);
    tabs.forEach(function(t,i){t.addEventListener('click',function(){
      tabs.forEach(function(x){x.classList.remove('on');x.setAttribute('aria-selected','false')});
      panels.forEach(function(x){x.classList.remove('on')});
      t.classList.add('on');t.setAttribute('aria-selected','true');panels[i].classList.add('on');
    })});
  });

  // Carrusel de motos
  $$('[data-slider]').forEach(function(w){
    var tr=$('.bikes',w);
    $$('.slider-nav button',w).forEach(function(bt){bt.addEventListener('click',function(){
      var card=$('.bike',tr);var step=card?card.offsetWidth+16:300;
      tr.scrollBy({left:bt.dataset.dir==='next'?step:-step,behavior:'smooth'});
    })});
  });

  // Filtro de motos
  var chips=$$('.chip[data-f]');
  chips.forEach(function(c){c.addEventListener('click',function(){
    chips.forEach(function(x){x.classList.remove('on')});c.classList.add('on');
    var f=c.dataset.f;
    $$('[data-lvl]').forEach(function(el){el.style.display=(f==='all'||el.dataset.lvl.indexOf(f)>-1)?'':'none'});
  })});

  // Aparición al hacer scroll
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -8% 0px'});
    $$('.rv').forEach(function(el){io.observe(el)});
  }else{$$('.rv').forEach(function(el){el.classList.add('in')})}

  // Galería ampliada
  var lb=$('.lb');
  if(lb){
    var imgs=$$('.gallery a'),li=$('img',lb),idx=0;
    var show=function(i){idx=(i+imgs.length)%imgs.length;li.src=imgs[idx].getAttribute('href');li.alt=$('img',imgs[idx]).alt;lb.classList.add('on')};
    imgs.forEach(function(a,i){a.addEventListener('click',function(e){e.preventDefault();show(i)})});
    $('.x',lb).onclick=function(){lb.classList.remove('on')};
    $('.pv',lb).onclick=function(){show(idx-1)};
    $('.nx',lb).onclick=function(){show(idx+1)};
    lb.addEventListener('click',function(e){if(e.target===lb)lb.classList.remove('on')});
    document.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;
      if(e.key==='Escape')lb.classList.remove('on');if(e.key==='ArrowRight')show(idx+1);if(e.key==='ArrowLeft')show(idx-1)});
  }

  // Formulario: abre el correo con el mensaje preparado
  $$('form.form').forEach(function(f){f.addEventListener('submit',function(e){
    e.preventDefault();
    var g=function(n){var el=f.elements[n];return el?el.value.trim():''};
    var body='Nombre: '+g('nombre')+'\nEmail: '+g('email')+'\nTeléfono: '+g('telefono')+'\nMotivo: '+g('motivo')+'\n\n'+g('mensaje');
    location.href='mailto:info@motocrossity.com?subject='+encodeURIComponent('Web · '+(g('motivo')||'Consulta')+' · '+g('nombre'))+'&body='+encodeURIComponent(body);
    f.classList.add('sent');
  })});

  // Año en el pie
  $$('.year').forEach(function(y){y.textContent=new Date().getFullYear()});
})();
// Vídeo en ventana
(function(){
  var m=document.querySelector('.vmodal');if(!m)return;var v=m.querySelector('video');
  document.querySelectorAll('[data-video]').forEach(function(b){b.addEventListener('click',function(){v.src=b.dataset.video;m.classList.add('on');v.play().catch(function(){})})});
  var close=function(){m.classList.remove('on');v.pause()};
  m.querySelector('.x').onclick=close;m.addEventListener('click',function(e){if(e.target===m)close()});
  document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
})();
