#!/usr/bin/env python3
"""Arma el index.html. Uso: python3 build.py demo|cliente [salida.html]
Variables de entorno (sólo cliente): SUPABASE_URL, SUPABASE_KEY (clave PUBLICABLE), RAVE_SLUG, PUBLIC_URL"""
import sys,os,json,subprocess,re
V=sys.argv[1] if len(sys.argv)>1 else 'demo'
assert V in('demo','cliente','kini','solo','v3','gym','nc')
# perfiles de demo (V26.43): kini = mayorista (KiniDistribuidoraDemo) · solo = comercio de un solo dueño (raveV2) · v3 = como Almacén RAVE con el equipo SVB R2AVE (raveV3)
PROFILE=V if V in('kini','solo','v3','gym','nc') else ''
KINI=V=='kini'
if PROFILE: V='demo'
out=sys.argv[2] if len(sys.argv)>2 else 'index.html'
B=lambda f:open(f,encoding='utf8').read()
subprocess.check_call(['python3','gen_data.py'],stdout=subprocess.DEVNULL);subprocess.check_call(['python3','assemble.py'],stdout=subprocess.DEVNULL)
url=os.environ.get('SUPABASE_URL','').rstrip('/');key=os.environ.get('SUPABASE_KEY','')
if V=='demo': url='';key=''
assert not re.search(r'service_role|sb_secret_',key),'¡Esa es una clave SECRETA! Usá la clave publicable (sb_publishable_…)'
if url: assert re.fullmatch(r'https://[A-Za-z0-9.-]+(:\d+)?',url),'URL inválida'
slug=os.environ.get('RAVE_SLUG','almacen-rave' if V=='cliente' else '')
pub=os.environ.get('PUBLIC_URL','https://raveholding.github.io/'+('AlmacenRAVE/' if V=='cliente' else 'raveV2/'))
import datetime
if KINI: pub=os.environ.get('PUBLIC_URL','https://raveholding.github.io/KiniDistribuidoraDemo/')
if PROFILE=='v3': pub=os.environ.get('PUBLIC_URL','https://raveholding.github.io/raveV3/')
# V27.1 · gym = demo genérica de gimnasios (VB-Demo-Gim.Club) · nc = entrenador personal Nahuel Cornu (MovimientoInteligenteNC)
if PROFILE=='gym': pub=os.environ.get('PUBLIC_URL','https://raveholding.github.io/VB-Demo-Gim.Club/')
if PROFILE=='nc': pub=os.environ.get('PUBLIC_URL','https://raveholding.github.io/MovimientoInteligenteNC/')
build={'ver':datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M')+' UTC','variant':V,'db':'rave-almacenrave-v1' if V=='cliente' else {'kini':'rave-kini-demo-v2','solo':'rave-solo-demo-v1','v3':'rave-v3-demo-v2','gym':'rave-gym-demo-v1','nc':'rave-nc-mi-v1'}.get(PROFILE,'rave-cliente-v3'),'publicUrl':pub}
if PROFILE: build['profile']=PROFILE
cfg='<script>window.RAVE_BUILD=%s;window.RAVE_CLOUD=%s;</script>\n'%(json.dumps(build),json.dumps({'url':url,'key':key,'slug':slug}))
# V27.6 aislar: cada demo usa sus propios nombres de datos, canales y caché del celular
if V=='demo': cfg=cfg.replace('</script>',"(function(){/* V27.6 · Cada demo guarda lo suyo: todas comparten raveholding.github.io y sin esto se mezclan datos entre demos (y con un sistema real abierto en el mismo navegador). */var B=window.RAVE_BUILD;if(!B||B.variant!=='demo'||window.__vbNS)return;var ns=window.__vbNS=B.db+'|';try{var S=Storage.prototype,g=S.getItem,s=S.setItem,r=S.removeItem,P=function(st,x){x=String(x);return st===window.localStorage&&x.indexOf(ns)!==0?ns+x:x};S.getItem=function(x){return g.call(this,P(this,x))};S.setItem=function(x,v){return s.call(this,P(this,x),v)};S.removeItem=function(x){return r.call(this,P(this,x))};}catch(e){}try{var I=window.indexedDB,o=I.open.bind(I),d=I.deleteDatabase.bind(I),N=function(n){n=String(n);return n===B.db||n.indexOf(ns)===0?n:ns+n};I.open=function(n,v){return v===undefined?o(N(n)):o(N(n),v)};I.deleteDatabase=function(n){return d(N(n))};}catch(e){}try{var BC=window.BroadcastChannel;if(BC){var W=function(n){return new BC(ns+n)};W.prototype=BC.prototype;window.BroadcastChannel=W;}}catch(e){}})();"+'</script>',1)
# V27.6 reiniciar: botón «Reiniciar demo» en el ingreso y al pie del menú
if V=='demo': cfg=cfg.replace('</script>','(function(){/* V27.6 · Reiniciar demo: borra SÓLO lo de esta demo (sus datos del navegador, su base y la de tarjetas) y recarga con los ejemplos frescos, fechados hoy. */\nvar B=window.RAVE_BUILD;if(!B||B.variant!==\'demo\'||window.vbDemoReset)return;var ns=B.db+\'|\';\nwindow.vbDemoReset=function(sinPreguntar){\n var go=function(){try{var ks=[];for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(k&&k.indexOf(ns)===0)ks.push(k);}ks.forEach(function(k){localStorage.removeItem(k);});}catch(e){}\n  try{sessionStorage.clear();}catch(e){}\n  var n=0,fin=function(){if(++n<2)return;location.replace(location.pathname+\'#acceso\');setTimeout(function(){location.reload();},50);};\n  [B.db,\'rave-card\'].forEach(function(db){try{var r=indexedDB.deleteDatabase(db);r.onsuccess=r.onerror=r.onblocked=fin;}catch(e){fin();}});setTimeout(function(){n=1;fin();},1500);};\n if(sinPreguntar)return go();\n var msg=\'Se borra todo lo que se cargó en esta demo en este navegador (ventas, clientes, cambios y configuración) y vuelven los datos de ejemplo, fechados hoy. Las otras demos no se tocan.\';\n if(typeof confirmBox===\'function\')confirmBox(\'Reiniciar la demo\',msg,go,\'Reiniciar\');else if(window.confirm(\'Reiniciar la demo\\n\\n\'+msg))go();};\nvar css=\'.vb-rst{display:inline-flex;align-items:center;gap:.4rem;font:inherit;font-size:.85rem;padding:.55rem .9rem;border-radius:10px;border:1px dashed currentColor;background:transparent;color:inherit;opacity:.85;cursor:pointer}.vb-rst:hover{opacity:1}#side .vb-rst{margin:1rem .8rem 1.4rem;width:calc(100% - 1.6rem);justify-content:center}.vb-rst-login{display:flex;justify-content:center;margin:1.2rem 0 .4rem}\';\nvar poner=function(){if(!document.getElementById(\'vb-rst-css\')){var st=document.createElement(\'style\');st.id=\'vb-rst-css\';st.textContent=css;(document.head||document.documentElement).appendChild(st);}\n var side=document.getElementById(\'side\');if(side&&!side.querySelector(\'.vb-rst\')){var b=document.createElement(\'button\');b.type=\'button\';b.className=\'vb-rst\';b.textContent=\'↺ Reiniciar demo\';b.onclick=function(){window.vbDemoReset();};side.appendChild(b);}\n var box=document.querySelector(\'#login .lbox\')||((document.getElementById(\'lp\')||document.getElementById(\'pin\')||{}).parentElement);if(box&&box.nodeType===1&&!box.querySelector(\'.vb-rst-login\')){var w=document.createElement(\'div\');w.className=\'vb-rst-login\';w.innerHTML=\'<button type="button" class="vb-rst">↺ Reiniciar demo (dejarla como nueva)</button>\';w.firstChild.onclick=function(){window.vbDemoReset();};var ref=[].slice.call(box.querySelectorAll(\'p\')).find(function(p){return /Olvidaste/.test(p.textContent);});if(ref)ref.parentElement.insertBefore(w,ref.nextSibling);else box.appendChild(w);}};\nvar mo=new MutationObserver(function(){poner();});var arr=function(){poner();mo.observe(document.body,{childList:true,subtree:true});};\nif(document.body)arr();else document.addEventListener(\'DOMContentLoaded\',arr);})();'+'</script>',1)
# V27.11 al día: versión nueva publicada → la demo arranca limpia con los ejemplos nuevos
if V=='demo': cfg=cfg.replace('</script>',"(function(){/* V27.11 · demo siempre al día: si se publicó una versión nueva, se borran SÓLO los datos de esta demo guardados en el navegador y arranca con los ejemplos de la versión nueva */var B=window.RAVE_BUILD;if(!B||B.variant!=='demo'||!window.__vbNS)return;var ns=window.__vbNS,k='__build',cur=String(B.ver||'');try{if(localStorage.getItem(k)===cur)return;var ks=[];for(var i=0;i<localStorage.length;i++){var x=localStorage.key(i);if(x&&x.indexOf(ns)===0)ks.push(x);}ks.forEach(function(x){localStorage.removeItem(x);});try{sessionStorage.clear();}catch(e){}try{indexedDB.deleteDatabase(B.db);indexedDB.deleteDatabase('rave-card');}catch(e){}localStorage.setItem(k,cur);}catch(e){}})();"+'</script>',1)
head=B('p1-head.html')
head=head.replace("connect-src 'none'","connect-src "+((url+' ') if url else '')+"https://ntfy.sh https://nominatim.openstreetmap.org").replace("img-src data: blob:","img-src 'self' data: blob: https://ntfy.sh")  # V26.68: portero SeguridadRave (avisos por ntfy y foto del timbre)
if V=='cliente':
    # SEO del menú público (V26.33): título, descripción, dirección canónica y datos del local para buscadores.
    # Reemplaza en Google la dirección vieja (raveholding.github.io/menu-rave) por la actual.
    seo_t='Almacén y Licorería RAVE · Menú digital · Salta'
    seo_d='Almacén y Licorería RAVE, Urquiza 1052, Salta, Argentina. Menú digital con precios, pedidos por WhatsApp (387 4574892) y Club RAVE.'
    ld={"@context":"https://schema.org","@type":"LiquorStore","name":"Almacén y Licorería RAVE","url":pub,"telephone":"+54 9 387 457 4892",
        "address":{"@type":"PostalAddress","streetAddress":"Urquiza 1052","addressLocality":"Salta","addressRegion":"Salta","addressCountry":"AR"}}
    seo=('<title>%s</title>\n<meta name="description" content="%s">\n<meta name="robots" content="index,follow">\n<link rel="canonical" href="%s">\n'
         '<meta property="og:type" content="website">\n<meta property="og:title" content="%s">\n<meta property="og:description" content="%s">\n<meta property="og:url" content="%s">\n'
         '<meta property="og:locale" content="es_AR">\n<script type="application/ld+json">%s</script>')%(seo_t,seo_d,pub,seo_t,seo_d,pub,json.dumps(ld,ensure_ascii=False))
    head=head.replace('<title>Sistema RAVE · Almacén y Licorería RAVE — Demo</title>',seo)
head=head.replace('<style>',cfg+'<style>',1)
parts=['p2-core.js','p2b-sort.js','p2c-ux.js','p2e-movil.js','p3-ops.js','p3b-pos.js','p3p-payadj.js','p3n-posquick.js','p3c-cash.js','p3q-cortes.js','p3f-transfers.js','p3g-paydetail.js','p3h-expediente.js','p3i-rubcash.js','p3j-combos.js','p3k-owner.js','p3l-kini.js','p3o-solo.js','p3m-payacc.js','p3d-assist.js','p3e-saledetail.js','p3r-oper.js','p6-loyalty.js','p6c-custadmin.js','p6d-cardportable.js','p6e-wallet.js','p6b-wholesale.js','p6f-credito.js','p6g-wacliente.js','p6h-fidel.js','p6i-fiscal.js','p6j-crm.js','p6k-sellonfc.js','p4-mods.js','p4f-rrhh.js','p4c-compras.js','p4d-compras-ui.js','p4e-factura.js','p4b-online.js','p7a-dash.js','p7b-charts.js','p7c-scale.js','p7-devices.js','p7d-nfc.js','p8-legal.js','p9-cloud.js','p9b-arca.js','p9c-tiendanube.js','p11-portero.js','p12-app.js','p13-reparto.js','p14-clubapp.js','p15-canales.js','p5c-menusec.js','p5b-store.js','p5d-cscreen.js','p5-menu-boot.js']
parts=[p for p in parts if os.path.exists(p)]
# V27.28 · kit CRUD (editar, borrar con deshacer, selección múltiple), al final (puerto desde AlmacenRAVE)
if os.path.exists('p29-crud.js'): parts.append('p29-crud.js')
# V27.26 · Preventistas y rutas (puerto desde AlmacenRAVE)
if os.path.exists('p27-prv-pro.js') and 'p4d-compras-ui.js' in parts: parts.insert(parts.index('p4e-factura.js' if 'p4e-factura.js' in parts else 'p4d-compras-ui.js')+1,'p27-prv-pro.js')
# V27.25 · Atención al cliente: Hoy, Agenda y Pipeline (puerto desde AlmacenRAVE)
if os.path.exists('p26-crm-pro.js') and 'p6j-crm.js' in parts and 'p5c-menusec.js' in parts: parts.insert(parts.index('p5c-menusec.js'),'p26-crm-pro.js')
if PROFILE in('gym','nc'): parts.insert(parts.index('p5c-menusec.js'),'p11-gym.js')
# V27.30 · rubros del gimnasio (palabras, menú, clases y app por rubro) y módulo Academias
if PROFILE=='gym' and os.path.exists('p11e-rubros.js'): parts.insert(parts.index('p11-gym.js')+1,'p11e-rubros.js')
# V26.37 · Centro Inteligente (p10-centro.js): módulo aislado.
# V26.40: aprobado por el dueño para Almacén RAVE (apagado por defecto; lo activa el administrador). Kini no lo lleva salvo CI=1.
# raveV2 (solo) y Kini no llevan el Centro Inteligente: es de raveV3 y de Almacén RAVE (apagado)
# V27.45 · estética Vincular Business (barra en secciones con íconos, botones grandes, cierres de ejemplo, sin Finanzas)
if PROFILE=='gym' and os.path.exists('p11v-vbnuevo.js'):
    i=parts.index('p5-menu-boot.js');parts[i:i]=['p11v-cfg.js','p11v-vbnuevo.js']
if (V in ('demo','cliente') and PROFILE not in('kini','solo','gym','nc')) or os.environ.get('CI')=='1': parts.append('p10-centro.js')
# V26.42 · Equipo SVB R2AVE (p10b-r2ave.js): extensión del Centro Inteligente SÓLO para la demo raveV2 hasta que el dueño
# apruebe la demostración. El cliente (Almacén RAVE) y Kini NO la llevan; con R2AVE=1 se fuerza (pruebas).
# V26.43: el equipo SVB R2AVE y su centro vivo SÓLO en raveV3 (perfil v3). El cliente, raveV2 y Kini no los llevan.
# V26.45: aprobado por el dueño para Almacén RAVE (2026-11-02): el cliente también lleva el equipo y el centro vivo.
if ('p10-centro.js' in parts and (PROFILE=='v3' or V=='cliente') and os.environ.get('R2AVE','1')!='0') or os.environ.get('R2AVE')=='1': parts.append('p10b-r2ave.js');parts.append('p10c-vivo.js') if os.path.exists('p10c-vivo.js') else None
# V26.52 · R2AVE en Telegram (p10d-telegram.js, prompt 4.35): Almacén RAVE (real, con la nube) y raveV3 (demo simulada). Kini y raveV2 no.
if os.path.exists('p10d-telegram.js') and ((V=='cliente' or PROFILE=='v3') and os.environ.get('TG','1')!='0' or os.environ.get('TG')=='1'): parts.append('p10d-telegram.js')
import base64

def tk_uri(svg):
    # V27.6 · logo del ticket en negro sobre blanco: en la impresora térmica un fondo oscuro sale como un bloque negro
    t=re.sub(r'<rect width="320" height="180" rx="22" fill="#[0-9a-fA-F]{3,6}"/>','@@FONDO@@',svg,count=1)
    t=re.sub(r'(stroke|fill)="#[0-9a-fA-F]{3,6}"',lambda m:m.group(1)+'="#000000"',t)
    t=t.replace('@@FONDO@@','<rect width="320" height="180" fill="#ffffff"/>')
    return 'data:image/svg+xml;base64,'+base64.b64encode(t.encode()).decode()
def kini_brand(h):
    # Marca de la demo Kini: logo y colores (se reemplazan con los del cliente cuando lleguen); los créditos de Vincular Business no se tocan
    lg=os.environ.get('KINI_LOGO','assets/kini-logo.webp')
    if os.path.exists(lg):
        mime='image/png' if lg.endswith('.png') else ('image/webp' if lg.endswith('.webp') else ('image/svg+xml' if lg.endswith('.svg') else 'image/jpeg'))
        uri='data:%s;base64,%s'%(mime,base64.b64encode(open(lg,'rb').read()).decode())
    else:
        svg='<svg xmlns="http://www.w3.org/2000/svg" width="320" height="180" viewBox="0 0 320 180"><rect width="320" height="180" rx="22" fill="#1f3a5f"/><text x="160" y="98" font-family="Arial,Helvetica,sans-serif" font-size="74" font-weight="700" fill="#ffffff" text-anchor="middle">KINI</text><text x="160" y="140" font-family="Arial,Helvetica,sans-serif" font-size="22" letter-spacing="4" fill="#f2b33d" text-anchor="middle">DISTRIBUIDORA</text></svg>'
        uri='data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()
    h=re.sub(r'const LOGO_MENU="[^"]*"','const LOGO_MENU="%s"'%uri,h,count=1)
    h=re.sub(r'const LOGO_TICKET="[^"]*"','const LOGO_TICKET="%s"'%uri,h,count=1)
    c1=os.environ.get('KINI_C1','#1b1b1b');c2=os.environ.get('KINI_C2','#5fd33a');c3=os.environ.get('KINI_C3','#3fa521')
    h=h.replace('--ink:#242220;','--ink:%s;'%c1,1).replace('--gold:#c9963e;','--gold:%s;'%c2,1).replace('--gold2:#a87a28;','--gold2:%s;'%c3,1)
    h=h.replace('style="width:48px;height:27px;object-fit:cover;border-radius:6px"','style="width:40px;height:40px;object-fit:contain;border-radius:50%"')
    h=h.replace('Sistema RAVE','Sistema Kini').replace('alt="RAVE"','alt="Kini Distribuidora"')
    h=re.sub(r'<title>[^<]*</title>','<title>Kini Distribuidora · Demo</title>',h,count=1)
    # menú público (documento del iframe): logo, textos fijos y título
    h=re.sub(r'(class=\\"logo\\" src=\\")data:image/[a-z]+;base64,[A-Za-z0-9+/=]+',lambda m:m.group(1)+uri,h,count=1)
    for o,n in [('Almacén y Licorería RAVE, Urquiza 1052, Salta, Argentina. Contacto: WhatsApp 387 4574892.','Kini Distribuidora (demo de evaluación, datos de ejemplo).'),
                ('Almacén y Licorería · Urquiza 1052 · Salta, Argentina','Kini Distribuidora · demo'),
                ('Mirá el menú de Almacén y Licorería RAVE (Urquiza 1052, Salta): vinos, bebidas, cigarrillos y combos. Pedí por WhatsApp 👇','Mirá el catálogo mayorista de Kini Distribuidora. Pedí por WhatsApp 👇'),
                ('Check out the menu of Almacén y Licorería RAVE (Urquiza 1052, Salta): wines, drinks, cigarettes and combos. Order via WhatsApp 👇','Check out the Kini Distribuidora wholesale catalog. Order via WhatsApp 👇'),
                ('Almacén y Licorería RAVE','Kini Distribuidora'),('Almacén y Licorería · Salta','Distribuidora mayorista'),('RAVE DIGITAL','KINI DISTRIBUIDORA'),('Club RAVE','Club Kini'),('class=\\"foot-brand\\">RAVE<','class=\\"foot-brand\\">KINI<'),('alt=\\"RAVE','alt=\\"Kini'),('que RAVE guarde','que Kini Distribuidora guarde'),('RAVE Club','Kini Club'),('<title>RAVE','<title>Kini'),('Este menú incluye bebidas alcohólicas y tabaco.','Este catálogo incluye bebidas alcohólicas.'),('This menu includes alcoholic beverages and tobacco.','This catalog includes alcoholic beverages.')]:
        h=h.replace(o,n)
    h=h.replace('--gold:#c9963e','--gold:%s'%c2)
    h=h.replace('--gold-deep:#dba854','--gold-deep:%s'%c2)

    return h
def solo_brand(h,v3=False):
    # V26.63 · raveV2 = «Mi Negocio»: sistema genérico, sin rubro de negocio (verde comercial).
    #           raveV3 = «Corporación Demo»: visión empresarial, gestión integral (azul corporativo).
    # Nada de Almacén RAVE ni de bebidas/kiosco. Los créditos de Vincular Business no se tocan.
    if v3:
        NM,NMU,TAG,c1,c2,c3,lt='Corporación Demo','CORPORACIÓN DEMO','GESTIÓN INTEGRAL','#0f172a','#3b82f6','#1d4ed8','#60a5fa'
        LOC='Corporación Demo · Casa central · demo'
    else:
        NM,NMU,TAG,c1,c2,c3,lt='Mi Negocio','MI NEGOCIO','DEMO','#1f2a37','#2e8b74','#23695a','#5cc2a8'
        LOC='Mi Negocio · demo'
    fs='27' if v3 else '46'
    svg='<svg xmlns="http://www.w3.org/2000/svg" width="320" height="180" viewBox="0 0 320 180"><rect width="320" height="180" rx="22" fill="%s"/><text x="160" y="92" font-family="Arial,Helvetica,sans-serif" font-size="%s" font-weight="700" fill="#ffffff" text-anchor="middle">%s</text><text x="160" y="136" font-family="Arial,Helvetica,sans-serif" font-size="20" letter-spacing="4" fill="%s" text-anchor="middle">%s</text></svg>'%(c1,fs,NMU,lt,TAG)
    uri='data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()
    h=re.sub(r'const LOGO_MENU="[^"]*"','const LOGO_MENU="%s"'%uri,h,count=1)
    h=re.sub(r'const LOGO_TICKET="[^"]*"','const LOGO_TICKET="%s"'%tk_uri(svg),h,count=1)
    h=h.replace('--ink:#242220;','--ink:%s;'%c1,1).replace('--gold:#c9963e;','--gold:%s;'%c2,1).replace('--gold2:#a87a28;','--gold2:%s;'%c3,1)
    h=h.replace('style="width:48px;height:27px;object-fit:cover;border-radius:6px"','style="width:48px;height:27px;object-fit:contain;border-radius:6px"')
    h=h.replace('Sistema RAVE','Sistema VB').replace('alt="RAVE"','alt="%s"'%NM)
    h=re.sub(r'<title>[^<]*</title>','<title>%s · %s · Sistema VB</title>'%(NM,'Gestión empresarial integral' if v3 else 'Sistema de gestión genérico'),h,count=1)
    h=re.sub(r'(class=\\"logo\\" src=\\")data:image/[a-z]+;base64,[A-Za-z0-9+/=]+',lambda m:m.group(1)+uri,h,count=1)
    CAT='nuestro catálogo' if not v3 else 'el catálogo corporativo'
    for o,n in [('Almacén y Licorería RAVE, Urquiza 1052, Salta, Argentina. Contacto: WhatsApp 387 4574892.','%s (demo de evaluación, datos de ejemplo).'%NM),
                ('Almacén y Licorería · Urquiza 1052 · Salta, Argentina',LOC),
                ('Mirá el menú de Almacén y Licorería RAVE (Urquiza 1052, Salta): vinos, bebidas, cigarrillos y combos. Pedí por WhatsApp 👇','Mirá %s de %s. Consultas y pedidos por WhatsApp 👇'%(CAT,NM)),
                ('Check out the menu of Almacén y Licorería RAVE (Urquiza 1052, Salta): wines, drinks, cigarettes and combos. Order via WhatsApp 👇','Check out the %s catalog. Questions and orders via WhatsApp 👇'%NM),
                ('Almacén y Licorería RAVE',NM),('Almacén y Licorería · Salta',LOC),('RAVE DIGITAL',NMU),('Club RAVE','Club '+NM),('class=\\"foot-brand\\">RAVE<','class=\\"foot-brand\\">%s<'%NMU),('alt=\\"RAVE','alt=\\"'+NM),('que RAVE guarde','que %s guarde'%NM),('RAVE Club',NM+' Club'),('<title>RAVE','<title>'+NM),
                ('Este menú incluye bebidas alcohólicas y tabaco.',''),('This menu includes alcoholic beverages and tobacco.','')]:
        h=h.replace(o,n)
    h=h.replace('--gold:#c9963e','--gold:%s'%c2).replace('--gold-deep:#dba854','--gold-deep:%s'%c2)
    # menú lateral: el ítem activo sobre el color de la marca lleva texto negro (contraste ≥ 4,5:1 en verde y en azul)
    h=h.replace('#side a.on{background:var(--gold);color:#1b1100;','#side a.on{background:var(--gold);color:#000;',1)
    # Centro Inteligente: variante más clara del acento para 4,5:1 sobre su fondo oscuro
    h=h.replace('--ci-acc:var(--gold,#c9963e)','--ci-acc:%s'%('#60a5fa' if v3 else '#45ad92'),1)
    h=h.replace('</style>','.btn.gold,.fk.gold,.fk.gold small,.cmp .btn.gold,html[data-theme=dark] .btn.gold,html[data-theme=dark] .fk.gold,html[data-theme=dark] .fk.gold small{color:#000!important}html[data-theme=dark] .cmp-tab.on{color:%s}html[data-theme=dark]{--gold2:%s}\n</style>'%(lt,lt),1)
    return h
import json,os
def gym_brand(h,nc=False):
    # V27.2 · gym = «Mi Gimnasio»: oscuro deportivo con verde lima (referencia visual aprobada por el dueño).
    #         nc  = «Movimiento Inteligente» de Nahuel Cornu: su logo, su nombre y sus colores (nebulosa azul noche, turquesa y rosa, Fraunces + Jost).
    # Nada de Almacén RAVE. Los créditos de Vincular Business no se tocan.
    if nc:
        NM,NMU,c1,c2,c3,lt='Movimiento Inteligente','MOVIMIENTO INTELIGENTE','#060b21','#3de0c5','#1fb5a0','#3de0c5'
        LOC='Entrenamiento personalizado · Nahuel Cornu · Salta'
        uri='data:image/jpeg;base64,'+base64.b64encode(open('assets/nc-logo.jpeg','rb').read()).decode()
        fonts='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,700&family=Jost:wght@300;400;500;600;700&display=swap">'
        theme=NC_CSS; tkey='rave.theme.minc'
    else:
        NM,NMU,c1,c2,c3,lt='Mi Gimnasio','MI GIMNASIO','#111111','#c6f135','#9fca12','#c6f135'
        LOC='Mi Gimnasio · demo'
        svg='<svg xmlns="http://www.w3.org/2000/svg" width="320" height="180" viewBox="0 0 320 180"><rect width="320" height="180" rx="22" fill="#151515"/><circle cx="66" cy="90" r="38" fill="none" stroke="#c6f135" stroke-width="14" stroke-dasharray="190 60" transform="rotate(-40 66 90)"/><circle cx="66" cy="90" r="12" fill="#c6f135"/><text x="118" y="86" font-family="Arial,Helvetica,sans-serif" font-size="34" font-weight="800" fill="#ffffff">MI</text><text x="118" y="122" font-family="Arial,Helvetica,sans-serif" font-size="30" font-weight="800" fill="#c6f135">GIMNASIO</text></svg>'
        uri='data:image/svg+xml;base64,'+base64.b64encode(svg.encode()).decode()
        fonts='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Poppins:wght@500;600;700;800&display=swap">'
        theme=GYM_THEME; tkey='rave.theme.gym'
    h=re.sub(r'const LOGO_MENU="[^"]*"','const LOGO_MENU="%s"'%uri,h,count=1)
    h=re.sub(r'const LOGO_TICKET="[^"]*"','const LOGO_TICKET="%s"'%tk_uri(svg),h,count=1)
    h=h.replace('--ink:#242220;','--ink:%s;'%c1,1).replace('--gold:#c9963e;','--gold:%s;'%c2,1).replace('--gold2:#a87a28;','--gold2:%s;'%c3,1)
    h=h.replace('style="width:48px;height:27px;object-fit:cover;border-radius:6px"','style="width:40px;height:40px;object-fit:%s;border-radius:10px"'%('cover' if nc else 'contain'))
    h=h.replace('<span>Sistema RAVE</span></a>',('<span>%s</span></a>'%NM) if nc else '<span>${esc((S.tenant&&S.tenant.name)||"%s")}</span></a>'%NM,1)
    h=h.replace('Sistema RAVE','Sistema VB').replace('alt="RAVE"','alt="%s"'%NM)
    h=re.sub(r'<title>[^<]*</title>','<title>%s · %s</title>'%(NM,'Entrenamiento personalizado · Nahuel Cornu' if nc else 'Sistema VB para gimnasios · demo'),h,count=1)
    h=h.replace('<title>',fonts+'\n<title>',1)
    h=re.sub(r'(class=\\"logo\\" src=\\")data:image/[a-z+]+;base64,[A-Za-z0-9+/=]+',lambda m:m.group(1)+uri,h,count=1)
    for o,n in [('Almacén y Licorería RAVE, Urquiza 1052, Salta, Argentina. Contacto: WhatsApp 387 4574892.','%s%s.'%(NM,' · Nahuel Cornu, Salta' if nc else ' (demo de evaluación, datos de ejemplo)')),
                ('Almacén y Licorería · Urquiza 1052 · Salta, Argentina',LOC),
                ('Mirá el menú de Almacén y Licorería RAVE (Urquiza 1052, Salta): vinos, bebidas, cigarrillos y combos. Pedí por WhatsApp 👇','Mirá los planes de %s. Consultas por WhatsApp 👇'%NM),
                ('Check out the menu of Almacén y Licorería RAVE (Urquiza 1052, Salta): wines, drinks, cigarettes and combos. Order via WhatsApp 👇','Check out the %s plans. Questions via WhatsApp 👇'%NM),
                ('Almacén y Licorería RAVE',NM),('Almacén y Licorería · Salta',LOC),('RAVE DIGITAL',NMU),('Club RAVE','Club '+NM),('class=\\"foot-brand\\">RAVE<','class=\\"foot-brand\\">%s<'%NMU),('alt=\\"RAVE','alt=\\"'+NM),('que RAVE guarde','que %s guarde'%NM),('RAVE Club',NM+' Club'),('<title>RAVE','<title>'+NM),
                ('Este menú incluye bebidas alcohólicas y tabaco.',''),('This menu includes alcoholic beverages and tobacco.','')]:
        h=h.replace(o,n)
    h=h.replace('--gold:#c9963e','--gold:%s'%c2).replace('--gold-deep:#dba854','--gold-deep:%s'%c2)
    h=h.replace('#side a.on{background:var(--gold);color:#1b1100;','#side a.on{background:var(--gold);color:#000;',1)
    h=h.replace('</style>','.btn.gold,.fk.gold,.fk.gold small,.cmp .btn.gold,html[data-theme=dark] .btn.gold,html[data-theme=dark] .fk.gold,html[data-theme=dark] .fk.gold small{color:#000!important}html[data-theme=dark] .cmp-tab.on{color:%s}html[data-theme=dark]{--gold2:%s}\n'%(lt,lt)+GYM_CSS+'\n'+theme+'\n'+DS_CSS+("\n#top>b,#side .brand,.total,.vuelto b,#as-dock .as-h b,.cmp fieldset.cmp-card legend,.cmp-total b,.kpi b{font-family:Fraunces,Georgia,serif!important}" if nc else "\nbody{font-family:'Plus Jakarta Sans',Poppins,system-ui,sans-serif!important}#top>b,#side .brand,.total,.vuelto b,#as-dock .as-h b,.cmp fieldset.cmp-card legend,.cmp-total b,.kpi b,.mlogo,.mph{font-family:Poppins,system-ui,sans-serif!important}")+'\n</style>',1)
    # tema del panel: oscuro por defecto y preferencia propia de este sitio (los repositorios comparten el origen raveholding.github.io)
    # V27.6 · el dominio raveholding.github.io es compartido por todas las demos y su localStorage puede llenarse
    # con datos de otras: si una preferencia chica no entra, se guarda en una cookie de ESTE sitio (ruta propia).
    LSFIX="""<script>(function(){try{var P=Storage.prototype,si=P.setItem,gi=P.getItem,ri=P.removeItem;if(P.__vbfix)return;P.__vbfix=1;
var path=(location.pathname.replace(/[^/]*$/,'')||'/'),ck=function(k){return 'vbls_'+encodeURIComponent(k).replace(/%/g,'_');},
rd=function(k){var n=ck(k)+'=',a=document.cookie.split('; ');for(var i=0;i<a.length;i++)if(a[i].indexOf(n)===0){try{return decodeURIComponent(a[i].slice(n.length));}catch(e){return null;}}return null;},
wr=function(k,v){document.cookie=ck(k)+'='+encodeURIComponent(v)+';path='+path+';max-age=31536000;SameSite=Lax';};
P.setItem=function(k,v){try{si.call(this,k,v);if(this===window.localStorage&&rd(k)!==null)document.cookie=ck(k)+'=;path='+path+';max-age=0';}catch(e){if(this===window.localStorage&&String(v).length<=1500&&location.protocol!=='file:'){try{ri.call(this,k);}catch(x){}wr(k,String(v));return;}throw e;}};
P.getItem=function(k){if(this===window.localStorage){var c=rd(k);if(c!==null)return c;}return gi.call(this,k);};
P.removeItem=function(k){ri.call(this,k);if(this===window.localStorage&&rd(k)!==null)document.cookie=ck(k)+'=;path='+path+';max-age=0';};}catch(e){}})();</script>"""
    _i=h.find('<script')
    if _i>=0 and 'P.__vbfix' not in h: h=h[:_i]+LSFIX+h[_i:]
    # tema: claro/oscuro propio de este sitio (origen compartido), arranca en oscuro
    h=h.replace("localStorage.getItem('rave.theme')","localStorage.getItem('%s')"%tkey).replace("localStorage.setItem('rave.theme',","localStorage.setItem('%s',"%tkey)
    h=h.replace("return THEMES[v]?v:'auto';}","return THEMES[v]?v:'dark';}",1)
    if "A.themeSet=" in h:
        h=h.replace("A.themeCycle=()=>{const o=['light','dark','auto'];","A.themeCycle=()=>{const o=['light','dark'];",1)
        h=h.replace("A.themeSet({dataset:{t:o[(o.indexOf(themePref())+1)%3]}});};","A.themeSet({dataset:{t:themeEff()==='dark'?'light':'dark'}});};",1)
    else:
        h=h.replace("A.themeCycle=()=>{const o=['auto','light','dark'];const n=o[(o.indexOf(themePref())+1)%3];","A.themeCycle=()=>{const n=themeEff()==='dark'?'light':'dark';",1)
    assert "localStorage.setItem('%s',"%tkey in h
    # reproductor de YouTube embebido dentro del sistema
    h=h.replace("frame-src https://www.google.com;","frame-src https://www.google.com https://www.youtube-nocookie.com;",1)

    h=h.replace("localStorage.setItem('rave.theme',n)","localStorage.setItem('%s',n)"%tkey,1)
    # vocabulario de gimnasio en la barra
    h=h.replace("club:{t:()=>IS_CLIENT?'Club RAVE':'Club de clientes'","club:{t:()=>'Club de %s'"%('alumnos' if nc else 'socios'),1)
    # menú público con la misma identidad (CSS sin comillas dobles ni barras: va dentro del documento del menú)
    i=h.find('const PUB_DOC="');j=h.find('<\\/style>',i)
    if i>=0 and j>0: h=h[:j]+(NC_PUB if nc else GYM_PUB)+h[j:]
    # V27.3 menú público rediseñado (gimnasio / entrenador)
    i=h.find('const PUB_DOC="')
    if i>=0:
        k=i+len('const PUB_DOC=')
        e=k+1
        while h[e]!='"':
            e+=2 if h[e]=='\\' else 1
        e+=1
        doc=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'capa-gimnasio','p11-pub.html') if os.path.exists('capa-gimnasio/p11-pub.html') else 'p11-pub.html').read()
        V=dict(NAME='Movimiento Inteligente' if nc else 'Gimnasio Demo',KEY='minc' if nc else 'svbgym',NC='true' if nc else 'false',WAFB='5493874484132',
          BG='#060b21' if nc else '#0a0a0a',BG2='#0b1440' if nc else '#121212',CARD='rgba(255,255,255,.06)' if nc else '#121212',
          ACC='#3de0c5' if nc else '#c6f135',ACC2='#6ff0da' if nc else '#d4ff4a',
          FD="'Fraunces',Georgia,serif" if nc else "'Poppins',system-ui,sans-serif",FU="'Jost',system-ui,sans-serif" if nc else "'Poppins',system-ui,sans-serif",
          BODYBG='radial-gradient(620px 480px at 10% 0%,rgba(61,224,197,.16),transparent 70%),radial-gradient(620px 520px at 95% 30%,rgba(255,106,169,.12),transparent 70%),#060b21' if nc else '#0a0a0a',
          FONTS='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family='+('Fraunces:wght@600;700;800&family=Jost:wght@400;500;600' if nc else 'Poppins:wght@400;500;600;700;800')+'&display=swap">')
        for a,b in V.items(): doc=doc.replace('__'+a+'__',b)
        kit=os.path.join(os.path.dirname(os.path.abspath(__file__)),'capa-gimnasio','vb-kit.js')
        if os.path.exists(kit): doc=doc.replace('/*VBKIT*/',open(kit).read()) # V29.6 · kit de tienda: chat, envío con seguimiento y «Mi cuenta»
        h=h[:k]+json.dumps(doc).replace('</','<\\/')+h[e:]
    if nc:
        h=h.replace("'<span class=\"demo-b\">DEMO DE EVALUACIÓN</span>'","''")
        h=h.replace('Demo de evaluación. Usuarios de prueba:','Usuarios iniciales (cambiá los PIN en Usuarios y permisos):')
    return h
GYM_CSS='''.th-seg [data-t=auto]{display:none!important}.g-idle{border:2px dashed var(--line,#ccc);border-radius:14px;padding:1.2rem;text-align:center;display:flex;flex-direction:column;gap:.3rem}
.g-gate{border-radius:14px;padding:1rem 1.1rem;border:2px solid}.g-gate.ok{background:var(--okbg);border-color:var(--ok);color:var(--ok)}.g-gate.warn{background:var(--warnbg);border-color:#c98a00;color:#8a5a00}.g-gate.bad{background:var(--redbg);border-color:var(--red);color:var(--red)}.g-gate.mute{border-color:var(--line,#ccc)}
html[data-theme=dark] .g-gate.warn{color:#f3c76a}.g-gt{font-weight:800;letter-spacing:.08em;font-size:.85rem}.g-gn{font-weight:700;font-size:1.6rem}.g-gate ul{margin:.4rem 0 0;padding-left:1.1rem}
.g-meter{height:8px;border-radius:99px;background:rgba(127,127,127,.22);overflow:hidden;margin:.3rem 0}.g-meter i{display:block;height:100%;background:var(--gold);border-radius:99px}.g-meter.full i{background:var(--red)}
.g-days{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:.8rem;margin-bottom:1rem}.g-cls{border-top:1px solid rgba(127,127,127,.2);padding:.5rem 0;display:flex;flex-direction:column;gap:.25rem}
.g-bars{display:grid;grid-template-columns:repeat(8,1fr);gap:.4rem;align-items:end;height:130px}.g-bars div{display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%;font-size:.72rem;gap:.15rem}.g-bars i{display:block;width:70%;background:var(--gold);border-radius:6px 6px 0 0;min-height:2px}
.g-kiosk{position:fixed;inset:0;z-index:9000;background:var(--bg,#fff);overflow:auto;padding:1.2rem}.g-kin{max-width:860px;margin:0 auto;display:flex;flex-direction:column;gap:1rem}.g-clock{font-weight:700;font-size:1.6rem}
.g-home{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:1rem;align-items:start}.g-home>.g-hero{grid-column:1/-1}.g-main{display:flex;flex-direction:column;gap:1rem;min-width:0}.g-side{display:flex;flex-direction:column;gap:.8rem;min-width:0}
@media (max-width:1100px){.g-home{grid-template-columns:1fr}}
.g-hero{position:relative;overflow:hidden;border-radius:22px;min-height:230px;display:flex;align-items:center;background:linear-gradient(110deg,#0d0d0d 0%,#1c1f14 55%,#2b3510 100%);color:#fff;border:1px solid rgba(255,255,255,.06)}
.g-hero .g-art{position:absolute;right:0;top:0;height:100%;width:58%;opacity:.95;-webkit-mask-image:linear-gradient(90deg,transparent,#000 35%);mask-image:linear-gradient(90deg,transparent,#000 35%)}
.g-hero-t{position:relative;z-index:1;padding:1.6rem 2rem;max-width:560px}.g-kick{font-size:.78rem;font-weight:700;letter-spacing:.14em;opacity:.9}.g-hero h2{font-size:clamp(1.7rem,3.2vw,2.6rem);line-height:1.08;margin:.3rem 0 .5rem;font-weight:800;letter-spacing:-.01em;color:#fff}.g-hero h2 b{color:var(--gold)}.g-hero p{margin:0 0 1rem;opacity:.85}
.g-hero .btn:not(.gold){background:rgba(255,255,255,.08);color:#fff;border-color:rgba(255,255,255,.2)}
.g-hero-logo{position:absolute;right:2rem;top:50%;transform:translateY(-50%);height:82%;max-height:200px;border-radius:20px;box-shadow:0 0 60px rgba(61,224,197,.35)}
.g-ico{display:inline-grid;place-items:center;width:36px;height:36px;border-radius:10px;background:rgba(127,127,127,.15);color:var(--gold)}.g-ico svg{width:20px;height:20px}
.g-stat{display:flex;flex-direction:column;gap:.6rem;cursor:pointer}.g-big{font-size:1.9rem;font-weight:800;line-height:1}.g-ring{flex:none;color:inherit}
.g-tiles{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.8rem}.g-tile{position:relative;border:0;padding:0;border-radius:16px;overflow:hidden;cursor:pointer;aspect-ratio:4/3;background:#111;color:inherit}.g-tile .g-art{width:100%;height:100%;display:block}
.g-tag{position:absolute;left:.6rem;right:.6rem;bottom:.6rem;background:var(--gold);color:#000;font-weight:700;border-radius:10px;padding:.5rem;font-size:.92rem;text-align:center}
.g-serv{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:.8rem}.g-svc{display:flex;flex-direction:column;gap:.35rem;border:1px solid var(--line);background:rgba(127,127,127,.06);border-radius:16px;padding:.5rem;cursor:pointer;text-align:center;color:inherit;font:inherit}.g-svc .g-art{width:100%;aspect-ratio:16/10;border-radius:12px;display:block}.g-svc b{font-size:.86rem;letter-spacing:.04em;text-transform:uppercase}.g-svc span{font-size:.78rem;color:var(--mut)}
@media (max-width:760px){.g-tiles{grid-template-columns:1fr 1fr}.g-serv{grid-template-columns:1fr 1fr}.g-hero .g-art{width:100%;opacity:.25}.g-hero-logo{opacity:.25}}
.g-mini{display:grid;grid-template-columns:repeat(3,1fr);text-align:center;gap:.4rem}.g-mini div{display:flex;flex-direction:column;gap:.1rem}.g-mini span{font-size:.78rem;color:var(--mut)}.g-acc{color:var(--gold);font-size:1.25rem}
html:not([data-theme=dark]) .g-acc{color:var(--gold2)}
.g-kcal b{display:block;font-size:1.05rem}.g-pb{display:grid;grid-template-columns:120px 1fr;gap:.6rem;align-items:center;font-size:.8rem;margin-top:.35rem}
.g-pair .card{display:flex;flex-direction:column;gap:.3rem}
.g-plan{display:flex;gap:.8rem;align-items:center;text-align:left;width:100%;cursor:pointer;color:inherit;font:inherit}.g-plan .g-art{width:84px;height:64px;border-radius:12px;flex:none}.g-plan b{display:block}.g-plan .g-meter{margin-top:.4rem}
.g-pill{font-size:.72rem;font-weight:700;background:var(--gold);color:#000;border-radius:99px;padding:.2rem .55rem;flex:none}'''
DS_CSS='''
/* ===== Sistema de diseño VB · capa SaaS (V28.2) ===== */
body{-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
.card{transition:border-color .2s ease,box-shadow .25s ease,transform .2s ease}
html[data-theme=dark] .card{backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);box-shadow:0 1px 0 rgba(255,255,255,.03) inset}
.card:hover{border-color:color-mix(in srgb,var(--gold) 28%,var(--line))}
.grid{gap:1rem}
.card.kpi{position:relative;overflow:hidden;padding:1.05rem 1.15rem;transition:transform .2s ease,border-color .2s ease,box-shadow .25s ease}
.card.kpi:hover{transform:translateY(-2px);border-color:color-mix(in srgb,var(--gold) 55%,transparent);box-shadow:0 0 0 1px color-mix(in srgb,var(--gold) 22%,transparent),0 16px 36px -18px color-mix(in srgb,var(--gold) 55%,transparent)}
.card.kpi b,.kpi b{font-family:inherit!important;font-weight:700;font-variant-numeric:tabular-nums;letter-spacing:-.02em}
.card.kpi::after{content:"";position:absolute;inset:auto -30% -60% auto;width:70%;height:120%;background:radial-gradient(closest-side,color-mix(in srgb,var(--gold) 14%,transparent),transparent);pointer-events:none}
.btn{transition:transform .12s ease,background-color .2s ease,border-color .2s ease,box-shadow .2s ease}
.btn:active{transform:scale(.97)}
.btn.gold:hover,.btn.on:hover{box-shadow:0 8px 22px -8px color-mix(in srgb,var(--gold) 70%,transparent)}
:focus-visible{outline:3px solid color-mix(in srgb,var(--gold) 70%,transparent)!important;outline-offset:2px}
input:focus,select:focus,textarea:focus{border-color:var(--gold)!important;box-shadow:0 0 0 3px color-mix(in srgb,var(--gold) 22%,transparent)!important;outline:none}
table thead th{font-size:.74rem;letter-spacing:.06em;text-transform:uppercase;color:var(--mut);font-weight:700}
table tbody tr{transition:background-color .15s ease}
table tbody tr:hover{background:color-mix(in srgb,var(--gold) 6%,transparent)}
.tag{border-radius:999px}
html[data-theme=dark] .dlg{background:rgba(18,18,21,.92)!important;border:1px solid #27272a;backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);box-shadow:0 30px 80px -20px rgba(0,0,0,.7)}
.ov{backdrop-filter:blur(4px);-webkit-backdrop-filter:blur(4px)}
#toast div{backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}
html[data-theme=dark] #toast div:not(.e):not(.gp-undo){background:rgba(24,24,27,.92)}
.ux-tabs a{transition:color .2s ease,border-color .2s ease}
.gp-live{display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--ok,#22c55e);box-shadow:0 0 0 0 color-mix(in srgb,var(--ok,#22c55e) 60%,transparent);animation:gpPulse 1.8s infinite;margin-right:.4rem;vertical-align:middle}
@keyframes gpPulse{70%{box-shadow:0 0 0 9px transparent}100%{box-shadow:0 0 0 0 transparent}}
.gp-feed{list-style:none;margin:.5rem 0 0;padding:0;display:flex;flex-direction:column;gap:.35rem}.gp-feed li{display:flex;gap:.5rem;align-items:center;font-size:.86rem}.gp-feed li span:first-child{opacity:.6;font-variant-numeric:tabular-nums;min-width:3.2em}
@media (prefers-reduced-motion:reduce){.card,.card.kpi,.btn,table tbody tr,.gp-live{transition:none!important;animation:none!important}.card.kpi:hover{transform:none}}
'''
GYM_THEME='''html[data-theme=dark]{--ink:#fafafa;--bg:#09090b;--card:rgba(24,24,27,.72);--line:#27272a;--mut:#a1a1aa;--selbg:#2a3312;--gold:#c6f135;--gold2:#c6f135;--okbg:#18301c;--ok:#7ee28f}
html{--gold:#c6f135}html:not([data-theme=dark]){--gold2:#5b7a00}
#side,html[data-theme=dark] #side{background:#0c0c0e!important;border-right:1px solid #1f1f23}
/* V29.4 · retoques visuales: PedidosYa no aplica a un gimnasio (sigue disponible con Ctrl + K); tableros de 8 indicadores en 2 filas de 4 */
#side a[data-ux=pedidos]{display:none}
@media (min-width:900px){.grid.g4:has(> .kpi:nth-child(8):last-child){grid-template-columns:repeat(4,1fr)}}
#side a{border-radius:12px}#side a.on,#side a.on:hover{background:var(--gold)!important;color:#000!important}
.ux-pos-btn{box-shadow:0 6px 18px rgba(198,241,53,.22)!important}
html[data-theme=dark] #top{background:rgba(9,9,11,.82)!important;border-color:#27272a!important;backdrop-filter:blur(12px)}
.card{border-radius:18px}html[data-theme=dark] .card{border-color:#27272a}
h1,h2,h3{font-family:Poppins,system-ui,sans-serif!important;font-weight:700;letter-spacing:-.01em}
html[data-theme=dark] .ux-tabs a.on{color:var(--gold);border-color:var(--gold)}
html[data-theme=dark] .btn.on{background:var(--gold);color:#000;border-color:var(--gold)}'''
NC_CSS='''html[data-theme=dark]{--ink:#eaeefb;--bg:#060b21;--card:rgba(255,255,255,.065);--line:rgba(255,255,255,.13);--mut:#9ea9cc;--selbg:rgba(61,224,197,.14);--gold:#3de0c5;--gold2:#3de0c5;--okbg:rgba(52,211,153,.15);--ok:#34d399;--redbg:rgba(255,93,108,.16);--red:#ff5d6c;--warnbg:rgba(255,184,92,.16)}
html{--gold:#3de0c5}html:not([data-theme=dark]){--gold2:#0a8a78}
html[data-theme=dark] body{background:radial-gradient(520px 420px at 12% 6%,rgba(61,224,197,.20),transparent 70%),radial-gradient(560px 460px at 94% 20%,rgba(86,110,255,.20),transparent 70%),radial-gradient(620px 520px at 60% 100%,rgba(255,106,169,.16),transparent 70%),#060b21 fixed}
body{font-family:Jost,'Segoe UI',system-ui,sans-serif!important}
h1,h2,h3,.g-big,.g-gn{font-family:Fraunces,Georgia,serif!important;font-weight:600;letter-spacing:-.01em}
#side,html[data-theme=dark] #side{background:rgba(4,8,28,.94)!important;border-right:1px solid rgba(255,255,255,.08)}
#side a{border-radius:12px}#side a.on,#side a.on:hover{background:linear-gradient(90deg,#3de0c5,#7ff0dd)!important;color:#04122a!important}
.ux-pos-btn{background:linear-gradient(90deg,#3de0c5,#ff6aa9)!important;color:#04122a!important;box-shadow:0 8px 24px rgba(61,224,197,.25)!important}
html[data-theme=dark] #top{background:rgba(6,11,33,.85)!important;border-color:rgba(255,255,255,.08)!important;backdrop-filter:blur(14px)}
html[data-theme=dark] .card{backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);box-shadow:inset 0 1px 0 rgba(255,255,255,.16),0 12px 40px rgba(0,0,0,.35)!important;border-radius:20px}
html[data-theme=dark] .dlg{background:#0d1533!important;border:1px solid rgba(255,255,255,.12)}
html[data-theme=dark] input,html[data-theme=dark] select,html[data-theme=dark] textarea{background:rgba(4,10,34,.65)!important;border-color:rgba(255,255,255,.16)!important}
html[data-theme=dark] .ux-tabs a.on{color:#3de0c5;border-color:#3de0c5}
html[data-theme=dark] .btn.on{background:#3de0c5;color:#04122a;border-color:#3de0c5}
.g-hero.nc{background:radial-gradient(420px 300px at 85% 40%,rgba(61,224,197,.35),transparent 70%),radial-gradient(380px 300px at 60% 110%,rgba(255,106,169,.30),transparent 70%),linear-gradient(120deg,#060b21,#0b1440)}
.g-hero.nc h2 b{background:linear-gradient(90deg,#3de0c5,#ff6aa9);-webkit-background-clip:text;background-clip:text;color:transparent}
.g-tag,.g-pill{background:linear-gradient(90deg,#3de0c5,#7ff0dd)!important;color:#04122a!important}'''
GYM_PUB=' :root,:root[data-theme],html{--cream:#161616!important;--card-bg:#222222!important;--ink:#f4f4f5!important;--line:#303030!important;--muted:#a1a1aa!important;--charcoal:#0f0f0f!important;--charcoal-2:#0f0f0f!important;--gold:#c6f135!important;--gold-deep:#c6f135!important;color-scheme:dark} body{background:#161616!important;color:#f4f4f5} '
NC_PUB=' :root,:root[data-theme],html{--cream:#060b21!important;--card-bg:rgba(255,255,255,.07)!important;--ink:#eaeefb!important;--line:rgba(255,255,255,.14)!important;--muted:#9ea9cc!important;--charcoal:#0b1440!important;--charcoal-2:#0b1440!important;--gold:#3de0c5!important;--gold-deep:#3de0c5!important;color-scheme:dark} body{background:radial-gradient(520px 420px at 12% 6%,rgba(61,224,197,.22),transparent 70%),radial-gradient(560px 460px at 94% 20%,rgba(86,110,255,.2),transparent 70%),radial-gradient(620px 520px at 60% 100%,rgba(255,106,169,.18),transparent 70%),#060b21 fixed!important;color:#eaeefb} '

vbj='const VB_BANNER="data:image/webp;base64,'+base64.b64encode(open('assets/vb-banner.webp','rb').read()).decode()+'";\n'
html=head+'\n'+vbj+B('build/p0-data.js')+B('build/p0-pub.js')+"const SOCIAL_ICONS_OK=1;\n"+B('build/qr.js')+'\n'+'\n'.join(B(p) for p in parts)+'\n</script>\n</body></html>\n'
if KINI: html=kini_brand(html)
if PROFILE in('solo','v3'): html=solo_brand(html,PROFILE=='v3')
if PROFILE in('gym','nc'): html=gym_brand(html,PROFILE=='nc')
# V26.69 · app instalable (PWA): manifiesto del sistema, manifiesto del Club, service worker e íconos junto al HTML
APPN={'cliente':('AlmacenRAVE','RAVE','Club RAVE'),'kini':('Kini Distribuidora','Kini','Club Kini'),'v3':('Sistema VB Empresas','VB','Club VB'),'solo':('Sistema VB','VB','Club VB'),'gym':('Mi Gimnasio','Mi Gimnasio','Club Mi Gimnasio'),'nc':('Movimiento Inteligente','Mov. Inteligente','Club Movimiento')}.get('cliente' if V=='cliente' else PROFILE,('Sistema RAVE','RAVE','Club RAVE'))
html=html.replace('<meta name="theme-color" content="#242220">','<meta name="theme-color" content="#242220">\n<link rel="manifest" id="pwa-man" href="app.webmanifest">\n<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-title" content="%s">\n<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">'%APPN[1],1)
html=html.replace("base-uri 'none'","manifest-src 'self'; worker-src 'self'; base-uri 'none'",1)
def pwa_files(d):
    from PIL import Image,ImageDraw,ImageFont
    def icon(n,mask=False):
        bg='#242220'
        if not KINI and PROFILE not in('solo','v3'): bg=Image.open('build/logo_public.png').convert('RGB').getpixel((3,3))
        im=Image.new('RGB',(n,n),bg);dr=ImageDraw.Draw(im)
        if not KINI and PROFILE not in('solo','v3'):
            lg=Image.open('build/logo_public.png').convert('RGB');w=int(n*(.62 if mask else .82));h=int(lg.height*w/lg.width);lg=lg.resize((w,h),Image.LANCZOS);im.paste(lg,((n-w)//2,(n-h)//2))
        else:
            ft=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(n*(.42 if mask else .55)));t=APPN[1][:2]
            bb=dr.textbbox((0,0),t,font=ft);dr.text(((n-bb[2]-bb[0])/2,(n-bb[3]-bb[1])/2-bb[1]/2),t,font=ft,fill='#c9963e')
        return im
    for n in (180,192,512):icon(n).save(os.path.join(d,'app-%d.png'%n),optimize=True)
    icon(512,True).save(os.path.join(d,'app-512m.png'),optimize=True)
    ic=[{'src':'app-192.png','sizes':'192x192','type':'image/png'},{'src':'app-512.png','sizes':'512x512','type':'image/png'},{'src':'app-512m.png','sizes':'512x512','type':'image/png','purpose':'maskable'}]
    base={'lang':'es-AR','dir':'ltr','display':'standalone','display_override':['standalone','minimal-ui'],'background_color':'#242220','theme_color':'#242220','scope':'./','icons':ic}
    m1=dict(base,id='./?app=sistema',name=APPN[0]+' · Sistema',short_name=APPN[1],description='Sistema de gestión: ventas, caja, stock, clientes, reparto y seguridad.',start_url='./#acceso',orientation='any',categories=['business','productivity'],
            shortcuts=[{'name':'Vender','url':'./#panel/vender'},{'name':'Reparto','url':'./#panel/reparto'},{'name':'Mi hoja de ruta','url':'./#panel/copiloto'}])
    m2=dict(base,id='./?app=club',name=APPN[2],short_name=APPN[2][:12],description='Tu tarjeta del Club, beneficios, pedidos y contacto con el local.',start_url='./#mitarjeta',orientation='portrait',categories=['shopping','lifestyle'])
    json.dump(m1,open(os.path.join(d,'app.webmanifest'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    json.dump(m2,open(os.path.join(d,'club.webmanifest'),'w',encoding='utf8'),ensure_ascii=False,indent=1)
    sw=open('pwa-sw.js',encoding='utf8').read().replace('__NS__',build['db']).replace('__VER__',build['ver']+' '+V)
    open(os.path.join(d,'sw.js'),'w',encoding='utf8').write(sw)
open(out,'w',encoding='utf8').write(html)
_gd=os.path.dirname(os.path.abspath(out))
if PROFILE in('gym','nc'):
    GYM_PWA=1
    _sw=os.path.join(_gd,'sw.js');_old=open(_sw,encoding='utf8').read() if os.path.exists(_sw) else None
    pwa_files(_gd)
    if _old is not None: open(_sw,'w',encoding='utf8').write(_old)
    from PIL import Image
    _src=os.path.join(_gd,'icon-512.png')
    if os.path.exists(_src):
        _im=Image.open(_src).convert('RGB')
        for n in (180,192,512):_im.resize((n,n),Image.LANCZOS).save(os.path.join(_gd,'app-%d.png'%n),optimize=True)
        _bg=_im.getpixel((3,3));_m=Image.new('RGB',(512,512),_bg);_s=_im.resize((400,400),Image.LANCZOS);_m.paste(_s,(56,56));_m.save(os.path.join(_gd,'app-512m.png'),optimize=True)
    _nm=('Movimiento Inteligente','Mov. Inteligente') if PROFILE=='nc' else ('Mi Gimnasio','Mi Gimnasio')
    _col='#060b21' if PROFILE=='nc' else '#0a0a0a'
    for _f,_d in (('app.webmanifest',dict(name=_nm[0]+' · Sistema',short_name=_nm[1],description='Gestión del '+('entrenamiento' if PROFILE=='nc' else 'gimnasio')+': socios, cuotas, acceso, clases, rutinas, caja y atención al cliente.',shortcuts=[{'name':'Socios','url':'./#panel/gsocios'},{'name':'Acceso','url':'./#panel/gacceso'},{'name':'Atención al cliente','url':'./#panel/crm'}])),('club.webmanifest',dict(name=_nm[0]+' · Club',short_name=_nm[1][:12]))):
        _p=os.path.join(_gd,_f);_j=json.load(open(_p,encoding='utf8'));_j.update(_d);_j['background_color']=_j['theme_color']=_col
        json.dump(_j,open(_p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
else:
    pwa_files(_gd)
m=re.search(r'\n<script>\n(.*?)\n</script>\n</body>',html,re.S)
open('all.js','w',encoding='utf8').write(m.group(1))
subprocess.check_call(['node','--check','all.js'])
print('BUILD OK',V,out,len(html))
