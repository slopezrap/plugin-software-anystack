# CLAUDE.md

Este producto se define en `blueprint/` y se construye de ahí, unidad a unidad, con prueba en
vivo. Lo construye el plugin **anystack**: sus skills se lanzan con `/anystack:<nombre>`.

```
1. /blueprint <idea>     de tu idea al blueprint, desde los moldes — o rellena blueprint/ a mano
2. /audit-blueprint      en sesión nueva: que esté bien relleno; se relanza hasta que sale en verde
3. /init-build           una vez: te pide aprobar PRODUCT.md, resuelve lo que falte y fija stack.md
4. /design-ref           si hay pantallas: el contrato visual, que apruebas tú; también rediseña
5. /build-loop           una oleada: contrato, unidad a unidad, higiene del repo y subida a main
   /build-unit <ID>      o una sola unidad, a mano
```

`/status` dice dónde vamos. `/new-unit <qué>` cuando quieras algo que el plan no tiene.
`/reslice` cuando cambies el blueprint a mano —dentro de una oleada lo corre ella sola—.
`/audit-product` mira el conjunto tras una oleada. `/retro`, de vez en cuando, mira el método.

Un cambio al blueprint hecho fuera de una unidad no lleva delante el ID de una unidad: ese
prefijo es de las unidades, y escondería el cambio a `/reslice`.

**La sesión se abre con los permisos saltados**: `claude --dangerously-skip-permissions`. La
obra corre sola, y a la persona se le pregunta lo que las skills preguntan, como aprobar
`PRODUCT.md`, el diseño o las irreversibles antes de subir, solo si `obra/stack.md` dice
`Modo: con pausas`. Por defecto no se pregunta nada: se elige lo recomendado, se apunta y se
sigue. Lo que desbloquea una unidad lo dice siempre una persona. Lo más
destructivo de git —`git add -A`, `--amend`, forzar la subida, reescribir el historial— lo
rechaza `deny` en `.claude/settings.json`, también con los permisos saltados, y el hook del
plugin bloquea `rm -rf`; lo demás que no se hace nunca lo dicen estas reglas, y que algo no se
rechace no quiere decir que se pueda.

## Dónde está cada cosa

- `blueprint/` — la intención de producto. `README.md` dice qué va en cada zona.
- `AHORA.md` — el cursor: qué se está haciendo ahora mismo. Fuera de git. Si existe, manda.
- `evidence/<ID>/` — la bitácora y la prueba de cada unidad. `result.txt` dice su estado.
- `history/<ID>/` — la evidencia de una unidad a la que se le retiró la prueba.
- `design/` — referencias visuales y tokens.
- `obra/stack.md` — las órdenes y los patrones de toda unidad; se importa al final de este fichero.
- `obra/patrones/` — los patrones de cada zona. No se cargan solos: antes de tocar una zona, su
  fichero entero; la tabla «Por zona» de `stack.md` dice cuál. `obra/ordenes.md`, las órdenes largas.
- `obra/stack-infra.md` — lo frío: despliegue, credenciales, trampas. Se lee cuando hace falta.
- `.claude/rules/testing.md` y `engines-pipelines.md` — cargan solas al tocar su código.
- `.mcp.json` — los servidores con los que se verifica. `.claude/settings.local.json` apaga en
  esta máquina todos los demás.

No hay tabla de unidades: el mapa se calcula del blueprint y de `evidence/`.

## Al construir

- La intención de producto que falte la decides tú, desde la finalidad de `PRODUCT.md` y
  `ORIGINAL.md`, eligiendo lo que más calidad le dé al producto: ningún hueco para una unidad.
  El apoyo que tuviste —`derivada`, `inclinada` o `juicio`— se dice tal cual.
- Una unidad cada vez, vertical —dato → dominio → API → pantalla, si la tiene—, cada capa
  cerrada con su test. Su resultado: código, tests y la prueba de que corrió de verdad.
- Un hallazgo es una tarea, no un informe; dentro de una unidad, el triaje de `/build-unit`
  dice cuál se arregla.
- Un ayudante de cuatro líneas no es una unidad: va al sitio compartido que ya exista.
- **La obra no escribe en `.claude/` ni en `.mcp.json`**: son la configuración de la máquina y
  de la persona, y fuera de una sesión con los permisos saltados cada escritura le pide permiso.
  Las órdenes y las trampas que aprende van a `obra/`.
- **Ante una duda sobre una herramienta, un framework o un proveedor, su documentación oficial
  de la versión fijada antes de actuar**, nunca la memoria; un esquema legible por máquina manda
  sobre la prosa. Adivinar una opción de configuración no falla: se aplica mal y no lo dice.
- Los nombres distinguen mayúsculas —ficheros, rutas, agentes, servidores MCP, herramientas—:
  en un Mac da igual, y el fallo sale después, en Linux o en el CI.
- Nada importante vive solo en la conversación más de un paso: va a `AHORA.md` o al
  `result.txt` de la unidad según ocurre.
- **Con la persona se habla en su idioma**, el de sus mensajes —o el del blueprint, si aún no
  ha escrito—, aunque una herramienta, un detector o un revisor conteste en otro.
- **Una orden por llamada a la consola**: sin `&&`, `;`, `|`, `$(…)`, bucles ni `<<EOF`, sin
  `cd`, `git -C` ni una variable delante (`VAR=… orden`), y sin guiones de usar y tirar para
  comprobar lo que ya comprueban una orden de `stack.md`, `Read` o `Grep`; el de un paso que
  pide la prueba en vivo va a `var/vivo/` (`apoyo/bateria.md` del plugin). Así cada orden queda
  legible y repetible tal cual en la evidencia, su código de salida es el suyo, y la que
  necesita otra configuración vive en `stack.md`, no en una línea suelta; fuera de una sesión
  con los permisos saltados, además, una cadena con una parte sin permitir pide permiso. Para
  mirar ficheros, `Read`; para buscar, `Grep` y `Glob` o, si la sesión no los trae,
  `grep -rnE` y `find`, sueltos; para escribir ficheros, `Write` y `Edit`. Lo que no termina o
  tarda —el runtime, la espera del CI— va en segundo plano con la propia herramienta, no con
  `&`, y se espera con órdenes sueltas, o en primer plano con una espera a la condición
  —`until <comprobación>; do sleep 2; done`, el único bucle que vale, con su `;`; un `sleep`
  largo suelto lo rechaza la consola— y el `timeout` de la llamada por encima, diez minutos
  como mucho cada vez. Un subagente no termina su turno para esperar: al terminarlo ha
  terminado, y lo que dejó en segundo plano ya no lo lee nadie. Por eso un subagente que vuelve
  ha terminado, diga lo que diga; si dice que espera, continúalo con `SendMessage`. La salida
  que es evidencia se guarda con `sh obra/evidencia.sh evidence/<ID>/<nombre>.log <orden>`
  (`obra/stack.md`): una sola orden, que deja en el registro la orden exacta y su código de salida.
- Sin ramas: todo va a `main` local, que sube una vez por oleada. **Nunca `git add -A` ni
  `--amend`**: se commitea ruta a ruta lo propio, y un commit hecho no se reescribe.

## Compact instructions

Conserva lo que aún no esté en disco: qué skill seguías y en qué paso, lo que devolvió un
revisor y no está en `revisiones/`, y lo pendiente de verificar, dicho como pendiente. Al
continuar, si existe `AHORA.md` y esta sesión seguía `/build-loop` o `/build-unit`, vuelve a
invocarla; si no —el cursor es de otra sesión, o no hay—, relee de la carpeta de tu skill el
paso en que ibas y su fichero de apoyo: tras compactar, de cada skill solo vuelve
el principio, y de un fichero leído, a veces solo su ruta. Los de `obra/patrones/` de lo que estés
tocando se releen también.

## Las órdenes del proyecto

@obra/stack.md
