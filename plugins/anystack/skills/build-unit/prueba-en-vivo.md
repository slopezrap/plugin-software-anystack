# /build-unit — probar en vivo (paso 5)

Lo abren el paso 5 —cuándo, lo dice allí— y el paso 8, sobre lo que cambió un arreglo:
recórrelo entero. En el paso 5 de una reconstrucción acotada (`retirar-prueba.md` §Rehacer),
igual, pero sobre lo que nombran sus líneas `reconstrucción: en vivo:` —sus criterios, sus
valores, lo que escriben y su batería, que trae, si le toca, lo caro de un motor con modelo o
de un flujo—, más una captura de cada estado (§4) y, siempre, el `result.json` de un motor
determinista (§7). `/build-loop`, `/design-ref` y `/audit-product` abren solo la sección que
citan por su número.

Tres cosas no se negocian: **sin runtime vivo no hay prueba**, aunque los tests pasen; lo que se
ve se compara contra valores que tú anotaste antes; y la evidencia la abres tú.

---

**Índice:** 1 antes de arrancar · 2 anota los valores · 3 mírala tú · 4 `validate-runtime` · 5 que la
pantalla escriba · 6 el camino infeliz · 7 un motor, un flujo o un bloque de agentes · 8 abre la evidencia ·
9 lo que salga.

## 1. Antes de arrancar

- Deja listo el objetivo con `<COMMAND_PREPARE_TARGET>`, y otra vez después de cada arranque
  que reinstale: su estado se degrada solo entre corridas, y lo que se cae —un permiso, una
  sesión, una semilla— falla con un síntoma que no nombra su causa y se lee como un defecto de
  esta unidad. Si la orden informa algo pendiente, arréglalo antes de gastar una corrida.
- Arranca tú, una vez por plataforma, en segundo plano, y espera a que responda. Tú y no el
  agente: lo que arranca un agente no lo vigila nadie cuando él termina, y muere con la sesión;
  y `/fit-unit` anda su tramo sobre esa misma instancia. Recorre los escenarios sobre ella:
  cada relanzamiento reconstruye la app entera. En móvil, `<COMMAND_ANDROID_RUN>` o `<COMMAND_IOS_RUN>` la dejan enganchable.
- Quien lo arranca lo para, con la propia herramienta, cuando deja de necesitarlo: `/build-unit`
  sin oleada, al soltar el cursor; en una oleada, `/build-loop`, al dejar de construir;
  `/fit-unit` lanzada a mano, al devolver; `/audit-product` y `/design-ref`, al acabar lo que
  miran en vivo. Después comprueba que ya no responde, ni por su URL ni por su asidero. Lo que
  queda vivo puede servir el código con que arrancó. Y una sesión sin nadie delante no termina
  mientras quede algo en segundo plano. Quien quiera ver la app la arranca con `<COMMAND_DEV>`.
- Una suite que aún escribe en el almacén del runtime —un producto anterior a esa regla de la
  «Política de evidencia» de `stack.md`— es una trampa que se cierra de clase (`trampas.md`):
  dale su propio almacén. Hasta entonces, siembra la prueba en vivo después de correr la suite,
  nunca antes.
- Si ya hay un runtime vivo, solo vale si trae el código de esta unidad: en una oleada la app
  lleva viva desde la primera unidad, y engancharse a un binario que no lleva lo que acabas de
  escribir da un verde falso sin avisar. Si tocaste código que debería estar sirviendo,
  recárgalo o relánzalo antes de probar.
- Si necesitas un registro o un dato de entorno, `Read` de `obra/stack-infra.md`, que trae la
  orden entera. Si vas a escribir o tocar un guion de preparación y captura, lee antes su «Cómo
  se escriben los guiones de preparación y captura»: fallan de formas que no se parecen a su
  causa.
- El emulador, el almacén del runtime y el perfil del navegador son estado compartido: antes de
  instalar o sembrar, mira que no los esté usando otra sesión. Reinstalar por debajo le quita la
  app a mitad de su prueba. Si está en uso, espera o usa otro objetivo.

## 2. Anota los valores, tú

Si la unidad enseña un dato: consulta el almacén con `<COMMAND_DB_QUERY>`, llama a la API de
verdad y deja los dos en `result.txt` con `valor:`.

- Si enseña una lista, el valor no es un escalar: anota también cuántas filas devuelve para ese
  usuario. Y si hay filas de otro que no deberían aparecer, anota una: es el caso que tiene que
  estar ausente.
- Si el dato viene de un flujo que declara volumen, haz una corrida con ese volumen —un relleno
  real, o una semilla de ese tamaño—: lo que se rompe con miles de filas no aparece con diez. Si
  no hay con qué alcanzarlo, deja una línea `pendiente:`.

## 3. Mírala tú antes de gastar un agente

Si tiene pantalla, una captura por plataforma, abierta; si no —un servicio, un motor, un
flujo—, su salida y su almacén. Si algo está visiblemente mal —el texto dice otra cosa, falta un
control, un elemento cruza por encima de otro—, arréglalo ahí, antes de lanzar nada. No sustituye
a `validate-runtime`: ve otra cosa. Un árbol de widgets prueba que el botón existe; solo un ojo
ve que un anillo cruza su texto, y un defecto así pasa en verde los tests y los dos agentes.

Y con el peor dato que le pueda llegar, no con la semilla bonita: para cada campo que pinta, los
valores de `.claude/skills/break-ui/CATALOG.md` —el nombre largo con guion, el correo sin cortes,
cero y miles, el texto sin espacios—, sembrados en el almacén. Solo el catálogo, no la skill: ella
los pone tras un interruptor en la interfaz, y la pantalla tiene que recibirlos por su API real,
como todo dato. Sin el catálogo instalado, al menos esos cuatro.

Si es web y está `impeccable`, pásale su detector a esa página: mide lo que la captura no dice
—un contraste que no llega, un texto bajo el mínimo, el nombre largo que desborda su caja—. Una
corrida por ancho declarado, con su `--viewport`:

```
   orden    .claude/skills/impeccable/scripts/impeccable detect --json <url>
   salida   evidence/<ID>/impeccable-detect-<ancho>x<alto>.log, con exit= detrás
   exit=2   hallazgos
   exit=1   no pudo escanear: no es un verde
```

Tras un inicio de sesión, el detector abre la URL en su propio navegador, sin tu sesión, y
escanea en verde la pantalla de entrada. Ahí, engánchalo con `--cdp <puerto>` a un navegador ya
dentro que exponga su puerto de DevTools, y elige la página con `--target <un trozo de su URL>`.
Enganchado no toma URL ni cambia de ancho: lleva tú la página a esa pantalla y a ese tamaño antes
de cada corrida. Sin un navegador así, no lo corras sobre esa URL y dilo.

Lo que marque como `quality` se arregla aquí, como lo de la captura. Lo de `slop` es gusto y no
se toca: lo decidió el diseño aprobado, y si está mal, es de `/design-ref`.

## 4. `anystack:validate-runtime`, uno por plataforma

**Antes, a ciegas**, si la unidad es nueva o se rehace entera y tiene pantalla: una vez, en el paso
5 y no en una vuelta de arreglos, en una sola plataforma, su encargo «por quien no sabe el camino».
Dale solo la plataforma, el asidero del runtime vivo, cómo se obtiene su identidad, qué quiere
conseguir el actor —«Qué consigue el actor», con sus palabras— y por dónde entra; ni criterios, ni
rutas, ni estados. Son unos minutos, y donde se pierde, busca algo que no está o no entiende lo que
lee es lo que después obliga a rehacer una firmada. Su respuesta, tal cual y sin capturas, en
`evidence/<ID>/revisiones/a-ciegas.md`; si ya está, también en una `antes-<n>/`, no se repite. Lo
que se arregla sin tocar una regla ni lo que contrata el diseño aprobado, arréglalo aquí; lo demás,
un `hallazgo:` con lo que propones, y al resumen. Si lo que la unidad entrega se lee fuera de la
pantalla —un documento, un correo, un informe—, lo mismo: que lo lea entero como quien lo recibe,
sin saber cómo se hizo. Y al acabar, anota otra vez los `valor:` y las filas del punto 2: habrá
escrito en el almacén.

Después, el encargo de la unidad. Lánzalo con la sesión en la raíz del repo: su memoria cuelga de la
carpeta de trabajo, y desde otra la escribe donde nadie la vuelve a leer. Empieza sin contexto: lo
que no le pases, no lo sabe. Dale:

- el ID, la plataforma, la ruta de la unidad y las URLs locales;
- el asidero del runtime que arrancaste —el puerto de depuración o el DTD, no la orden de
  arranque—, y que trae el código de esta unidad;
- los criterios numerados, menos los anulados y los de borde —`(borde: …)` en su origen— que su
  test ya provoca de punta a punta, por la pantalla y la API reales; y los estados de
  `ui_states`, exactamente ésos. En una reconstrucción acotada, solo los criterios de sus líneas
  `en vivo:`, y los estados todos, para capturar cada uno sin comparar valores;
- los valores que anotaste, el recuento de filas y la fila que debe estar ausente;
- el bloque «Cómo se comprueba» de la unidad, entero: la consulta, la sonda, dónde se ve, los
  anchos y la evidencia que pide;
- cómo se obtiene la identidad de prueba —de `comun/acceso.md`; nunca una contraseña en el
  encargo ni en la evidencia—, y la segunda identidad, si un permiso distingue usuarios;
- lo que hay que provocar, ya derivado: el punto 6;
- si trae un flujo con reintentos —salvo en una reconstrucción acotada que no toca el flujo—,
  su `como_provocar_un_fallo` y los números de frescura o volumen que se vayan a medir:
  `validate-runtime` lo busca por ese nombre y, sin él, para.

Mientras conduce, no edites lo que ese runtime sirve: una recarga a mitad deja en la misma
evidencia capturas de dos versiones, y un criterio que falla ya no se sabe contra cuál. Lo que
veas tú mientras tanto, apúntalo en `result.txt` y arréglalo cuando vuelva.

- Si actúan dos personas que se afectan —una envía y la otra recibe—, las dos a la vez, cada
  una en su sesión. Por turnos se prueban dos pantallas; lo que se rompe es lo que pasa entre
  ellas. Sin con qué abrir dos sesiones, ese criterio no está probado: dilo así.
- Con más de una plataforma, compara lo que devolvió cada una entre sí, no solo contra la API.
- Si hace falta una orden que «Cómo se comprueba» no trae —la consulta que de verdad comprueba
  lo que se ve, la semilla de un estado—, apúntala en `result.txt`: el paso 10 la escribe allí.

**Cuando vuelve, ha terminado**, diga lo que diga su último mensaje. Si dice que espera —un
ciclo, un temporizador—, no espera: lo que dejó en segundo plano ya no lo lee nadie, y no
esperes otro resultado. Continúalo con `SendMessage`, que conserva lo que ya hizo, para que
espere a la condición en primer plano y acabe; solo si no se puede, relánzalo con el encargo
entero de arriba. En una oleada, terminar tu turno a esperar algo que ya no está en marcha la
para: nadie te despierta.

## 5. Que la pantalla escriba

`BD == API == pantalla` no prueba que la pantalla escriba: el botón puede estar muerto —la
petición que no sale, el servicio que responde bien sin guardar, el flujo que no corrió— con
los tres valores iguales. Si la unidad cambia algo:

```
   1. consulta el almacén, antes      <COMMAND_DB_QUERY>, y anota
   2. la acción, en la pantalla       no llames tú al servicio: se pulsa el botón
   3. que la petición salió           la red que validate-runtime está leyendo
   4. consulta el almacén, después    la misma consulta, y compara
```

Y recorre el camino de escritura declarado: si en medio hay un motor o un flujo, comprueba en
su registro o en su salida que corrió. Que el dato aparezca al final no prueba que pasara por
donde debía.

## 6. Lo declarado: el camino infeliz

Deriva la batería de `${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md`
—y, si existe `blueprint/comun/agentes.md`,
`${CLAUDE_PLUGIN_ROOT}/apoyo/bateria-agentes.md`—, con su alcance de `/build-unit`
—o el de una reconstrucción acotada— («Alcance según quién la corre») y pásasela a
`validate-runtime` junto a los criterios, sobre el runtime que ya está vivo: son unas acciones
más, no otro arranque —salvo lo del reloj movido, en su instancia aparte (`bateria.md`)—.

## 7. Si trae un motor o un flujo

Su prueba no es que una llamada salga bien: es que su evidencia declarada quede en
`evidence/<ID>/` con la salida real.

- Si declara un `ejemplo_resuelto`, recalcúlalo a mano antes de lanzar nada. Si no da lo que el
  fichero dice, la regla o el motor están mal: para aquí. Si es la regla, `decidir.md` §5; si
  es el motor, es un fallo de código, con los tres intentos de `SKILL.md`.
- Motor determinista: `evidence/<ID>/result.json` con su entrada en `engine_assertions` —una
  por motor: los tres literales observados y `same_value`; en un motor de fundación sin quien
  guarde aún su salida, `input_value` y `engine_value` (su `ENG-*`, «Cómo se prueba»)—, escrita
  por la corrida de verificación que pasa la tabla por el motor y lee el almacén, con su orden
  en `produced_by`. Nunca a mano: un literal copiado es donde se cuela o se esconde un
  descuadre. Esa corrida escribe en `evidence/<ID>/` solo cuando la lanzas aquí, no en cada
  suite: si no, la suite de otra unidad ensuciaría la evidencia de ésta ya firmada y la haría
  pasar por «a medias». Y si esta unidad guarda la salida de un motor de fundación que le dejó
  esa deuda, su entrada con `stored_value` y `same_value`, por la misma corrida.
- Bloque de agentes: lo de `apoyo/bateria-agentes.md`, con agentes de verdad y leído del almacén y
  del registro; y su evaluación, si la declara, como la de un motor con modelo: `eval_result` en `result.json`, con
  `engine: BLQ-<bloque>`; si es de una fábrica, con dos obras, para ver que salen con la misma estructura.
- Motor con modelo: su evaluación —conjunto, umbral, `passed/total`—, el punto de control leído
  del almacén, la alternativa disparada y el perímetro leído del agente en ejecución. Y si esta
  unidad cierra el bucle de evaluación, su `eval_loop`. Cuántos casos del conjunto siguen
  provisionales (`construir.md`), en `eval_result` y en una línea `pendiente:`: hasta que una
  persona los confirme, ese número lo ve quien lee el resumen. Las ejecuciones que cuentan en
  `passed/total`, y las de un valor comparado, acabaron en `hecha`, leído del almacén; una que
  acabó en `alternativa` solo cuenta para probar la alternativa.
- Flujo: su sección de `bateria.md`, entera, en la unidad que lo trae.

`result.json` es lo que abre `review-unit`: sin él, no hay motor probado.

## 8. Abre la evidencia y compruébala contra lo que afirma

Que un fichero exista y pese no prueba nada: una captura puede estar en blanco, ser del
fotograma siguiente o enseñar otro estado con muy buen aspecto.

- Primero, sin ojos: `shasum` sobre las capturas de `evidence/<ID>/`. Dos que dicen enseñar
  estados distintos con la misma huella son la misma imagen: uno no se capturó, y es un intento
  gastado.
- Después, abre cada artefacto que afirma algo —un estado, un valor, una lista vacía—. Si el
  estado tiene una marca propia —un color, un texto, un control que solo él trae—, búscala.

Ábrelos tú, no el agente que los capturó: quien captura no es quien afirma. Y afirma sobre la
imagen ya tomada, no antes de capturar: entre la afirmación y el disparo caben un fotograma, una
animación que termina, una recarga.

## 9. Lo que salga

- Un criterio o algo declarado falla en vivo: arréglalo y vuelve a probar eso, con los tres
  intentos de `SKILL.md`.
- `validate-runtime` no puede correr —no arranca el emulador, no hay navegador, falta la
  orden—: bloquea la unidad. Un `BD == API` sin la pantalla no es una unidad terminada.
- Una integración de mentira tampoco es runtime. Si un criterio depende de algo de fuera —un
  correo que sale, un pago— y la prueba corre contra un modo local que lo imita, ese criterio no
  está probado: vale el proveedor real o su entorno de pruebas, el que nombre su `INT-*`. Sin
  él, bloquéala, diciendo qué falta y a quién se pide; si ya está en «Lo que hay que pedir
  fuera» de `obra/stack-infra.md`, di desde cuándo se espera.
- Un trabajo programado se prueba disparado por su programador, no llamando a su función: el
  que nunca corre donde está desplegado pasa todos los tests. En la unidad que lo trae, una vez
  sobre el runtime compartido y a la hora real, como diga su `lanzar_una_corrida` —«cómo se
  hace que su programador dispare una ahora»—; si su flujo no lo dice, no se espera el horario:
  es un hueco, que se decide con `decidir.md` o queda `pendiente:`. Lo que hace al vencer, con
  el reloj movido (`bateria.md`).
- Lo que no se pudo comprobar por algo que no es de esta unidad —una vecina del recorrido que
  aún no existe—: una línea `pendiente:`, y sigue.
