# Sistema VB para gimnasios · demo

Demo de **Sistema Vincular Business** para gimnasios: el sistema completo de raveV2 (Vender POS, gestión de caja, inventario, Club, Atención al cliente, Recursos Humanos, facturación ARCA, menú público) más el módulo **Gimnasio**. Datos de ejemplo, negocio genérico «Mi Gimnasio».

- Menú público: `/` · Acceso del equipo: `/#acceso`
- Usuarios de prueba: ADMIN 1234 · Supervisor 1111 · Mostrador 0000 · Entrenador 2468
- App del socio: `/socio.html` (sin enlace muestra un ejemplo; cada socio recibe la suya por WhatsApp desde su ficha)

## V27.46 · cobros, legales de la web y venta fraccionada (30/11/2026)
- **Vender fraccionado:** en Vender, cada renglón tiene «✂️ Fraccionar»: ¼, ½, ¾, otra fracción, por importe ($) o unidades sueltas del envase (cigarrillos, huevos, caramelos); el precio y el stock se descuentan en proporción.
- **Aviso de transferencias:** cuando una venta o cobro entra por transferencia o QR, el sistema confirma **por voz** y con **notificación** que la plata ya impactó (botón «💸 Cobros» con el historial, voz y notificaciones activables y «Simular transferencia»). En la demo la acreditación es simulada; en el sistema del cliente se conecta con su cuenta de Mercado Pago u otra billetera.
- **Pie de la web:** razón social, CUIT, condición frente al IVA, domicilio y contacto, con el **QR de Data Fiscal (F. 960/D de ARCA)** y el **botón de arrepentimiento** (Res. 424/2020): sin registrarse, entrega un código de identificación al instante y el pedido aparece en «💸 Cobros → Arrepentimientos». Los datos fiscales son de ejemplo.
- Módulo común en `fuente/comercio/vb_comercio.js` con la configuración `fuente/comercio/vb_comercio_cfg.js`; se aplica con `python3 fuente/comercio/vb_comercio.py index.html` (incluido en el armado).

## V27.45 · estética Vincular Business (29/11/2026)
- **Barra lateral nueva** en secciones con íconos de color. El módulo Gimnasio pasa de una sola entrada con 16 pestañas a cuatro: **Inicio y panel** · **Socios y acceso** (acceso, socios, membresías, packs, categorías) · **Clases y entrenamiento** (clases, rutinas, WOD, máquinas, academia) · **Canchas y lockers**. Cada rubro sigue mostrando sólo lo suyo.
- **«¿Qué querés hacer?»** arriba del Resumen: Vender, Control de acceso, Socios, Membresías, Clases de hoy, Rutinas, Caja y Atención.
- **Datos completos:** 5 semanas de ventas, caja abierta con las ventas de hoy y **un cierre de caja sellado por día**.
- Finanzas y Contabilidad no se muestran (se habilitan sólo si el cliente las pide).
- Capa en `fuente/p11v-cfg.js` (secciones y botones del gimnasio) + `fuente/p11v-vbnuevo.js` (común a las demos).

## Módulo Gimnasio (una entrada en la barra, con pestañas)

- **Acceso:** QR de la app, tarjeta NFC (lector USB) o documento. Verde, amarillo o rojo según la cuota, el período de gracia, la membresía congelada, las sesiones de la semana, la declaración de salud, el saldo en cuenta corriente y el aforo. Personas adentro, salida y modo tótem.
- **Socios:** son clientes del Club. Tablero (activos, mora, a cobrar en 7 días, riesgo de abandono), filtros, ficha con resumen, progreso (mediciones y gráficos), rutina e historial. Congelar y descongelar, corregir vencimiento con motivo, avisos por WhatsApp asistido.
- **Membresías:** cada una es un artículo de Inventario. Se cobra en **Vender** (caja, comprobante, ARCA y reportes de siempre) y al cobrarse extiende el vencimiento sola. Reglas de gracia, aviso y aforo; link de pago fijo y alias.
- **Clases:** grilla semanal con cupos, reservas y asistencia.
- **Rutinas:** entrenador inteligente por reglas (objetivo, nivel, lesiones, máquinas operativas, mediciones), edición de cargas, envío por WhatsApp y catálogo de ejercicios con videos.
- **Máquinas:** estado, mantenimiento preventivo con alertas, historial y QR para pegar en cada máquina.
- El **Resumen** suma el tablero del gimnasio y la barra muestra avisos de cuotas vencidas y máquinas para revisar.

## Límites (honestos)

- La huella queda pendiente de dispositivo y revisión legal (dato biométrico): no se simula.
- El link de pago es fijo: la confirmación automática por webhook de Mercado Pago necesita la cuenta del comercio y un servidor. Hoy el pago se confirma cobrando la cuota en Vender.
- La app del socio muestra los datos del último enlace enviado; sin servidor no se sincroniza sola.
- WhatsApp es asistido: cada mensaje lo envía una persona.

## Canchas y tienda online (2026-11-17)

- **Canchas y turnos:** grilla por cancha con duración y precio de horario pico, reservas online 24/7 desde la web (`/#canchas`), turnos fijos, bloqueos, video del partido, reportes y QR/banner para imprimir.
- **Tienda online completa en la web**, como la de Almacén RAVE: envío a domicilio con seguimiento y código de entrega, «Mi cuenta» (mis pedidos, contacto, instalar la app) y chat «Escribinos».

## Código

**V29.1 (2026-11-13):** base Sistema VB V26.71 completa (centro de canales con un clic en Atención al cliente, cobros digitales compactos), panel de negocio ordenado en el celular, cabecera no fija en móvil, app instalable con la marca propia y sin módulos de reparto.

`fuente/` es una copia de la fuente única de Sistema VB (`AlmacenRAVE/fuente`, V26.65) con el módulo `p11-gym.js` y los perfiles `gym` y `nc` en `build.py`. Compilar: `cd fuente && python3 build.py gym ../index.html`. Detalle en `fuente/PROMPT_DEMO_GIMNASIOS.md`.

Desarrollado por **Vincular Business** · Celular (387) 4484132 · https://www.vincularbusiness.com.ar/ · vincularbusiness@gmail.com · *“Tu idea, en buenas manos.”*


## Torneos pro (2026-11-17)

- **Inscripciones:** cupo, arancel por equipo, capitán socio o externo, jugadores, lista de espera que sube sola ante una baja. Cobro en Vender (caja y comprobante), link de pago o alias por WhatsApp, o marcado a mano con comprobante.
- **Fixture automático:** liga (ida o ida y vuelta), eliminación directa con cabezas de serie y libres, o grupos + playoffs cruzados. Cada partido toma el primer turno libre de las canchas elegidas (respeta reservas, bloqueos y horario) y aparece en la grilla de Canchas.
- **Posiciones en tiempo real:** puntos configurables por deporte, desempate por resultado entre ellos, diferencia y tantos a favor, ajustes por sanción, goleadores, llaves con avance automático y desempate en eliminación.
- **Suplentes:** cada socio marca disponibilidad (deportes y días). Ante una baja, el sistema filtra a los disponibles ese día que no juegan a esa hora, los ordena y los convoca por WhatsApp; el primero que acepta queda en el partido.
- **Transmisión en vivo por RTMP:** YouTube, Twitch, Kick, Facebook u otro servidor. La clave sólo la ve el administrador. QR para Larix Broadcaster (celular), guía para OBS, marcador en vivo con fondo verde para croma y reproductor embebido en la página pública.
- **Página pública** (`/#torneo/<id>`): posiciones, próximos partidos, resultados y el partido en vivo, sin teléfonos ni pagos.
- Límites honestos: el video lo emite el celular o la PC (el sistema no recibe video); el marcador se actualiza en la misma computadora; los avisos son por WhatsApp asistido (las notificaciones push y la confirmación automática del pago necesitan la nube y la cuenta de Mercado Pago del club).

## V27.47 · Escanear con el celular y sin control de edad
- **📷 Escanear** (botón flotante en el panel, en celular y tablet): lee códigos de barras (EAN, Code 128, etc.) y QR con la cámara y escribe el código en el campo que estabas usando (Vender, stock, ticket, patente, DNI, socio, cliente…) y lo confirma con Enter. Si no hay campo elegido usa el buscador de la pantalla. Linterna si el equipo la tiene y carga manual de respaldo. En Chrome/Android usa el lector del navegador; en iPhone carga un lector alternativo.
- **Sin verificación de edad ni horario de venta de alcohol** en la tienda online de las demos (queda solo en AlmacenRAVE). Se aplica en el armado (`vb_comercio.py`); para conservarla: `VB_EDAD=1`. La leyenda legal «Prohibida su venta a menores de 18 años» se mantiene donde hay bebidas alcohólicas (Ley 24.788).

## V27.49 · Botones flotantes ordenados
- Escanear 📷, Cobros 💸, «Cómo probar la demo» 💡 y el Asistente van en **una sola columna** abajo a la derecha, por encima de la barra inferior del celular y de la barra «Ver ticket y cobrar».
- En el celular son botones redondos de 44 px; se esconden mientras se desplaza la pantalla y mientras hay un diálogo abierto, y la página deja espacio abajo para que nada quede tapado. En compu el escáner aparece sólo en equipos táctiles.

## V27.49 · Vender más limpio
- **Renglón compacto:** nombre, cantidad con − y +, precio e importe en una línea; la categoría del renglón se oculta.
- **Fraccionar** aparece sólo en el renglón que estás editando, detrás del botón ✂️ (abierto si el renglón ya está fraccionado).
- **Compu:** el ticket es una columna fija; si hay muchos renglones se desplazan ellos y el **Total y «Cobrar» quedan siempre a la vista**.
- **Más acciones** (presupuesto, envío, ingreso y egreso de efectivo, pantalla del cliente, tickets en espera) plegadas debajo de «Cobrar».
- **Celular:** teclas F1–F12 y rubros en una fila deslizable, sin el texto de ayuda ni los avisos de impresora y lector, y barra «Ver ticket y cobrar» con el total.

## V27.49 · Mismo orden en todas las demos
- Al entrar al panel se abre **Resumen con «¿Qué querés hacer?»** (también en Centro de Salud y Gimnasio, que abrían en su tablero; el tablero sigue primero en su sección).
- El menú usa los mismos nombres: la web pública se llama **Tienda online**, **Carta online** (gastronomía), **Turnero online** (spa y salud) o **Web del gimnasio**; «Launch pad» pasa a **Primeros pasos**; la sección de clientes es **Clientes y fidelidad**; en Salud, **Gestión de caja** va primero en «Ventas y caja».

## V27.49 · Caja del día con movimiento y listas cómodas en el celular
- En la demo, la **caja abierta arranca a la mañana** y las ventas de ejemplo de hoy quedan dentro del turno, con un ingreso y un egreso de ejemplo: «Gestión de caja» muestra ventas, ticket promedio y efectivo esperado en lugar de ceros. Se hace una sola vez por juego de datos de ejemplo y nunca toca ventas reales.
- En el celular, las pestañas de categorías (Stock, Precios…) van en una fila deslizable en lugar de ocupar media pantalla.

## V27.49 · Productos sin foto con ícono
- En Vender, los productos que no tienen foto muestran un **ícono del producto sobre un color suave** (🧉 yerba, 🍷 vino, ⌚ reloj, 🧢 gorra…) en lugar del carrito gris. Si no hay ícono para ese producto, va la inicial. Es sólo visual: no cambia los datos.

## V27.50 · Rediseño de pantallas (30/11/2026)
- Mismo rediseño que Almacén RAVE en todas las pantallas: Inventario de a 60 y en tarjetas en el celular, Caja con botones grandes arriba, Mermas, toda tabla que no entra pasa a tarjetas, ayudas largas plegadas en «ℹ️ Ayuda», notas técnicas fuera de la vista del dueño y sin marcas «[VERIFICAR]».
- Sin notificaciones push ni avisos del navegador (no se pide permiso).
- Se agrega con `python3 tools/vb_diseno.py index.html` (después de `vb_post.py`); el código está en `tools/vb_diseno.js`.

## V27.59 · Fotos en el ticket y Apariencia (01/12/2026)
- En Vender, cada línea del ticket muestra la foto del producto (o su inicial si todavía no tiene foto).
- Configuración → Apariencia: Claro / Oscuro / Sistema con interruptores y «Tamaño de letra» Pequeña / Mediana / Grande (se guarda en cada equipo).

## V27.60 · Demos iguales (01/12/2026)
- Vender más visual (V27.39 de Almacén RAVE): «⚡ Más vendidos» arriba, tarjetas con foto o ícono y precio grande, ticket fijo y barra inferior en el celular.
- El ticket usa el mismo ícono del producto cuando no tiene foto.

## V27.64 · estética final de Vincular Business (06/12/2026)
- Diseño negro y naranja como el Punto de Venta gratis y AlmacenRAVE; Configuración con secciones a la izquierda y filas con interruptores.
- **Funciones que se prenden y apagan** (Configuración → Funciones): cobros digitales, recargos y descuentos por medio de pago, fiado y cuenta corriente y huella.
- Plan VB Crecer; el asistente de voz e IA queda para VB Total.
- Se aplica con `python3 <AlmacenRAVE>/tools/demos/vb_final.py mayorista index.html` (idempotente).

## V27.74 · listas nuevas, Vender con cantidad y acceso por el logo (19/12/2026)
- **Listas** con el diseño nuevo de Vincular Business: «Filtrar», «Columnas» y «Fecha» al lado del buscador, paginado abajo (filas por página), columnas que se ocultan y se recuerdan, iniciales del nombre y botón de WhatsApp.
- **Vender:** se elige el artículo, el cursor pasa a la cantidad y con Enter vuelve a «Buscar». Con el lector de código suma 1 y sigue.
- **Periféricos y ticket:** «¿Qué querés configurar?» baja hasta la sección elegida e interruptores con su forma (balanza).
- **Para entrar al sistema:** doble clic en el logo de la web o «Acceso del equipo»; lo indica una franja chica abajo en la web (se puede cerrar). Sin claves: se elige el usuario.
- **Sin Centro Inteligente** en la demo (es del plan Pro y Total). «Menú y web» con Menú público y Legal.
- Se aplica sobre el `index.html` publicado con `python3 tools/vb_v2.py index.html tools/vb_gym_rubro.js` (kit en `tools/vb2_kit.js`, armado desde la fuente de AlmacenRAVE).
- **Elegir el rubro al abrir** (como las demás demos): gimnasio, box/CrossFit, bienestar (pilates, yoga, danza), academias (danza, teatro, modelaje), artes marciales, club deportivo (canchas y torneos) y personal trainer. «Cambiar rubro» en el ingreso o en Configuración → Rubro y módulos. `tools/vb_gym_rubro.js`.

## V27.78 (fuente única)
La demo ahora se arma desde AlmacenRAVE con la capa `fuente/modulos/capas/gimnasio` (`sh tools/demos/armar-demos.sh`). Sistema en verde, app del socio segura, 8 rubros al abrir.
