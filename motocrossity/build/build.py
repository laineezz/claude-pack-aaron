import os,sys
sys.path.insert(0,os.path.dirname(__file__))
import home,pages
out=os.path.join(os.path.dirname(__file__),'..')
for name,fn in [('index.html',home.page),('tarifas.html',pages.tarifas),('motos.html',pages.motos),('academy.html',pages.academy),
                ('eventos.html',pages.eventos),('tuna-time.html',pages.tuna),('faqs.html',pages.faqs),('nosotros.html',pages.nosotros),('contacto.html',pages.contacto)]:
    import re
    h=fn()
    open(os.path.join(out,name),'w',encoding='utf-8').write(h)
    print('ok',name)
