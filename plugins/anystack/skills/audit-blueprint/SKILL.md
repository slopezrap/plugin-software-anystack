---
name: audit-blueprint
description: Con el blueprint ya escrito —por /blueprint o a mano—, repasa que nada del original se pierda y que cada regla llegue a una unidad que la prueba (vertical), y que cada fichero cumpla su molde y los ficheros cuadren entre sí (horizontal). Arregla lo que es un hecho, pregunta o decide lo que es intención, y se relanza hasta que sale en verde. Se ejecuta en sesión nueva, después de /blueprint y antes de /init-build, y otra vez cada vez que el blueprint cambie antes de arrancar.
disable-model-invocation: true
argument-hint: "[entera = otra pasada de cero, aunque ya haya una]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(git *), Bash(mkdir *), Bash(grep *), Bash(python3 *)
---

# /audit-blueprint

Esto no mira el producto construido —eso es `/audit-product`—: mira el producto escrito.
Antes de construir sobre el blueprint hay que saber dos cosas que ninguna unidad va a comprobar
después:

```
   VERTICAL     ¿llega todo de punta a punta?    lo que dijo la persona → PRODUCT.md → la
                                                 regla → la unidad que la hace cierta → lo
                                                 que declara que la hace observable. Lo que
                                                 se cae por el camino no lo echa de menos
                                                 nadie

   HORIZONTAL   ¿está bien cada fichero, y       cada uno contra su molde, y los que hablan
                cuadran entre sí?                de lo mismo, diciendo lo mismo
```

**Al acabar, aunque el contexto se compacte:** la línea de veredicto en `result.txt` —`en verde`, `no en
verde` o `en verde, pendiente de fuera`—, un commit y para (§4): no se construye nada.

Va en una sesión nueva o tras `/clear`: quien acaba de escribir el blueprint ya se convenció
de él.

La lista de abajo es cerrada: lo que no está en ella no se busca. **La primera pasada es
entera; las siguientes, de repaso**, para que termine: muchas casillas son de juicio, y
juzgadas de cero cada vez siempre dan algo distinto. La anterior es la carpeta
`evidence/BLUEPRINT-*` sin commitear, si la hay; si no, la del último commit que tocó una
(`${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md` §2). Su commit, abajo, es el que la cerró, no el
`<commit>` de su nombre, que es de antes de sus arreglos.

```
   no hay evidence/BLUEPRINT-* anterior            pasada ENTERA
   la anterior cerró (tiene línea de veredicto     REPASO: sus hallazgos —que estén cerrados
   y su commit existe)                             de verdad— y lo que cambió en blueprint/
                                                   desde su commit, con la lista entera sobre
                                                   eso. Lo que dio por bueno y nadie ha tocado
                                                   no se vuelve a juzgar: un juicio suyo solo
                                                   lo reabre un hecho, con su fichero:línea
   la anterior se cortó (sin línea de veredicto,   se RETOMA, en su carpeta, por donde su
   o con ella y sin su commit: solo falta el       result.txt dice que iba
   paso 4)
   la persona escribe «entera»                     pasada entera, desde cero: en la carpeta
                                                   de la cortada, si la hay
```

Su momento es antes de `/init-build`. Con unidades ya construidas se puede lanzar igual, salvo
con un `AHORA.md` —una unidad en curso o una oleada abierta—: entonces para y dilo. Y lo que
cambies de una regla que cita una unidad con evidencia le retira la prueba, como dice
`${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` §4.

**Escribe según avanzas.** Abre `evidence/BLUEPRINT-<AAAA-MM-DD>-<commit>/result.txt` al
empezar —el nombre, como dice `estado.md` §2—, con su primera línea `alcance: entera — <fecha>,
sobre <commit>` o `alcance: repaso de <la carpeta de la anterior> — <fecha>, sobre <commit>`, y
deja ahí cada punto según lo compruebas: el contexto se compacta, y ese fichero es la única
memoria de por dónde ibas.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

Abre con `Read` antes de empezar: `blueprint/README.md`,
`${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md`, `${CLAUDE_PLUGIN_ROOT}/apoyo/cortar.md` y
`${CLAUDE_PLUGIN_ROOT}/apoyo/preguntas.md`.

---

## 1. Vertical: que no se pierda nada por el camino

**a. Del original al blueprint.** Si `ORIGINAL.md` tiene algo de la persona, o nombra un
documento, pártelo en afirmaciones: cada cosa que pide, prohíbe, limita o da por hecho,
numerada (`O-1`, `O-2`…), con su línea. Y por cada una, dónde quedó. La tabla va a
`result.txt`: es la prueba de que se miró.

```
   recogida            con su ID, y dice lo mismo que la persona
   recogida distinta   el fichero dice otra cosa: gana quien diga decidir.md §1. Si gana el
                       fichero, no es hallazgo; si gana el original, se corrige
   perdida             no está en ninguna parte: es el hallazgo que más importa
   fuera, a propósito  está en el fuera de alcance, o en una decisión que la deja fuera
   para /init-build    es técnica —stack, entornos, despliegue, operación—: no va al
                       blueprint. No es hallazgo
```

Y al revés: un actor, un `BR-*` o una línea de fuera de alcance que no sale de ninguna línea
del original ni tiene su decisión. Cambian lo que se construye sin que nadie haya dicho con
qué apoyo: se registra su decisión, y la persona la verá al aprobar.

Sin original —un blueprint escrito a mano desde cero—, este punto empieza en el b.

**b. De `PRODUCT.md` a las unidades.** Los criterios se escriben en el contrato de cada oleada
(`${CLAUDE_PLUGIN_ROOT}/apoyo/criterios.md`): lo que aquí se comprueba es que cada cosa queda
asignada en lo que declara una unidad concreta, de donde saldrán.

- cada actor, con al menos una unidad o un recorrido que sea suyo;
- cada `BR-*`, con una unidad que lo cite y que diga en su «Hace cierta» dónde ocurre el caso
  que vale —un paso o una variante— y qué rechaza **su contraejemplo** —una variante o un
  `ERR-n`—. Y cada frase de la regla, no solo sus dos ejemplos: quién la hace cierta;
- cada cosa del fuera de alcance, sin ninguna unidad que la construya;
- cada número de calidad y cada métrica, en el «Mide» de una unidad concreta, o con una
  decisión que diga por qué no.

**c. De la unidad a su prueba.** Por cada unidad:

- «Qué usa y por qué», contestado línea a línea. La que debería aplicar y dice «no aplica»
  sin poder —guarda datos y no nombra su dato, está tras una sesión y no cita un `PERM-*`,
  puede fallar y no tiene ningún `ERR-n`— es el hueco peligroso;
- cada paso de «Cómo ocurre» y cada variante pasan el test de la frase (`blueprint/README.md`),
  y también los criterios que ya tenga: los que trajo el original, o todos si ya pasó por su
  contrato;
- **cada `ERR-n`, cada transición prohibida y cada permiso que cita, con la condición que lo
  provoca y lo que pasa entonces**, escritos: de ahí sale su criterio, y lo citado sin eso sale
  en verde. Si ya tiene criterios, cada uno con el suyo;
- sus `ui_states`, cada uno descrito en «Estados de pantalla»;
- con lo que construyen las de su `after`, y nada posterior, se puede probar entera; la parte de una regla
  que espera a otra unidad, dicha en las dos;
- algo que se vea, pronto, como manda `cortar.md`.

## 2. Horizontal: cada fichero, y los ficheros entre sí

Primero el guion, desde la raíz del repo, con su salida a `result.txt`:
`python3 "${CLAUDE_PLUGIN_ROOT}/apoyo/comprobar.py"`. Lo que dice es un hecho, y se
arregla; salvo un nombre del mundo o de otro producto que se parece a un ID: ése se deja, y se dice. Lo que él
mira —su cabecera lo cuenta, y qué no— no lo repitas a mano, salvo que no haya `python3`.

**a. Cada fichero contra su molde.** El molde está en `${CLAUDE_PLUGIN_ROOT}/templates/blueprint/`,
con la misma ruta que el fichero; en `compartido/` lleva el nombre de su patrón sin los `<>`
—`compartido/DOM-entidad.md` para un `DOM-*`, `compartido/JOUR-recorrido.md` para un `JOUR-*`—,
y el de toda unidad es `unidades/unidad.md`.

- ningún `<…>` sin rellenar, salvo los nombres de orden `<COMMAND_*>`, los parámetros de una
  ruta y los huecos marcados «la fija /init-build» o «la fija /build-unit». «Criterios» y «Cómo
  se comprueba» con la marca «lo rellena el contrato de su oleada» no son un hueco: llevan la
  marca y debajo solo lo que trae el original, con su línea;
- cada fichero de `comun/` que se ha hecho largo: se lee entero en cada unidad, así que
  pregunta qué de él no vale para todas las unidades, y eso baja a su `compartido/` o a la
  unidad —una mudanza: mismo ID, otro fichero—;
- los campos de aprobación de `PRODUCT.md`, vacíos hasta que una persona lo aprueba: vacíos no
  son un hallazgo, y rellenarlos no es tuyo;
- ninguna pregunta abierta de `PRODUCT.md` pendiente: cada `Q-n` está contestada, decidida con
  su entrada, o fuera de la v1; una que espera a la persona no cuenta como verde, salvo como «pendiente de fuera» (paso 4);
- cada sección del molde, presente o con su «no aplica» y su porqué —salvo «Lo propio» de una
  unidad, que solo está si tiene algo—;
- la lista «Antes de darlo por bueno» del final de su molde —en el de unidad, «Antes de darla
  por buena»—, casilla a casilla, juzgada por ti aunque el fichero la traiga marcada: una
  casilla que no se cumple es un hallazgo con su `fichero:línea`.

Y sobre el blueprint entero, la lista del §20 de `preguntas.md`, **menos su último punto** —aquí
lo que no se sabe se decide con su apoyo dicho—: cada casilla, cumplida, con su porqué si no
aplica, o hallazgo.

**b. Los punteros.** Cada fichero nombrado en un `uses` existe; cada ID citado existe una sola
vez; cada unidad de un `after` o de un `pantallas:` existe, y `after` no tiene ciclos. Y al
revés: un fichero de `compartido/` que nadie usa, o una regla que nadie cita —¿falta la unidad
que la usa, o sobra?—; abre cada regla citada y mira que dice lo que se le atribuye, que un ID puede existir
y hablar de otra cosa; y uno que usa una sola unidad, que debería vivir en ella, en su sección
«Lo propio» —salvo que se gane una fundación propia, sea un recorrido o un `BLQ-*`, o lo nombre en su `uses`
otro fichero de `compartido/`—. Y el paso, la variante o el criterio que habla de reintentos, de
permisos o de un estado sin citar la regla que lo gobierna. Y las fundaciones de `cortar.md`:
si hay armazón, toda unidad `ui` lo tiene en su `after`; si hay pantallas de sesión, ninguna
otra unidad dibuja su propio inicio de sesión.

**c. Los que hablan de lo mismo.** Una pregunta por pareja, la que más rompe:

```
   una entidad   ↔ todos         cada término, con un solo significado y un solo nombre
   el dato       ↔ la pantalla   cada dato visible con su fila de valor único, y esa fila
                                 citada en «Lo que se ve» de quien lo pinta
   el dato       ↔ la acción     lo que una acción deja o una transición produce, el almacén
                                 lo puede guardar; y lo que se conserva y se borra, lo mismo
                                 en la entidad y en la unidad
   acceso        ↔ recorridos    ningún paso que un permiso haga imposible; cada permiso con
                                 su caso de negación
   plazo         ↔ quien lo corre cada borrado, aviso y reintento a una hora, con qué lo ejecuta y la
                                 unidad que lo construye
   ciclo de vida ↔ errores       cada transición prohibida con su error, y ese error existe
   un error      ↔ su condición  el mensaje no afirma lo que la condición no sostiene:
                                 «alguien lo cambió» cuando solo caducó es un mensaje falso
   motor, flujo  ↔ quien los usa lo que escriben lo lee alguien
   el dato       ↔ flujo, motor  la clave de idempotencia de cada flujo es una restricción
                                 única en la entidad donde aterriza; y la exactitud de cada
                                 motor coincide con el tipo con que la entidad lo guarda
   integración   ↔ errores       cada integración con su fallo, su espera y su reintento
   arnés         ↔ motores       si un motor llama a un modelo, va por el arnés
   bloque        ↔ arnés         cada agente con su fila, y sus herramientas en el catálogo; está dicho
                                 quién paga y con qué tope
   hacia fuera   ↔ acceso        lo que sale fuera o no se deshace lo aprueba una persona, con su
                                 PERM-n; si es con permiso de antes, con sus límites
   bloque        ↔ estructura    cada fichero que lee o escribe tiene su FI-n, con un solo dueño, y
                                 ninguno copia blueprint/ si la fábrica no hace software
   estado        ↔ pantalla      los campos de AGE-4 salen de su DOM-encargo, y ninguna pantalla los
                                 calcula por su cuenta
   armazón       ↔ pantallas     el inventario compartido es el que usan las pantallas
   PRODUCT       ↔ pantallas     las palabras obligatorias y las prohibidas, respetadas
   DECISIONS     ↔ todo          cada trip_wire nombra una comprobación que existe; y cada
                                 cómo que escapa, si los hay, con su línea en «Patrones» de
                                 obra/stack.md, en su zona de obra/patrones/ o en su ARM-n,
                                 y ese sitio en su written_to
                                 (decidir.md §3): si no, la unidad siguiente no lo lee
```

**d. Palabras-señal y cifras sin origen.** Con `Grep`, una a una, las palabras-señal de
`blueprint/README.md` dentro de una regla, un paso o un criterio. Y cada límite, volumen o
plazo, con su origen: una línea de la persona o una decisión.

**e. Lo que falta siempre**: los puntos de producto de la lista de `cortar.md`.

**f. Las preguntas, contestadas.** Cada pregunta de `preguntas.md` §1–§19, contra el fichero
que dice su «Va a»:

```
   contestada         con el fichero:línea donde está
   no aplica          con su porqué
   para /init-build   es técnica —lo de §2 que su «Va a» manda a /init-build, y §19—: aquí
                      no se mira
   hueco              no está, o está en la generalidad
```

Contestada quiere decir con el detalle que piden sus instrucciones: un ejemplo concreto, con
valores realistas, y en las reglas un caso que vale y uno que se rechaza. Una respuesta que
existe pero se queda en la generalidad —«se validan los datos», «se informa al usuario»— es un
hueco con forma de respuesta. Lo que su «Va a» manda bajo la marca del contrato —criterios,
cómo se comprueba— solo se mira si el original lo trae; si no, la respuesta está en lo que la
unidad declara, de donde saldrá. La tabla va a `result.txt`, apartado a apartado.

**g. Con agentes, andado en papel.** Solo si existe `blueprint/comun/agentes.md`: el ensayo de
`${CLAUDE_PLUGIN_ROOT}/apoyo/ensayo-agentes.md`, entero. Las listas de arriba dicen que cada
pieza está; esto, que un encargo llega al final. Cada hueco es un hallazgo.

**Si el blueprint es grande**, el mapa del 1a, las listas del 2a y las preguntas del 2f se
pueden repartir en lectores —agentes `Explore`, uno por zona o por apartado del original,
lanzados en un mismo mensaje—: cada uno devuelve hechos con su `fichero:línea`, y **compruebas
cada puntero antes de usarlo**, porque también inventan. Dile a cada uno que lea con `Read`,
`Grep` y `Glob` —o, si la sesión no los trae, `grep -rnE` y `find` en la consola, una orden por
llamada—, sin escribir ni cambiar nada. Los cruces del 2c y el juicio de lo que sale son tuyos:
necesitan el blueprint entero en una sola cabeza.

## 3. Lo que salga

**Un hallazgo es una tarea, no un informe.**

```
   un HECHO —se puede señalar: una cita rota, un ID    arréglalo ahora, y si cambia una regla,
   que falta, un <…>, dos nombres para lo mismo,       su rastro en DECISIONS.md
   una regla que se contradice, lo que la persona
   dijo y se perdió—

   INTENCIÓN que la persona puede contestar            pregúntala: de una en una, con su
   —lo perdido que no se entiende, un hueco que        explicación en el chat, las que más
   cambia lo que se construye—                         cambian primero. La respuesta, a
                                                       ORIGINAL.md —como dice su «Quién
                                                       escribe aquí»— y de ahí a su fichero.
                                                       Con la obra empezada, a DECISIONS.md
                                                       a su nombre, con su `reopens:`

   INTENCIÓN de detalle, que la finalidad contesta     decídela con decidir.md, con su apoyo
                                                       dicho, a DECISIONS.md
```

Si la persona todavía no lo sabe, no se queda pendiente: se decide igual —`juicio:`, con su
`trip_wire`— o se deja fuera de la v1 con su decisión. Una pregunta abierta sobre la que se
construye la contestará, sin decirlo, la primera unidad que la toque. Lo perdido del original
vuelve a su fichero citando la línea de la persona. **No reescribas lo que la persona escribió
o aprobó** para que encaje con otro fichero: si dos ficheros suyos chocan, es una pregunta, no
un arreglo.

## 4. Cerrar

- **`result.txt`**: la tabla del 1a, cada punto con lo que salió, qué arreglaste, qué
  preguntaste y qué decidiste. Y una línea que empiece por `en verde` o por
  `no en verde`, con lo que queda. En verde quiere decir que ningún punto deja un hallazgo
  abierto. `en verde, pendiente de fuera: <qué>`, si lo único que falta solo puede darlo la persona o un
  tercero —una cuenta, qué sistema es, una norma por contrastar—: lo apuntas en «Lo que hay que pedir fuera»
  de `obra/stack-infra.md`, con la unidad que espera por ello —sin ese fichero, porque no corrió `/arranque`,
  en esa misma línea—, y no impide seguir con las demás.
- Un commit `blueprint: repaso <AAAA-MM-DD>` con lo que tocaste en `blueprint/`, `obra/stack-infra.md` si
  apuntaste algo que pedir fuera, la carpeta de evidencia y, si retiraste alguna prueba, lo que movió a `history/`; a mano, nunca `-A`.
- Di, corto: si está en verde; lo perdido que recuperaste; lo que preguntaste y lo que
  decidiste —las irreversibles y las de `juicio` primero, con su `trip_wire`—; y el siguiente
  paso. Si no está en verde, contestar lo que queda y relanzarla, que será un repaso. Si lo
  está y no hay unidades construidas, `/anystack:init-build`. Si las hay, `/anystack:reslice`.
- **Para.** No construyas nada.
