---
name: blueprint
description: Convierte la idea de un producto, en las palabras de quien lo quiere, en el blueprint —PRODUCT.md, DECISIONS.md y las zonas comun/, compartido/ y unidades/— desde los moldes. Sirve para escribirlo desde cero, preguntando, o para bajar a él un documento que ya existe. Se ejecuta después de /arranque y antes de /audit-blueprint.
disable-model-invocation: true
argument-hint: "[la idea escrita, o la ruta a la idea, a un brief, a las respuestas de las preguntas o a una carpeta de notas]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(git *), Bash(grep *), Bash(python3 *)
---

# /blueprint

De una idea a un plan que se puede construir y comprobar. `$ARGUMENTS` es dónde está la idea:
un fichero, un PDF, una carpeta con notas, la idea misma escrita ahí —y ése es el documento, aunque
sean seis líneas— o nada —y entonces se pregunta—. Lo más común es
bajar un documento que ya existe: aquí se reparte en las zonas sin perder nada, y que no se
perdió nada lo comprueba después `/audit-blueprint`.

Lo que sale son ficheros sin ninguna regla que no se pueda observar ni cifra sin origen
(`blueprint/README.md`, «Qué hace buena una regla»): un hueco se ve, y una palabra vaga pasa
por decidida.

Nada de lo que redactas cuenta como escrito por una persona (`decidir.md` §1): cada fichero que
escribes lleva `redactado_por: /blueprint <AAAA-MM-DD>` en su cabecera. Cambiarlo es la forma
en que una persona hace suyo un fichero; tú no lo cambias nunca.

Antes de escribir, abre con `Read` —y otra vez si el contexto se compacta a mitad—:

- `blueprint/README.md` — qué va en cada zona;
- `${CLAUDE_PLUGIN_ROOT}/apoyo/cortar.md` — qué es una unidad, las fundaciones y lo que falta siempre;
- `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` — con qué apoyo se decide lo que nadie dijo;
- `${CLAUDE_PLUGIN_ROOT}/apoyo/preguntas.md` — las preguntas que contesta un blueprint completo
  y, en el «Va a» de cada apartado, a qué fichero va su respuesta.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

## 1. Antes de empezar

- **¿Corrió `/arranque`?** Si no existe `blueprint/README.md`: con `Modo: con pausas`, para y
  mándalo primero. En modo autónomo, copia de los moldes `README.md` y `ORIGINAL.md` a `blueprint/`,
  sigue, y dilo al cerrar: `/arranque` hace falta igual, antes de `/init-build`, y no pisa lo escrito.
- **¿Se cortó un `/blueprint`?** Esta skill cierra con un commit: si aún no existe ese commit,
  hay cambios sin commitear en `blueprint/` y son suyos —`ORIGINAL.md` lleva su línea «Añadido por /blueprint», o algún
  fichero su `redactado_por: /blueprint`—, es una pasada que no llegó al final, y se retoma.
  Mira qué ficheros existen ya y qué apartados del documento faltan por bajar; no vuelvas a
  preguntar lo que ya está en `ORIGINAL.md`.
- **¿Ya hay blueprint?** Si `PRODUCT.md` describe un producto —no son los `<…>` del molde— y no
  es el caso anterior, esta skill no es la tuya: lo escrito no se pisa. Sin unidades
  construidas, se edita a mano y se pasa por `/audit-blueprint`; con ellas, lo que el plan no
  tiene es `/new-unit`, y un cambio de reglas se edita y se reconcilia con `/reslice`. Dilo y
  para.
- **¿Hay ya código del producto?** Dilo y pregunta antes de seguir: un blueprint escrito
  leyendo el código describe lo que hay y no lo que se quería, y hereda sus fallos como reglas.
  Si la persona sigue, el código es una fuente de hechos —se cita con su `fichero:línea`—,
  nunca de intención.
- **¿Hubo un producto anterior** —otra versión, un prototipo, con su `DECISIONS.md` y sus
  `/retro`—? Lee qué costó allí: es lo primero que este blueprint tiene que prevenir. Sus
  reglas no se copian: se vuelven a decidir.
- **Guarda las palabras de quien lo pide, tal cual**, en `blueprint/ORIGINAL.md`, debajo de lo
  que ya tenga y bajo una línea `> Añadido por /blueprint el <AAAA-MM-DD>, de <dónde viene>;
  escrito por <la persona | una herramienta, revisado o no por ella>`. Un documento que ya
  vive en el repo se nombra —su ruta y su commit; si no está commiteado, commitéalo antes, solo
  ese fichero— en vez de copiarlo: dos copias se desvían, y lo que cuenta es lo que decía en
  ese commit. Uno que viene de fuera se copia entero. Si el documento no dice quién lo
  escribió, **es la primera pregunta del paso 2**: de eso depende cuánto pesa cada línea suya
  —en modo autónomo no se pregunta ni se elige: es «una herramienta, sin revisar»—. Lo escrito en
  `$ARGUMENTS` es de la persona, salvo que diga otra cosa.

## 2. Preguntar lo que no se puede decidir

Sin documento, lo primero es pedir a la persona que describa el producto como quiera, sin
orden. Después, las preguntas de `preguntas.md`, apartado a apartado, salvo lo que el documento
ya contesta y lo que se puede decidir desde la finalidad. De lo que queda, primero lo que más
cambia lo que se construye:

1. qué hace y para quién: cada actor, con su objetivo;
2. qué entra en la primera versión y qué queda fuera, aunque parezca útil;
3. las reglas que no se pueden romper, cada una con un caso que vale y uno que no;
4. desde dónde se usa —web, móvil, una API, procesos sin pantalla—, con qué de fuera habla, y
   qué hace cuando eso no responde;
5. qué dato es privado o está regulado, y qué pasa cuando alguien borra lo suyo;
6. cómo se sabrá que la primera versión funciona, con número donde lo haya.

Lo técnico —lo de §2 que su «Va a» manda a `/init-build`, y §19— no se pregunta aquí: si el
documento lo trae, se queda en `ORIGINAL.md` para `/init-build`.

**De una en una**: explica en el chat lo que hace falta para contestarla y qué cambia con cada
respuesta, y después haz la pregunta sola, sin vistas previas. La respuesta va a `ORIGINAL.md`
con su fecha: si la persona la escribió, como la dijo; si eligió una opción, la pregunta, las
opciones y cuál eligió —las opciones las redactaste tú, y pulsar una no es escribirla—. Lo
demás lo decides con `decidir.md`, con su apoyo dicho. En modo autónomo —el de por defecto: todo repo cuyo `obra/stack.md` no diga `Modo: con pausas`; `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` §8, ábrelo con `Read`—,
con un documento de partida no se pregunta: lo que falte se decide, y lo elegido se anota como dice ese
§8. Sin documento sí se pide la descripción: sin ella no hay finalidad
desde la que decidir.

## 3. Escribir, desde los moldes

Abre cada molde justo antes de escribir su fichero, no todos a la vez, y escribe fichero a
fichero: lo escrito queda en disco aunque el contexto se compacte. Se abren con `Read` por su
ruta, bajo `${CLAUDE_PLUGIN_ROOT}/templates/blueprint/` —la carpeta del plugin no se puede
listar desde la consola—:

```
   PRODUCT.md   ORIGINAL.md   DECISIONS.md   README.md
   comun/reglas.md   comun/acceso.md   comun/errores.md   comun/armazon.md   comun/agentes.md
   compartido/DOM-entidad.md    compartido/DATA-vista.md   compartido/INT-sistema.md
   compartido/ENG-motor.md      compartido/PIPE-flujo.md   compartido/AGT-arnes.md
   compartido/BLQ-bloque.md     compartido/EST-estructura.md
   compartido/JOUR-recorrido.md
   unidades/unidad.md
```

La lista «Antes de darlo por bueno» del final de cada molde —en el de unidad, «Antes de darla
por buena»— no se copia al fichero: se queda en
el molde, y desde ahí la juzga `/audit-blueprint`.

**Cada apartado del documento va al fichero que dice el «Va a» de su pregunta** en
`preguntas.md`, el mismo con que lo comprueba `/audit-blueprint`. Lo que manda a `compartido/`
—salvo un recorrido y un `BLQ-*`, que siempre van allí— va a su unidad, en su sección «Lo propio»
(`blueprint/README.md`), si solo lo usa ella; salvo lo que se gana una fundación propia o lo
que nombra en su `uses` otro fichero de `compartido/` (`cortar.md`), que va a `compartido/`
aunque hoy tenga un solo consumidor.

En este orden:

1. **`PRODUCT.md`**: la finalidad. Qué es y para quién, los actores, lo que queda fuera, las
   reglas `BR-*` —cada una observable y con su contraejemplo—, los principios, las palabras, lo
   legal y la calidad con número. Su `status` se queda en `draft` y los tres campos de
   aprobación, vacíos: los escribe `/init-build` con el sí de la persona.
2. **`comun/`**, los cuatro: lo que vale para todo el producto. Cortos: se leen en cada unidad.
   Un área que no aplica se dice con su porqué. Y `agentes.md`, solo si hay agentes que trabajan
   para una persona —un chat, o encargos por detrás—: trae sus reglas de partida. Su núcleo es el que
   nombre `ORIGINAL.md` u `obra/stack.md`; si no nombran ninguno, no lo elijas: «sin fijar: lo resuelve
   /init-build». Sus unidades y su orden, en `cortar.md`.
3. **`compartido/`**, un fichero por cosa que usen dos unidades o más: `DOM-<entidad>.md`,
   `DATA-<vista>.md`, `INT-<sistema>.md`, `ENG-<motor>.md`, `PIPE-<flujo>.md`, `AGT-<arnes>.md`,
   `BLQ-<bloque>.md`, `EST-<obra>.md` y `JOUR-<recorrido>.md`. Si el producto es una fábrica
   —agentes que dejan obras en ficheros—, `EST-*` dice la estructura de esas obras, con los nombres
   de su oficio: no se copia la de `blueprint/`, que es la de aquí. El nombre del fichero es su ID, en minúsculas tras el prefijo.
4. **`unidades/`**, un fichero por unidad, `SCR-<nnn>-<slug>.md`, cortadas como manda
   `cortar.md`. Cada una con su cabecera —`after` en una sola línea— y toda su información de
   producto: qué consigue, cómo ocurre y sus variantes, lo que valida y si repetirla es seguro,
   qué usa, quién puede, sus estados, qué puede fallar, lo propio, lo que se ve, sus textos y
   sus controles obligatorios. `uses` nombra los ficheros de `compartido/` que hay que leer; el
   cuerpo cita los ID concretos que le aplican. El `design_ref` se deja vacío: lo escribe
   `/design-ref`. «Criterios» y «Cómo se comprueba» se quedan con la marca del molde, «lo
   rellena el contrato de su oleada»: los escribe el contrato de la oleada que la construye,
   cuando ya hay diseño. Debajo, solo los criterios que trae el original, con su línea
   (`${CLAUDE_PLUGIN_ROOT}/apoyo/criterios.md` §1).

   Para que nada de `PRODUCT.md` se quede sin quien lo pruebe, cada `BR-*` tiene su unidad, y
   en su «Hace cierta» dónde ocurre el caso que vale y qué rechaza el que no se permite; y cada
   número de calidad y cada métrica, una unidad concreta que lo «Mide», o una decisión que diga
   por qué no.
5. **`DECISIONS.md`**: no cada frase, sino lo que de verdad decidiste tú —lo que tenía una
   alternativa real, lo irreversible, un actor o un `BR-*` que la persona no nombró, lo que
   dejaste fuera sin que ella lo dijera, lo que llenó un hueco de «Lo que falta siempre»—, con
   su apoyo, su alternativa, su `trip_wire`, su `written_to` y su fila en el índice.

**Una norma legal** se escribe con la página oficial donde la leíste; si no la puedes abrir, «sin contrastar»,
y sale en el cierre.

**Lo técnico no se inventa aquí**, salvo una restricción de verdad —una tecnología impuesta,
una región, un presupuesto—, que es producto y va a `PRODUCT.md`. El blueprint dice el qué. La
sección «Dato» de una entidad declara qué clase de almacén es la fuente de la verdad, pero no el
motor ni la versión. Si el original pide comprobar algo con una orden, va con el nombre que le
da `stack.md` —`<COMMAND_TEST_UI>`—: una orden inventada aquí llega a `/init-build` como «lo que
declara el blueprint». Y los huecos que el molde marca «la fija /init-build» o «la fija
/build-unit» se dejan en hueco, con su `<…>`.

## 4. Comprobar lo que escribiste

Lo mínimo para no entregar lo roto; el repaso entero es `/audit-blueprint`. Primero el guion, desde la raíz
del repo: `python3 "${CLAUDE_PLUGIN_ROOT}/apoyo/comprobar.py"`. Dice cada fallo con su
`fichero:línea`, y se repite hasta que sale con 0; salvo un nombre del mundo o de otro producto que se
parece a un ID: ése se deja, y se dice. Los huecos «la fija …» no los cuenta. Mira los punteros, los ID,
`after`, los huecos, las cabeceras, los campos de cada `BLQ-*` y el tamaño de cada `.md`. Sin `python3`, eso
se mira a mano:

- cada fichero de `uses` existe, y cada ID citado en un cuerpo existe en el fichero que nombra;
- `after` solo nombra unidades que existen, y no tiene ciclos;
- ningún `<…>` de un molde se ha quedado, salvo los nombres de orden `<COMMAND_*>` y los huecos
  marcados «la fija …»; la parte variable de una ruta se escribe `{…}`;
- cada `BR-*` lo cita al menos una unidad;
- `PRODUCT.md` y cada fichero de `comun/`, `compartido/` y `unidades/` lleva su `redactado_por`.

Y lo que el guion no mira:

- bajo la marca del contrato, nada del molde, tampoco su prosa;
- cada `BR-*`, con sus dos casos en el «Hace cierta» de su unidad; y cada número de calidad y cada
  métrica, una unidad que lo «Mide» o una decisión que diga por qué no;
- cada fichero de `compartido/` lo usan dos unidades o más —o es un recorrido o un `BLQ-*`, o se gana una
  fundación propia, o lo nombra en su `uses` otro fichero de `compartido/`—;
- si existe `blueprint/comun/agentes.md`, el ensayo en papel:
  `${CLAUDE_PLUGIN_ROOT}/apoyo/ensayo-agentes.md`, entero.

Lo que falle, arréglalo y vuelve a comprobarlo antes de cerrar.

## 5. Cerrar

Commit `blueprint: <nombre del producto>` con solo `blueprint/` —nunca `-A`—, y para. Di,
corto: cuántas unidades hay y cuáles se pueden construir primero; las decisiones irreversibles
y las de `juicio`, con su `trip_wire`; lo que hay que pedir fuera, con cada `INT-*` «sin nombrar» y cada
norma «sin contrastar»; y **qué tiene que leer la persona antes de seguir**:
`PRODUCT.md` entero —cada `BR-*` con su contraejemplo, y los que decidiste tú, dichos— y la
lista de unidades.

**Lo siguiente es `/anystack:audit-blueprint`, en una sesión nueva o tras `/clear`**: quien
acaba de escribir el blueprint ya se ha convencido de él. Después, `/anystack:init-build`, que
empieza preguntando si se aprueba `PRODUCT.md`.
