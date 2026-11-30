/* V27.45 · Gimnasio: secciones, íconos y botones grandes de la estética Vincular Business (ver p11v-vbnuevo.js).
   El módulo sigue manejando su lista de pantallas por rubro (UX_GROUPS.gym); acá sólo se reparte en 4 entradas con pestañas. */
(function(){
const GSPLIT=[['gini','🏠',()=>'Inicio y panel',['ginicio','gdash']],
 ['gsoc','👥',()=>{let w='Socios';try{w=GW().SS;}catch(e){}return w+' y acceso';},['gacceso','gsocios','gplanes','gcred','gcontacto']],
 ['gent','🏋️',()=>'Clases y entrenamiento',['gclases','grutinas','grx','gwod','gmaq','gacad','gagenda']],
 ['ginst','🎾',()=>{const v=['gcanchas','gtorneos','glockers'].filter(k=>vbnVis(k));return v.length===1&&v[0]==='glockers'?'Lockers':'Canchas y lockers';},['gcanchas','gtorneos','glockers']]];
function gymSplit(){try{const M=UX_GROUPS.gym;if(!M)return;const lbl=Object.fromEntries(M.items.map(i=>[i[0],i[1]]));
 GSPLIT.forEach(([key,ic,t,ids])=>{const items=ids.filter(k=>lbl[k]).map(k=>[k,lbl[k]]);if(!UX_GROUPS[key])UX_GROUPS[key]={t,icon:'users',items};UX_GROUPS[key].items.splice(0,UX_GROUPS[key].items.length,...items);});
 delete UX_GROUPS.gym;UX_GROUPS.gym=M;}catch(e){}}
const ofG={};GSPLIT.forEach(g=>g[3].forEach(k=>{ofG[k]='Gimnasio';}));
window.VBN_CFG={
 sec:['Resumen','Gimnasio','Ventas y caja','Productos y stock','Clientes','Equipo','Menú y web','Sistema','Otros'],
 of:ofG,
 emo:{gini:'🏠',ginicio:'🏠',gdash:'📈',gsoc:'👥',gacceso:'🚪',gsocios:'👥',gplanes:'💳',gcred:'🎟️',gcontacto:'🥋',gent:'🏋️',gclases:'📅',grutinas:'🏋️',grx:'🤖',gwod:'🔥',gmaq:'🛠️',gacad:'🎭',gagenda:'📅',ginst:'🎾',gcanchas:'🎾',gtorneos:'🏆',glockers:'🔐',gym:'🏋️'},
 names:{'Gimnasio':()=>{try{return GW().g;}catch(e){return '';}},'Clientes':'Clientes y fidelidad','Menú y web':'Web y app del socio'},
 before:gymSplit,
 order:['gini','gsoc','gent','ginst'],
 priInk:'#14170d',
 qa:()=>{const V=vbnVis,s=typeof openSess==='function'?openSess():null;let w={SS:'Socios',MM:'Membresías'};try{w=GW();}catch(e){}
  return [V('vender')&&['vender','🛒','Vender','Cobrar cuota, pack o producto','pri'],
   V('gacceso')&&['gacceso','🚪','Control de acceso','QR, tarjeta o documento'],
   V('gsocios')&&['gsocios','👥',w.SS,'Altas, vencimientos y mora'],
   V('gplanes')&&['gplanes','💳',w.MM,'Planes, precios y cuotas'],
   V('gclases')&&['gclases','📅','Clases de hoy','Cupos y reservas'],
   V('grutinas')&&['grutinas','🏋️','Rutinas','Con video de cada ejercicio'],
   V('caja')&&(s?['caja','💵','Caja abierta','Ingresos, egresos y ventas']:['caja','💵','Abrir caja','Con el efectivo inicial','warn']),
   V('crm')&&['crm','💬','Atención','WhatsApp e Instagram']];}
};
gymSplit();
})();
