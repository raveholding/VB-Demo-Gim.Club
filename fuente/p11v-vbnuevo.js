/* ===== V27.45 · Estética Vincular Business (capa de presentación común de las demos) =====
   Configuración en window.VBN_CFG (antes de este archivo): sec (secciones en orden), of (pantalla → sección),
   emo (pantalla → ícono), groups (entradas con pestañas), qa (botones grandes del Resumen), names (nombre visible de cada sección).
   · Barra lateral en secciones claras con íconos de color, sin duplicados.
   · «¿Qué querés hacer?» arriba del Resumen con botones grandes.
   · Cajas cerradas con un corte Z sellado por día (datos de ejemplo).
   · Finanzas y Contabilidad no se muestran (se habilitan sólo si el cliente las pide).
   Sólo presentación y datos de ejemplo: no cambia permisos ni cómo se cobra. */
const VBN_CSS=`
#qa-box{margin:0 0 1rem}
#qa-box h2{font-size:1.05rem;margin:0 0 .6rem}
#qa-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(148px,1fr));gap:.7rem}
#qa-grid button{display:flex;align-items:center;gap:.7rem;min-height:72px;padding:.8rem 1rem;border-radius:18px;border:1px solid var(--line);background:var(--card);color:var(--ink);font:700 1.05rem/1.2 inherit;text-align:left;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.06);transition:transform .08s,border-color .15s}
#qa-grid button:hover,#qa-grid button:focus-visible{border-color:var(--gold)}
#qa-grid button:active{transform:scale(.97)}
#qa-grid button .qi{font-size:1.85rem;line-height:1;flex:none}
#qa-grid button small{display:block;font-weight:500;font-size:.78rem;color:var(--mut);margin-top:.15rem}
#qa-grid button.pri{background:linear-gradient(135deg,var(--gold),color-mix(in srgb,var(--gold) 65%,#fff));color:var(--vbn-pri-ink,#fff);border-color:transparent;box-shadow:0 10px 24px color-mix(in srgb,var(--gold) 35%,transparent)}
#qa-grid button.pri small{color:var(--vbn-pri-ink,#fff);opacity:.85}
#qa-grid button.warn{border-color:#d9a441}
#side a[data-ux] .qs-e{display:inline-grid;place-items:center;flex:none;width:1.7rem;font-size:1.15rem;line-height:1}
#side a.ux-pos-btn .qs-e{font-size:1.25rem}
#side .ux-sec{letter-spacing:.3px}
body.vb-dlg-open #vbg-pill,body.vb-dlg-open .vbk-fab{display:none!important}
@media(min-width:901px) and (max-width:2100px){#top #devtag{display:none}#top .ux-search{max-width:220px}}
@media(max-width:560px){#as-open{font-size:0!important;padding:.45rem .65rem!important;min-width:0}#as-open::before{content:"✨";font-size:1.1rem}}
@media(max-width:600px){#qa-grid{grid-template-columns:repeat(2,minmax(0,1fr))}#qa-grid button{min-width:0;padding:.7rem .6rem;gap:.5rem;font-size:1rem}#qa-grid button>span:last-child{min-width:0;overflow-wrap:anywhere}#qa-grid button.pri{grid-column:1/-1;min-height:80px;font-size:1.2rem}}
@media(max-width:900px){#vb-tab button{min-height:56px}#view{padding-bottom:6.5rem!important}#top a[href="#menu"]{display:none!important}#top{overflow-x:auto;scrollbar-width:none}#top::-webkit-scrollbar{display:none}}`;
{const st=document.createElement('style');st.id='vbn-css';st.textContent=VBN_CSS;document.head.appendChild(st);}
const VBN=window.VBN_CFG||{};
if(VBN.priInk)document.documentElement.style.setProperty('--vbn-pri-ink',VBN.priInk);
const VBN_BASE_EMO={vender:'🛒',inicio:'📊',centro:'✨',caja:'💵',presup:'📝',club:'⭐',clientes:'👥',crm:'💬',push:'🔔',inventario:'📦',mermas:'♻️',proveedores:'🤝',precios:'🏷️',etiquetas:'🏷️',
 personal:'🕒',equipo:'🕒',rrhh:'🧑‍💼',portal:'🙋',tareas:'✅',seguridad:'🛡️',menuadmin:'🌐',legal:'⚖️',reparto:'🚚',copiloto:'🗺️',pedidos:'🛵',
 config:'⚙️',modulos:'🧩',roles:'🔐',auditoria:'🕵️',integ:'🔌',impex:'📤',dispositivos:'🖨️',nube:'☁️',copias:'💾'};
const VBN_BASE_OF={inicio:'Resumen',centro:'Resumen',caja:'Ventas y caja',cajasx:'Ventas y caja',arqueo:'Ventas y caja',cierres:'Ventas y caja',presup:'Ventas y caja',
 clientes:'Clientes',fidel:'Clientes',fidplus:'Clientes',monedero:'Clientes',cupones:'Clientes',crm:'Clientes',push:'Clientes',botwa:'Clientes',
 inventario:'Productos y stock',mermas:'Productos y stock',proveedores:'Productos y stock',precios:'Productos y stock',etiquetas:'Productos y stock',
 personal:'Equipo',rrhh:'Equipo',portal:'Equipo',tareas:'Equipo',seguridad:'Equipo',menuadmin:'Menú y web',legal:'Menú y web',
 config:'Sistema',modulos:'Sistema',roles:'Sistema',auditoria:'Sistema',integ:'Sistema',impex:'Sistema',dispositivos:'Sistema',nube:'Sistema',copias:'Sistema'};
const VBN_SEC=VBN.sec||['Resumen','Ventas y caja','Productos y stock','Clientes','Equipo','Menú y web','Sistema','Otros'];
const VBN_OF=Object.assign({},VBN_BASE_OF,VBN.of||{});
const VBN_EMO=Object.assign({},VBN_BASE_EMO,VBN.emo||{});
function vbnSecs(){try{Object.keys(VBN_OF).forEach(k=>{UX_SEC_OF[k]=VBN_OF[k];});Object.keys(UX_SEC_OF).forEach(k=>{if(!VBN_SEC.includes(UX_SEC_OF[k]))UX_SEC_OF[k]=VBN_OF[k]||'Otros';});
 if(UX_SEC_ORDER.join('|')!==VBN_SEC.join('|'))UX_SEC_ORDER.splice(0,UX_SEC_ORDER.length,...VBN_SEC);
 if(!vbnSecs.g){vbnSecs.g=1;Object.assign(UX_GROUPS,{equipo:{t:()=>'Personal y RR. HH.',icon:'users',items:[['personal','Personal y fichaje'],['rrhh','Recursos Humanos'],['portal','Mi portal'],['tareas','Tareas y organigrama']]}},VBN.groups||{});
  if(VBN.navAfter&&Array.isArray(NAV))VBN.navAfter.forEach(([k,after])=>{const i=NAV.findIndex(x=>x[0]===k);if(i<0)return;const g=NAV.splice(i,1)[0];const j=NAV.findIndex(x=>x[0]===after);NAV.splice(j>=0?j+1:NAV.length,0,g);});}}catch(e){}}
vbnSecs();
{const _h=window.uxSecHook;window.uxSecHook=k=>{const n=VBN.names&&VBN.names[k];const v=typeof n==='function'?n():n;return v||(_h&&_h(k))||'';};}
function vbnSide(){const sd=document.getElementById('side');if(!sd)return;
 if(VBN.order){let prev=null;VBN.order.forEach(k=>{const a=sd.querySelector('a[data-ux="'+k+'"]');if(!a)return;if(prev&&prev.parentNode===a.parentNode&&prev.nextSibling!==a)prev.after(a);prev=a;});}
 sd.querySelectorAll('.ux-sec[data-s]').forEach(x=>{const n=VBN.names&&VBN.names[x.dataset.s];const v=typeof n==='function'?n():n;const sp=x.querySelector('.sp');if(v&&sp&&sp.textContent!==v)sp.textContent=v;});
 sd.querySelectorAll('a[data-ux]').forEach(a=>{let e=VBN_EMO[a.dataset.ux]||VBN_EMO[a.dataset.id];if(typeof e==='function')e=e();if(!e)return;const old=a.querySelector('.qs-e');if(old){if(old.textContent!==e)old.textContent=e;return;}
  const ic=a.querySelector('svg');const s=document.createElement('span');s.className='qs-e';s.setAttribute('aria-hidden','true');s.textContent=e;if(ic)ic.replaceWith(s);else a.insertBefore(s,a.firstChild);});}
function vbnVis(k){try{return uxVis(k);}catch(e){return false;}}
function vbnPaint(){if(curScreen!=='inicio')return;const v=$('#view');if(!v||$('#qa-box',v))return;const L=(VBN.qa?VBN.qa():[]).filter(Boolean);if(!L.length)return;
 const b=document.createElement('section');b.id='qa-box';b.setAttribute('aria-label','Accesos rápidos');
 b.innerHTML=`<h2>¿Qué querés hacer?</h2><div id="qa-grid">${L.map(([id,ic,t,d,c],i)=>`<button type="button" data-qa="${id}" data-i="${i}" class="${c||''}"><span class="qi" aria-hidden="true">${ic}</span><span>${esc(t)}<small>${esc(d||'')}</small></span></button>`).join('')}</div>`;
 const h=v.querySelector('h1');const at=h&&h.parentNode===v?h.nextSibling:(h&&h.closest('#view>*')?h.closest('#view>*').nextSibling:v.firstChild);v.insertBefore(b,at);
 b.addEventListener('click',e=>{const x=e.target.closest('[data-qa]');if(!x)return;const it=L[+x.dataset.i];if(it&&typeof it[5]==='function')return it[5]();go(x.dataset.qa);});}
{const _sp=showPanel;showPanel=function(){vbnSecs();try{VBN.before&&VBN.before();}catch(e){}const r=_sp.apply(this,arguments);try{vbnSide();vbnPaint();VBN.after&&VBN.after();}catch(e){}return r;};}
/* Demo VB · cierres de caja de ejemplo: un turno por día con su corte Z sellado (sólo si la demo no tiene cierres). */
(function(){
 function seed(){
  if(typeof S!=='object'||!S||!Array.isArray(S.closures)||!Array.isArray(S.sales)||typeof sha256!=='function')return false;
  if(S.closures.length||(S.cfg&&S.cfg.vbCierresSeed))return true;
  const hoy=dkey(Date.now());const byDay={};
  S.sales.forEach(s=>{if(!/^hist/.test(String(s.sessId||''))||s.status==='anulada')return;const d=dkey(s.ts);if(d>=hoy)return;(byDay[d]=byDay[d]||[]).push(s);});
  {const b0=new Date(hoy+'T00:00:00').getTime(),ini=b0+9*3600000,fin=Date.now()-10*60000;
   const T=S.sales.filter(s=>dkey(s.ts)===hoy&&s.demo).sort((a,b)=>a.ts-b.ts);
   if(T.length&&fin>ini&&T.some(s=>s.ts<b0+8*3600000))T.forEach((s,k)=>{s.ts=ini+Math.round((k+0.5)/T.length*(fin-ini));});}
  /* si hoy todavía no hay ventas de ejemplo, se suman algunas desde la apertura hasta ahora (copiadas de ayer) */
  {const b0=new Date(hoy+'T00:00:00').getTime(),ini=b0+9.5*3600000,fin=Date.now()-10*60000;
   if(fin>ini&&!S.sales.some(s=>dkey(s.ts)===hoy)){const ay=S.sales.filter(s=>dkey(s.ts)===dkey(b0-12*3600000)&&s.status!=='anulada').sort((x,y)=>x.ts-y.ts);
    let os=S.sessions.find(x=>!x.closedAt&&String(x.caja||1)==='1')||S.sessions.find(x=>!x.closedAt);
    if(!os){const reg=(S.registers||[])[0]||{};os={id:'hoy-'+hoy.replace(/-/g,''),caja:1,regId:reg.id||'r1',regName:reg.name||'Caja 1',branchId:reg.branchId||'',openedBy:(S.users&&S.users[0]&&S.users[0].name)||'ADMIN',openedAt:b0+9*3600000,opening:5000000,closedAt:0,demo:true};S.sessions.push(os);}
    const n=Math.min(ay.length,Math.max(2,Math.round((fin-ini)/3600000*1.5)));
    for(let k=0;k<n;k++){const o=JSON.parse(JSON.stringify(ay[(k*3)%ay.length]));o.id='hy'+k+'_'+hoy.replace(/-/g,'');o.ts=ini+Math.round((k+0.5)/n*(fin-ini));if(os){o.sessId=os.id;o.caja=os.caja||1;}delete o.arca;delete o.cae;S.sales.push(o);}}}
  /* historial de 5 semanas: se completan los días anteriores copiando la forma de días reales (para gráficos y comparativos completos) */
  {const src=Object.keys(byDay).sort();if(src.length&&src.length<30){const first=new Date(hoy+'T00:00:00').getTime();let seq=0;
    for(let j=1;j<=35;j++){const base=first-j*864e5;const d=dkey(base+12*3600000);if(byDay[d])continue;const dow=new Date(base+12*3600000).getDay();if(dow===0&&j%2)continue;
     const tpl=byDay[src[(j*3)%src.length]];const f=dow===6?1.15:dow===1?0.85:1;const n=Math.max(2,Math.round(tpl.length*f*(0.55+((j*37)%30)/100)*(1-j/35*0.3)));
     const L=[];for(let k=0;k<n;k++){const o=JSON.parse(JSON.stringify(tpl[k%tpl.length]));o.id='hx'+(seq++)+'_'+d.replace(/-/g,'');o.ts=base+9*3600000+Math.round((k+0.5)/n*11*3600000);o.sessId='hist-demo';o.demo=true;delete o.arca;delete o.cae;L.push(o);}
     S.sales.push(...L);byDay[d]=L;}
    const cnt={};S.sales.filter(s=>s.demo&&/^\d+-\d+$/.test(s.n||'')).sort((a,b)=>a.ts-b.ts).forEach(s=>{const c=String(s.caja||1);cnt[c]=(cnt[c]||0)+1;s.n=c+'-'+cnt[c];});}}
  const dias=Object.keys(byDay).sort();if(!dias.length)return true;
  const NOM={efectivo:'Efectivo',debito:'Débito',credito:'Crédito',qr:'QR / Mercado Pago',transferencia:'Transferencia',cc:'Cuenta corriente',fiado:'Cuenta corriente'};
  const DIF=[0,0,-35000,0,20000,0,0,-12000,0,0,0,0,5000,0,-8000,0];const MAN=['ADMIN','Mostrador (ejemplo)'];
  const $m=c=>(c<0?'− ':'')+'$ '+Math.round(Math.abs(c)/100).toLocaleString('es-AR');
  let zc={};
  dias.forEach((d,i)=>{const base=new Date(d+'T00:00:00').getTime();const all=byDay[d].sort((a,b)=>a.ts-b.ts);
   /* horario comercial real: si las ventas de ejemplo quedaron de madrugada, se reparten entre las 9 y las 20 */
   if(all.some(s=>new Date(s.ts).getHours()<8))all.forEach((s,k)=>{s.ts=base+9*3600000+Math.round((k+0.5)/all.length*11*3600000)+((k*7919)%600)*1000;});
   const G={};all.forEach(s=>{const c=+s.caja||1;(G[c]=G[c]||[]).push(s);});
   Object.keys(G).sort().forEach((ck,gi)=>{const L=G[ck],caja=+ck,j=i*3+gi;const reg=(S.registers||[])[caja-1]||{};const regId=reg.id||('r'+caja),regName=reg.name||('Caja '+caja),branchId=reg.branchId||'';
   const t0=Math.min(base+8.5*3600000,L[0].ts-30*60000),t1=Math.max(base+20.5*3600000,L[L.length-1].ts+30*60000);
   const fq={};L.forEach(s=>{if(s.user)fq[s.user]=(fq[s.user]||0)+1;});const user=Object.keys(fq).sort((a,b)=>fq[b]-fq[a])[0]||MAN[j%2];
   const sid='hd-'+caja+'-'+d.replace(/-/g,'');const opening=caja===1?15000000:10000000;
   S.sessions.push({id:sid,caja,regId,regName,branchId,openedBy:user,openedAt:t0,opening,closedAt:t1,demo:true});
   L.forEach(s=>s.sessId=sid);
   const by={};let total=0;L.forEach(s=>{total+=s.total||0;(s.pays&&s.pays.length?s.pays:[{m:s.method,a:s.total}]).forEach(p=>{by[p.m]=(by[p.m]||0)+(p.a||0);});});
   const movs=[];if(j%3===0)movs.push({ts:base+11*3600000+600000,type:'Egreso',rubro:'Proveedores',concept:'Pago a proveedor (contado)',amount:-4500000});if(j%2===1)movs.push({ts:base+18*3600000+1200000,type:'Retiro',rubro:'Tesorería',concept:'Retiro a caja fuerte',amount:-8000000});if(j%4===2)movs.push({ts:base+15*3600000+300000,type:'Egreso',rubro:'Gastos',concept:'Artículos de limpieza',amount:-650000});
   const cash=by.efectivo||0;const expectedCash=opening+cash+movs.reduce((x,m)=>x+m.amount,0);const diff=DIF[j%DIF.length];const declared=expectedCash+diff;zc[caja]=(zc[caja]||0)+1;const zn=zc[caja];const ts=t1;
   const lines=Object.keys(by).sort((a,b)=>by[b]-by[a]).map(m=>'  '+(NOM[m]||m)+': '+$m(by[m]));
   const text='CORTE Z N.º Z-'+caja+'-'+zn+'\n'+regName+' · '+d.split('-').reverse().join('/')+'\nVentas: '+L.length+' · Total '+$m(total)+'\nPor medio de pago:\n'+lines.join('\n')+(movs.length?'\nMovimientos de caja: '+movs.map(m=>m.concept+' '+$m(m.amount)).join(' · '):'')+'\nFondo inicial '+$m(opening)+'\nEfectivo esperado '+$m(expectedCash)+' · contado '+$m(declared)+'\nDiferencia '+$m(diff)+(diff?(diff<0?' (faltante)':' (sobrante)'):' (cuadra)');
   const data={total,n:L.length,cash,expectedCash,declared,diff,byPay:by,movs};
   const cl={id:'hcl-'+caja+'-'+d.replace(/-/g,''),ts,zn,sessId:sid,caja,regId,regName,branchId,user,day:d,opening,data,text,notes:[],obs:diff<0?'Faltante chico: se revisó con el cajero.':'',demo:true};
   cl.hash=sha256(JSON.stringify({data,text,ts,user,sess:sid}));S.closures.push(cl);});});
  S.closures.sort((a,b)=>a.ts-b.ts);
  S.sessions.filter(x=>/^hist/.test(String(x.id))).forEach(h=>{h.closedAt=h.closedAt||Date.now();});
  S.cfg=S.cfg||{};S.cfg.vbCierresSeed=1;try{save();}catch(e){}return true;}
 let n=0;const t=setInterval(()=>{n++;let ok=false;try{ok=seed();}catch(e){console.warn('seed cierres',e);ok=true;}if(ok||n>40)clearInterval(t);},250);
})();
/* Demo VB · Finanzas y Contabilidad no se muestran en las demos (se habilitan sólo si el cliente las pide):
   fuera de la barra, de la búsqueda, de Módulos y de los avisos. */
(function(){function off(){try{if(typeof SCREENS!=='object'||!SCREENS)return;['finanzas','contable'].forEach(k=>{if(SCREENS[k])SCREENS[k].show=()=>false;});
 if(typeof GI_MODS!=='undefined'&&Array.isArray(GI_MODS))for(let i=GI_MODS.length-1;i>=0;i--){const m=GI_MODS[i];if(m&&(/^(finanzas|contable)$/.test(m.scr||'')||/^(Finanzas|Contabilidad)/.test(m.t||'')))GI_MODS.splice(i,1);}
 if(typeof S==='object'&&S&&S.cfg){S.cfg.fin=Object.assign(S.cfg.fin||{},{on:false});S.cfg.acct=Object.assign(S.cfg.acct||{},{on:false});}
 if(typeof NAV!=='undefined'&&Array.isArray(NAV))for(let i=NAV.length-1;i>=0;i--)if(NAV[i]&&(NAV[i][0]==='finanzas'||NAV[i][0]==='contable'))NAV.splice(i,1);}catch(e){}}
 off();let n=0;const t=setInterval(()=>{off();if(++n>20)clearInterval(t);},300);})();
