#!/usr/bin/env python3
"""V27.50 demos · agrega al final de index.html el rediseño de pantallas de Almacén RAVE (Inventario, Caja, Mermas, orden en celular,
secciones plegables, diseño profesional en computadora). Uso: python3 tools/vb_diseno.py index.html  (se puede repetir: reemplaza el bloque)."""
import sys,os,re
p=sys.argv[1];s=open(p,encoding='utf8').read()
js=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'vb_diseno.js'),encoding='utf8').read()
# p38 (historial de precios) depende del módulo de gestión de precios: sólo si la demo lo trae
if 'function giHistHTML' not in s: js=re.sub(r'/\* >>> p38-precios-secciones\.js \*/.*?(?=/\* >>> secciones)','',js,flags=re.S)
s=re.sub(r'<script id="vb-diseno">.*?</script>\n?','',s,flags=re.S)
i=s.rfind('</body>');s=s[:i]+'<script id="vb-diseno">'+js.replace('</script','<\\/script')+'</script>\n'+s[i:]
open(p,'w',encoding='utf8').write(s);print('diseño ok',p)
