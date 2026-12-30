---
name: init-build
description: Deja el producto listo para construir — pide aprobar PRODUCT.md, comprueba los punteros del blueprint, resuelve de una vez lo que falte, fija las órdenes del proyecto en stack.md y pide el visto bueno de lo irreversible antes de construir nada. Se ejecuta una vez, después de /audit-blueprint y antes de la primera unidad.
disable-model-invocation: true
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(git *), Bash(ls *), Bash(grep *), Bash(python3 *)
---

# /init-build

Convierte el blueprint en algo que se puede empezar a construir. No construye producto y no
escribe ninguna tabla de unidades: el plan son los ficheros de `blueprint/unidades/`, y el
mapa se calcula de ellos (`${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md` §3).

```
   1 Leer        PRODUCT.md, ORIGINAL.md y comun/, enteros; la cabecera de cada unidad;
                 lo demás, indexado. Y que una persona apruebe PRODUCT.md
   2 Comprobar   que no hay punteros rotos, ni ciclos, ni nada que nadie use
   3 Resolver    todo lo que falta, en una sola pasada
   4 Órdenes     stack.md entero, .mcp.json, lo frío a stack-infra.md
   5 Cerrar      commit init-build:, el resumen —el producto, lo que hay y lo decidido
                 en nombre de la persona, las irreversibles primero—, su visto bueno, y
                 para. Aunque el contexto se haya compactado
```

Abre con `Read` antes de empezar: `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md`,
`${CLAUDE_PLUGIN_ROOT}/apoyo/cortar.md` y `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md`.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

---

## 1. Leer — entero solo lo que hace falta

Antes de nada:

- Con la obra empezada (`estado.md` §2), para y manda a `/reslice`: esto es solo para empezar.
- Si ya hay un commit `init-build:`, después del último nada tocó `blueprint/` —`git log <ese
  commit>..HEAD --format=%s -- blueprint/` no enseña nada— y la `approved_through` de
  `PRODUCT.md` no es la última entrada de `DECISIONS.md`, solo falta el visto bueno: al paso
  5, a «El visto bueno».
- Si `blueprint/unidades/` no tiene ninguna unidad, o `PRODUCT.md` sigue siendo el molde con
  sus `<…>`, para y dilo: el blueprint se escribe con `/blueprint` o a mano.
- Si hay una carpeta `evidence/BLUEPRINT-*` sin commitear
  —`git status --porcelain -- 'evidence/BLUEPRINT-*'`—, es un `/audit-blueprint` que se cortó, y lo
  que haya sin commitear en `blueprint/` son sus arreglos a medias: para, y que se relance.
- Si hay cambios sin commitear en `blueprint/`: si aún no existe el commit `blueprint: <nombre
  del producto>` y alguno lleva `redactado_por: /blueprint`, o `ORIGINAL.md` tiene sin commitear
  su línea «Añadido por /blueprint», es un `/blueprint` que se cortó: para, y que se relance. Si no, son de quien lo escribió a mano: commitéalos tal cual,
  solo esas rutas, `blueprint: encontrado sin commitear al arrancar`.
- Si ningún `evidence/BLUEPRINT-*/result.txt` tiene una línea que empiece por `en verde` —o por
  `veredicto: en verde`—, o hay commits en `blueprint/` posteriores al último que tocó la carpeta de
  uno que sí —`git log -1 --format=%h -- <esas carpetas>`; no el `<commit>` de su nombre, que es de
  antes de sus arreglos—, dilo —lo que encuentre `/audit-blueprint` es más barato antes de arrancar
  que aquí— y sigue.

**Se lee completo:** `PRODUCT.md`; `comun/`, entero; `ORIGINAL.md` y el documento que
nombre. De ahí sale la diferencia entre `derivada` y `juicio`: un hueco que aquí sale `juicio:`
es casi siempre uno que no se leyó bien, y antes de llamarlo así se vuelve a buscar en el
original. Lo técnico del original lo baja el paso 4, línea a línea: lo marcado «para
/init-build» en la tabla del 1a de la última pasada entera de `/audit-blueprint` —de las
`evidence/BLUEPRINT-*` cuyo `result.txt` empieza por `alcance: entera`, la del último commit que
tocó una— o, sin ella, lo que encuentres tú en el original.

**Se indexa:** la cabecera de cada unidad —`Grep` de `^(id|kind|order|after|uses|design_ref):`
en `blueprint/unidades/`— y los ID de cada fichero de `compartido/`. El cuerpo de las unidades
se lee en el paso 3, que sí lo necesita. `design/`: apunta qué hay, no lo leas.

**¿Lo ha aprobado una persona?** Mira `status` en la cabecera de `PRODUCT.md`. Si no dice
`approved`, pregúntalo, enseñando los `BR-*` con su contraejemplo, lo que queda fuera de la v1
y la lista de unidades: «¿has leído `PRODUCT.md` y lo apruebas como está?». Sin esa aprobación,
todo lo que después se derive «de lo que escribió una persona» se apoyaría en frases que
redactó una máquina y nadie miró. Con un sí explícito, escribe `status: approved`,
`last_reviewed: <hoy>`, `approved_by: <quien>` y `approved_through:` con la última entrada que
tenga ahora `DECISIONS.md` —`—` si no tiene; las que escribas después en esta pasada no las ha
visto—. **Sin él, para**: di qué falta por leer o por cambiar. En modo autónomo —el de por
defecto: todo repo cuyo `obra/stack.md` no diga `Modo: con pausas`—
(`decidir.md` §8), ni se pregunta ni se aprueba: sigue con él sin aprobar.

## 2. Comprobar los punteros

Con el guion, desde la raíz del repo: `python3 "${CLAUDE_PLUGIN_ROOT}/apoyo/comprobar.py"`. Lo que
dice se arregla aquí; salvo un nombre del mundo o de otro producto que se parece a un ID: ése se deja, y se
dice. Sin `python3`, a mano:

- cada fichero nombrado en un `uses` —de una unidad o de otro fichero de `compartido/`— existe;
- cada ID citado en el cuerpo de una unidad existe en el fichero que nombra;
- cada unidad de un `after` y de un `pantallas:` existe, y `after` no tiene ciclos;
- cada `id` de cabecera coincide con el nombre de su fichero, con sus mayúsculas, y es único.

Y siempre, que el guion no lo mira: si hay armazón, toda unidad `ui` lo tiene en su `after`.

Una cita rota es un hecho: se arregla aquí.

Y al revés: qué existe y no lo usa nadie. Un fichero de `compartido/` que ninguna unidad
nombra, o una regla que ninguna cita: o sobra, o falta la unidad que la usa. Cada huérfano baja
al paso 3 a decidirse, y su decisión se escribe, también el «no se construye»: una regla dejada
fuera a propósito y una olvidada solo se distinguen por esa entrada. Un recorrido no es
huérfano por no estar en un `uses`: declara él sus pantallas.

Y una tercera: un paso de «Cómo ocurre», una variante o un criterio que describe
comportamiento sin citar la regla que lo gobierna. Si habla de reintentos, de permisos o de un
estado, y la unidad no cita nada que lo defina, ese comportamiento no está escrito en ningún
sitio y alguien acabará inventándolo —también el contrato, al derivar de ahí sus criterios—.
Baja al paso 3.

## 3. Resolver — una sola pasada

Junta todo lo que falta y resuélvelo de una vez, empezando por lo que condiciona las primeras
unidades: lo que decidas ahí lo hereda todo lo demás. **Se decide, no se pregunta**, con la
escala de `decidir.md` y diciendo el apoyo. Antes de escribir lo que decides, crúzalo:
decisiones tomadas de una sentada se contradicen sin que se note, y aún no hay tests que lo
desmientan.

Se decide cuando:

- una regla citada no es usable: no pasa el test de la frase (`blueprint/README.md`). El hueco
  literal es el caso fácil; éste es el difícil, porque una regla escrita con ayuda de una
  máquina suena completa. Las palabras-señal de `blueprint/README.md` lo delatan;
- un paso de «Cómo ocurre», una variante o un criterio que ya tenga no es observable. Lo que
  falta bajo la marca «lo rellena el contrato de su oleada» no es un hueco: lo escribe el
  contrato de su oleada (`${CLAUDE_PLUGIN_ROOT}/apoyo/criterios.md`);
- una unidad necesita algo que no cita: guarda datos y no nombra su dato, está tras una
  sesión y no cita un `PERM-*`, puede fallar y no tiene `ERR-n`, su entidad tiene estados y no
  cita ninguna transición;
- un flujo promete lo que no dice cómo provocar, o lo dice en prosa: reintentos sin
  `como_provocar_un_fallo`; `maximo`, `frescura` o `se_rompe_en` sin un número o una orden;
- un motor sin tipo de la lista cerrada, o uno con modelo que no dice con qué se construye:
  sin el arnés —en su `uses`, o en su misma unidad si es solo suyo—, sin `patron`, sin `limites`
  con números o sin `verificador`; una herramienta que no está en el catálogo; una integración
  metida en `herramientas`. Una herramienta del catálogo que no es `propia` y no trae `doc_ref`
  se cierra en el paso 4, cuando el framework de agentes ya tiene versión: con su documentación
  oficial, nunca de memoria, porque lo que un framework trae por defecto cambia de una versión a
  otra;
- un motor con modelo cuya salida es un juicio y nadie la mide con tráfico real: le toca su
  `en_vivo` con números y su pantalla de revisión como unidad, salvo que baste la aprobación de cada
  artefacto (`cortar.md`); su `sin_juez` con una decisión irreversible que diga quién lo lee todo o hasta
  cuándo se aplaza (`AGT-*`, EVAL); o un «no aplica» que diga cómo decide el
  acierto su verificador;
- agentes que trabajan para una persona y falta algo de esto: `comun/agentes.md`;
  quién paga el modelo y su tope; el principal sin sus límites o sin su `si_no_puede`; un `BLQ-*` sin
  revisor ni su porqué, sin `vueltas` o `limites` con números, o sin arnés; algo que sale fuera sin la
  persona que lo aprueba; un agente sin su fila; un `PROMPT-n` sin sus reglas; o una fábrica sin su
  `EST-*`;
- el núcleo de agentes está «sin fijar». El plugin no trae ninguno: es el que nombre `ORIGINAL.md` u
  `obra/stack.md` o, si no, el que se encuentre hecho y pase la documentación oficial de su versión
  contra `comun/agentes.md`; y si ninguno sirve, propio. Va a «Stack» en el paso 4, con su decisión
  `irreversible: true`; el `nucleo_de_agentes` del `AGT-*` pasa a decir `stack.md`, y sus unidades quedan como
  dice `cortar.md`: una si está hecho, dos si es propio;
- un motor o un flujo que se gana la fundación y no la tiene, o lo contrario —la regla de
  `cortar.md`—;
- algo de `compartido/` que usa una sola unidad y no es un recorrido ni un `BLQ-*`, o algo
  repetido en dos unidades que debería estar allí;
- falta el almacén, el modelo de permisos o la plataforma de una unidad; dos ficheros se
  contradicen;
- un huérfano del paso 2;
- una decisión de cómo que va a condicionar todo el producto: dónde vive el estado, cómo se
  manejan los errores, cómo se autoriza, qué forma tienen las respuestas de la API, y el reloj
  del producto, si algo decide con la hora —un plazo, una caducidad, una cuota, un horario, la
  espera de un reintento—. El blueprint no habla de técnica, así que no está escrito, y la
  primera unidad que lo resuelva lo estaría decidiendo para todas. Su qué va a «Patrones» de
  `obra/stack.md` o a su `ARM-n`, como dice `decidir.md` §3.

Lo que falta siempre: la lista de `cortar.md`, contra el blueprint entero; lo técnico, a
`obra/stack-infra.md` y al resumen.

Lo ya decidido en `PRODUCT.md`, en el original o en `DECISIONS.md` se cita, no se redecide; lo
nuevo aterriza como dice `decidir.md` §4.

Revisa los `order` con «Algo que se vea, cuanto antes» de `cortar.md`.

## 4. Las órdenes

Rellena `obra/stack.md` entero —todo lo que lleva un `<…>`, salvo la línea `Modo:`, que es de
la persona (`decidir.md` §8)— y lo que cuelga de él.

Cuatro de estos ficheros son la configuración de la persona —las reglas de `.claude/rules/`,
`.claude/settings.json`, `.claude/settings.local.json` y `.mcp.json`— y se ajustan aquí, con
ella delante, y no durante una oleada. Fuera de una sesión con los permisos saltados, cada
escritura le pide permiso; si la deniega, no se escriben por otra vía: se dice cuáles quedaron,
con el cambio exacto, para que lo aplique la persona.

- **Stack**: runtime, frameworks, estado en cliente, enrutado, almacén, tests, URLs, despliegue,
  el framework de agentes con su versión exacta si algún motor llama a un modelo, hay algún
  `BLQ-*` o hay un principal; el núcleo de agentes, si lo hay; y el soporte
  de navegadores si hay web —si nada lo dice, «Baseline Widely available» como `juicio:`—.
- **Órdenes**: todas las del molde, cada una resuelta o «no aplica»; la del reloj, además,
  «la construye la primera unidad que decide con la hora». Un runner de test por capa:
  `/build-unit` cierra cada capa probándola. Las de higiene: `<COMMAND_DUPLICATION>`
  —`jscpd` vale para casi cualquier lenguaje— y `<COMMAND_DEAD_CODE>`, la herramienta de código
  muerto de este lenguaje, las dos con salida a fichero y sin umbrales. Y la de la suite entera, en
  paralelo si su corredor lo admite y cada test se aísla: se corre muchas veces por unidad.
- **Patrones**: los del paso 3, una línea cada uno con su `DEC-nnn`; sin ninguno, «ninguno
  todavía». La del reloj, siempre: dónde vivirá, con su `DEC-nnn`, o «no aplica», sin él, si
  nada decide con la hora o el objetivo es remoto. Y debajo, los «Ficheros de registro» que ya
  existan o que este stack va a tener, con la prueba que pide el molde: una línea nueva no
  cambia lo que hacen las demás.
- **Dónde leer los registros**, una línea por fuente.
- **Los huecos marcados «la fija /init-build»**: el fichero de tokens y la convención de la API
  en `comun/armazon.md`, dónde vivirá cada componente compartido, los códigos y los niveles de
  `comun/errores.md`, la orden de cada `PIPE-*`, cada número `sin fijar` de la
  calidad de `PRODUCT.md` con su entrada en `DECISIONS.md`, en el `AGT-*`,
  `lo_que_trae_el_framework` y cada `doc_ref`, de la documentación de la versión fijada, `frontera`, las
  rutas de instrucciones y procedimientos y el `donde` de la compuerta; y en el `EST-*`, la ruta de los
  moldes. Los marcados «la fija /build-unit» —la consulta, la sonda, el selector de
  cada unidad— los fija quien la construye.
- **La cadena de verificación de cada plataforma que declare el producto.** No se decide: se
  comprueba. Escribe solo lo que tu listado de herramientas o `ToolSearch` confirme conectado
  en esta sesión, o «sin verificación automática, revisión manual»: un eslabón prometido y no
  conectado es una verificación que no ocurre. Si la cadena depende de un servidor MCP, va en
  `.mcp.json`, sin versión fijada; y si está en el `deniedMcpServers` de
  `.claude/settings.local.json`, se quita de ahí. Uno que el producto deja de necesitar, al
  revés: fuera de `.mcp.json` y a esa lista. Los de la tabla de `/arranque` no se quitan ni se
  deniegan nunca, los necesite el producto o no: `browser-mcp`, `chrome-devtools`, `dart` y
  `playwright`, en `.mcp.json`; `claude-in-chrome`, `claude-artifacts` y
  `plugin:claude-for-nonprofits:gmail`, que los trae la sesión.
- **Los `paths:` de `.claude/rules/testing.md` y `engines-pipelines.md`**: a las carpetas donde
  este stack va a tener sus tests, sus motores y sus flujos —y, en `engines-pipelines.md`, la
  carpeta del dominio, si tiene entidades con estados—; si el proyecto aún no existe, las que
  crea su esqueleto, que se deciden aquí. No `**/tests/**` sin más: `evidence/` e `history/`
  también guardan carpetas así. Con los globs de otro stack no cargan nunca.
- **`.gitignore`**: las dependencias y la salida de build de este stack, y `var/vivo/` si falta,
  comprobado con `git check-ignore -q var/vivo/x`.
- **Las skills de diseño que este stack no puede usar, apagadas**, en el `skillOverrides` de
  `.claude/settings.json`, `"off"` para cada una, por esta tabla y nada más —apagar una que
  hacía falta no avisa; una encendida de más solo cuesta su línea—:

  ```
     sin ninguna pantalla           impeccable y todas las de Emil Kowalski —también break-ui,
                                    animation-vocabulary, ask-emil y learn-taste—, salvo
                                    write-swift, que va por su fila
     sin web                        las que escriben web: animate, animation-performance,
                                    choreograph, gestures, mobile-native, apple-design,
                                    prototype, find-animation-opportunities,
                                    improve-animations, remove-animations, review-animations
     sin React                      ask-sonner, pick-ui-library
     sin React Native ni Expo       animate-expo
     sin Swift                      write-swift
  ```

  `skillOverrides` no alcanza a las skills de un plugin: sin web, el plugin
  `modern-web-guidance` se apaga con `false` en su entrada de `enabledPlugins`. Si
  `.claude/skills/` no existe, no se instalaron: nada que apagar.

Las órdenes mecánicas —instalar, migrar, sembrar, lint, build, cada runner— son reversibles y
se autoverifican: una mala falla visible en la primera unidad. Ésas decídelas y sigue.

El framework, el almacén y la cadena de verificación pesan mucho más: los hereda el producto
entero, y cambiarlos después es reescribir lo construido. Se deciden igual, pero **van a
`DECISIONS.md` con `irreversible: true`**, su alternativa y su `trip_wire`. Decídelas mirando:
qué hay ya en el repo, qué dice el original, qué exige el almacén que declara el blueprint. Y si
una depende de algo que todavía no existe —una plantilla que crea otro equipo—, su `trip_wire`
es ese hecho.

Una orden no se adivina (`obra/stack.md`, «Política de evidencia»): sale del proyecto, de lo
que diga el original o de lo que declare el blueprint. Si el proyecto todavía no existe, dilo: la primera
unidad creará el esqueleto, y las órdenes que dependan de él se fijan como decisión y se
confirman allí.

**`obra/stack-infra.md`, entero también**: cada `<…>` resuelto o «no aplica» con su porqué.
Lo técnico del original va ahí —lo marcado «para /init-build», línea a línea: cada una aterriza
en `stack-infra.md`, en `stack.md` o en `DECISIONS.md`, o se dice por qué no—. Sin original que
lo diga, se decide con su apoyo como lo demás.

## 5. Cerrar

Ningún hueco de los tuyos se queda: `python3 "${CLAUDE_PLUGIN_ROOT}/apoyo/comprobar.py" --tras-init-build`,
que ahora también cuenta los «la fija /init-build»; sin `python3`,
`grep -rnE "(fija|resuelve) /init-build" blueprint`.

Comprueba que el mapa sale: con las búsquedas de `estado.md` §3, di cuántas unidades hay y
cuál es el frente. Si no se puede calcular —un `after` partido en varias líneas, un ID que no
casa con su fichero—, es un hecho: arréglalo y vuelve a calcularlo.

Commitea todo lo que escribiste, mirando `git status` y ruta a ruta: `blueprint/`, `obra/`,
`.claude/rules/`, `.claude/settings.json`, `.mcp.json` y `.gitignore`. **Con un mensaje que
empiece por `init-build:`**: ese prefijo es el que cuenta como blueprint reconciliado. Sin él,
`/build-loop` y `/build-unit` no arrancan, y la señal de `estado.md` §4 diría desde el primer
día que el blueprint cambió sin reconciliar.

**El visto bueno, antes de construir nada.** Hoy un «no» es editar una regla; con unidades
firmadas encima, una reconstrucción por cada una. Abre con `Read`
`${CLAUDE_PLUGIN_ROOT}/skills/init-build/visto-bueno.md` y síguelo entero: le enseñas a la
persona el producto, lo que hay y lo decidido en su nombre —las irreversibles primero—, y
preguntas una vez si se construye así. En modo autónomo, se lo dices igual y no preguntas.

Lo siguiente: `/anystack:design-ref` si hay pantallas sin contrato visual —antes de construir
no hay evidencia que retirar; hecho al final cuesta una reconstrucción por pantalla—; si no,
`/anystack:build-loop`.

**Para aquí.** No construyas nada.
