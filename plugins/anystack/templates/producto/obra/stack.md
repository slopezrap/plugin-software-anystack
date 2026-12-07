# Stack y órdenes canónicas

Aquí, solo lo que la obra ejecuta; lo demás, en `obra/stack-infra.md`.

## Stack

- Runtime: `<LENGUAJE, VERSIÓN Y GESTOR DE PAQUETES>`
- Backend: `<FRAMEWORK O NINGUNO>` · Frontend: `<FRAMEWORK O NINGUNO>` · Móvil: `<FRAMEWORK O NINGUNO>`
- Estado en cliente: `<CÓMO SE GESTIONA — la primera unidad con pantalla lo fija para todas>`
- Enrutado: `<CÓMO SE ENRUTAN LAS PANTALLAS>`
- Almacén canónico: `<EL QUE DECLARA EL BLUEPRINT — nunca una capa de cliente>`
- ORM / migraciones: `<HERRAMIENTA O NINGUNA>`
- Tests: `<EL RUNNER DE CADA CAPA>`
- Soporte de navegadores: `<SOLO WEB — «Baseline Widely available», o navegadores con versión;
  «no aplica» sin web. De aquí toma modern-web-guidance qué alternativas escribe>`
- Verificación de pantalla: `<LA CADENA REAL DE CADA PLATAFORMA: solo los eslabones conectados
  en esta sesión, en orden, aunque sea uno solo y sin alternativa. Para tenerla en toda sesión
  que abra el repo, se declara en .mcp.json>`
- URLs locales: `<FRONTEND>`, `<BACKEND>`
- Despliegue: `<CÓMO SALE>`
- IA, si la hay: `<LA FRONTERA: la pasarela o el proveedor por el que se alcanzan los modelos,
  nunca un cliente directo repartido por el código; y el proveedor del juez, si hay evaluación
  en vivo>`
- Framework de agentes, si lo hay: `<NOMBRE Y VERSIÓN EXACTA — fijada>`

## Patrones

El qué de cada «cómo» que escapa de una unidad —cómo se manejan los errores, cómo se pagina,
cómo se autoriza, cómo se piden los datos— (`decidir.md` §3 del plugin). Una línea por patrón,
con el ID de su decisión; el porqué se queda en `DECISIONS.md`, que nombra este sitio en su
`written_to`. Se carga en cada sesión: lo que está aquí ya está decidido, y una unidad lo sigue
sin volver a decidirlo. Quien lo cambia escribe la decisión que sustituye a la de la línea, y
reescribe la línea con su ID.

- `<LO QUE SE HACE SIEMPRE ASÍ, EN UNA LÍNEA>` — `<DEC-nnn>`

### Ficheros de registro

Los ficheros a los que cada unidad añade sus propias líneas sin cambiar lo que hacen las de las
demás: el catálogo de textos, el registro de módulos, una tabla de rutas donde el orden no
decide. Nunca el esquema ni la forma de un dato que otras leen, ni una tabla con precedencia.
Una línea por fichero, con el ID de su decisión; la escribe `/init-build`, o la unidad que crea
uno. Al rehacer una unidad, añadirles líneas no cuenta como tocar código compartido
(`retirar-prueba.md` §Rehacer, de `/build-unit`); cambiar o borrar una que ya estaba, sí. Si
el formato separa las líneas —la coma de un JSON—, la nueva va antes de la última.

- `<RUTA>` — `<QUÉ REGISTRA>` — `<DEC-nnn>`

### El reloj del producto

Lo que el producto decide o enseña con la hora —una caducidad, una edad, «hoy», un recuento del
día, cuándo reintentar o disparar— la lee de su reloj, y lo que espera para eso lo espera con
él; el núcleo puro de un motor la sigue recibiendo por parámetro, y lo que la pone por su cuenta
—un valor por defecto del almacén, una librería con su reloj— no decide nada de eso. Lo mueve
su orden de «Órdenes canónicas», solo en el objetivo local; en producción no trae con qué
moverlo, y un test con su configuración lo prueba. Lo construye, con su orden y ese test, la
primera unidad que lee la hora; si la línea de abajo dice «no aplica», ésa la sustituye con su
decisión.

- `<DÓNDE VIVE Y CÓMO SE LEE — o «no aplica»: nada depende de la hora>` — `<DEC-nnn>`

## Órdenes canónicas

Una trampa que muerde al correr una orden va en una línea de comentario junto a ella (forma y
sitio: `trampas.md` de `/build-unit`). Cada orden es una sola, sin cadenas ni una variable
delante (`VAR=… orden`): la que necesite varios pasos o una variable —el reinicio, la espera del
CI, otro fichero de configuración— es un guion en `obra/` o un script del fichero de paquetes, y
aquí va su llamada.

```bash
# instalar dependencias
<COMMAND_INSTALL>

# preparar la máquina de quien construye (idempotente)
<COMMAND_SETUP>

# dejar listo el objetivo de la prueba en vivo, que no es la máquina de quien construye
# (idempotente, o «no aplica»). Informa cosa por cosa y no da por buena la que no comprobó
<COMMAND_PREPARE_TARGET>

# arrancar en desarrollo (no termina; solo cuando hace falta un runtime vivo)
<COMMAND_DEV>

# arrancar en un emulador o dispositivo Android / iOS, con el id del objetivo. Un solo arranque
# sirve para toda la prueba en vivo: que deje la app alcanzable y recuperable —el puerto o el
# socket al que se engancha el depurador, fijado, y el pid escrito donde la sesión lo
# encuentre—. A validate-runtime se le pasa ese asidero, no esta orden
<COMMAND_ANDROID_RUN>
<COMMAND_IOS_RUN>

# cualquier otra superficie —una CLI, una app de escritorio—, o «no aplica»
<COMMAND_OTHER_RUN>

# aplicar migraciones
<COMMAND_MIGRATE>

# cargar la semilla mínima comprobable (aislada y desechable)
<COMMAND_SEED>

# reiniciar el almacén y el runtime locales a un estado conocido (lo usa una unidad que se bloquea)
<COMMAND_RESET>

# consultar el almacén: una consulta suelta, de solo lectura, contra el objetivo local.
# Es la mitad «BD» de BD == API == pantalla
<COMMAND_DB_QUERY>

# mover el reloj del producto (Patrones), o «no aplica»; solo en el objetivo local —con otro,
# sale distinto de cero sin tocar nada—. Sin argumento, dice su hora y si está movido.
# `adelantar <duración>` vence en orden lo que esperaba en ese tramo (lo programado que no vence
# así, con la orden de su flujo a esa hora); `fijar <hora>`, solo hacia delante; `volver`, con
# el runtime parado, a la hora real y con el almacén local como antes de moverlo; sin nada
# movido, no hace nada
<COMMAND_CLOCK>

# lint y comprobaciones estáticas
<COMMAND_LINT>

# tests: uno por capa, porque cada capa se cierra probándose
<COMMAND_TEST>                  # la suite entera
<COMMAND_TEST_DATA>             # dato y esquema: migraciones y consultas reales
<COMMAND_TEST_UNIT>             # dominio y aplicación
<COMMAND_TEST_API>              # la frontera de la API o del servicio, contra dato real
<COMMAND_TEST_UI>               # componentes de cliente
<COMMAND_TEST_E2E>              # un flujo automatizado contra la API real (no es la prueba en vivo)

# build
<COMMAND_BUILD>

# smoke mínimo
<COMMAND_SMOKE>

# higiene de todo el repo, al cerrar una oleada: duplicación y código muerto. Son
# instrumentos que lee un agente, no puertas: sin umbrales
<COMMAND_DUPLICATION>           # p. ej. jscpd sobre las carpetas de código, con salida a fichero
<COMMAND_DEAD_CODE>             # la herramienta de código muerto de este lenguaje, o «no aplica»

# esperar al CI de un commit subido: sale distinto de cero si no acaba en verde, y entonces
# imprime el registro del trabajo que falló. «no aplica» si el repo no tiene CI. Una orden en
# primer plano se corta a los 10 minutos: se lanza en segundo plano y se espera su salida
<COMMAND_CI_WAIT>

# el mismo smoke contra lo desplegado, desde donde vive quien lo consume. «no aplica» sin despliegue
<COMMAND_SMOKE_DEPLOYED>

# la compuerta de evaluación de un motor con modelo, con sus casos promovidos. «no aplica» sin ella
<COMMAND_EVAL_GATE>
```

## Con qué se verifica

- **Web:** la cadena de «Verificación de pantalla», en su orden. No son intercambiables: la
  que conduce demuestra que la pantalla se comporta; unas DevTools llegan a la traza de
  rendimiento, la red en detalle y los estilos calculados.
- **Móvil:** la orden de arranque lanza, una herramienta se engancha y conduce desde el árbol
  de la interfaz, y `adb`, `idb` o `xcrun simctl` cubren el dispositivo: registros, rotación,
  matar la app, cortar la red.
- **CLI / escritorio:** `<COMMAND_OTHER_RUN>` la lanza, y se conduce como lo haría su usuario.
- **Backend y dato:** los tests, y los servicios, los trabajos, el almacén y los registros reales.
- **Integraciones:** contra el proveedor real o su entorno de pruebas, el que nombre su
  `INT-*`; un registro local, un fichero o un modo simulado no cuentan. Un criterio que depende
  de una integración no está probado sin ella: la unidad se bloquea diciendo qué falta.
- **El objetivo es el de «URLs locales» y el id que fijan las órdenes de arranque**, nunca «el
  primero de la lista». Con dos conectados a la vez —un emulador y un dispositivo, dos
  entornos—, coger el primero prueba el equivocado y lo dice en verde.

## Política de evidencia

- Se usan estas órdenes, no alternativas inventadas, y una orden no se adivina: si falta, se
  saca del proyecto —su fichero de paquetes, su `Makefile`— y se escribe aquí; si no se
  encuentra, la unidad se bloquea nombrándola.
- **La salida de test, build y lint va a un fichero**, entera, en `evidence/<ID>/<orden>.log`,
  con `echo "exit=$?"` justo detrás. El fallo se lee de ahí: una orden que falla vuelve
  recortada, y lo copiado de la pantalla no es la salida tal cual.
- **Un artefacto que no puede decir de dónde viene no es evidencia.** Empieza por la orden
  exacta que lo produjo, y su código de salida es el de la orden, nunca el del final de una
  tubería.
- No vale un test que pasa solo porque falta el backend, el almacén, el proveedor o el
  navegador que hacía falta. Se lee en el recuento de saltados: una suite que sale 0 con esos
  tests saltados no prueba nada.
- Ninguna prueba se cierra con constantes locales, JSON de demostración ni respuestas
  simuladas: lo que se ve sale del almacén por el camino real. La suite no llama a un modelo:
  las guardas de un motor con modelo se prueban en seco, y lo que hace el modelo lo prueba su
  evaluación (`.claude/rules/engines-pipelines.md`).
- `<COMMAND_RESET>` no es evidencia: es para una unidad que se bloquea. Una prueba que solo
  sale en verde tras vaciar el almacén no prueba lo que afirma.
- **Se comprueba desde donde vive quien lo consume, no desde donde es cómodo**: un puerto que
  responde en la máquina de quien construye no prueba que el objetivo llegue a él. Si desde ese
  lado no se puede, la evidencia lo dice pendiente.
- Lo que un despliegue o una reinstalación borra —permisos, semillas, banderas, sesiones— se
  restablece en cada corrida, también después del arranque, que suele ser lo que lo borra.
  Establecerlo una vez hace pasar la primera y fallar la segunda sobre código idéntico.
- **Ninguna comprobación informa éxito de lo que no ha verificado.** Lo que no se comprobó se
  dice pendiente.
- Datos de prueba aislados y desechables. Ningún secreto en la evidencia: se tapa antes de guardar.
- **Migrar, sembrar, rellenar y mover el reloj, solo contra el objetivo de «URLs locales».**
  Nunca contra un almacén compartido o de producción salvo que una persona lo nombre aquí; el
  reloj, en producción ni así. Si hace falta una reparación en producción: la unidad se bloquea,
  se escribe el plan seguro y lo aprueba una persona fuera de este flujo.

## Dónde leer los registros

Una línea por fuente; el detalle, en `stack-infra.md`.

- consola del navegador: `<CÓMO>`
- servidor: `<CÓMO>`
- trabajos: `<CÓMO>`
- almacén: `<CÓMO>`
- proveedores: `<CÓMO>`
- Android / iOS: `<CÓMO — o «no aplica»>`

Si no hay fuente de registro para un runtime que la pide, se dice en la evidencia; no se inventa.
