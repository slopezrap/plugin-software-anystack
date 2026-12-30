---
name: build-unit
description: "Construye una unidad del blueprint de principio a fin: código, tests, prueba en vivo, una evaluación, como mucho dos vueltas de arreglos y la firma en un commit. La invoca /build-loop por cada unidad; a mano, cuando una persona pide construir o rehacer una unidad, o para retomar la que nombra AHORA.md sin oleada."
argument-hint: "[ID] [rehacer]"
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(mkdir *), Bash(grep *)
---

# /build-unit

Una unidad, vertical, de principio a fin. `$ARGUMENTS` es su ID, más `rehacer` si una persona
pide rehacer una firmada; sin ID, la primera del frente (`apoyo/estado.md` §3).

**El resultado es código y tests que pasan, más la prueba de que funciona de verdad.** No documentos.

```
    1 mirar       ¿se puede empezar?, ¿en qué estado está?, ¿qué existe ya?
    2 leer        una tanda: su fichero, sus `uses`, comun/, PRODUCT.md, sus decisiones
    3 construir   capa a capa, cada una con su test
    4 correr      suite, build, lint y smoke, con la salida a fichero
    5 probar      en vivo: BD == API == pantalla, la escritura   prueba-en-vivo.md
                  y lo declarado                                 apoyo/bateria.md
    6 evaluar     una vez, todos a la vez, con la unidad congelada   evaluar.md
    7 triaje      cada hallazgo es un bloqueo, con su condición de cierre, o una nota
    8 arreglar    cada bloqueo se cierra con un test; suite entera y prueba en vivo
                  de lo tocado, en la misma vuelta
    9 cierre      el agente `cierre` dice cerrado o abierto, y no añade nada.
                  Como mucho, una segunda vuelta de 8 y 9
   10 firmar      la línea `firmada:` y un solo commit
```

Va hacia delante: **después del cierre nadie edita código**. Una unidad acaba firmada o
bloqueada, y las dos son resultados correctos; firmar algo flaco para salir no lo es.

Los ficheros de apoyo están en `${CLAUDE_PLUGIN_ROOT}/skills/build-unit/` y en
`${CLAUDE_PLUGIN_ROOT}/apoyo/`. Ábrelos con `Read` cuando el paso lo diga, no antes.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

## El cursor, antes de cada paso

**Desde el paso 2, antes de empezar cada paso reescribe las líneas de unidad de `AHORA.md`**
(`apoyo/estado.md` §1). Lo que ocurra va a `evidence/<ID>/result.txt` según ocurre, con su
prefijo (`estado.md` §2). El paso 1 no escribe el cursor —salvo para su contrato, cuando ya
sabe que sigue—: mira antes, y así no pisa el de otra unidad.

Al salir por cualquier camino —firmar, bloquear, abrir una fundación, parar—: en oleada, `unidad: —`
y `fase: construir`; sin oleada, borra `AHORA.md` —salvo si paras por la señal, abajo— y para el
runtime que arrancaste (`prueba-en-vivo.md` §1). Salvo si paras en el paso 1 sin haberlo escrito:
ese cursor aún no es tuyo, y no lo tocas.

Si llegas tras compactar o reanudar y `AHORA.md` ya nombra esta unidad: lee el cursor y su
`result.txt`, mira `git status`, **vuelve a hacer la tanda de lecturas del paso 2** —sin ella
construyes sin los criterios delante— y entra por la fase del cursor, no por el paso 1
—`paso: contrato` es el de `criterios.md` §5; si la fase no es de las suyas (`estado.md` §1), sí por
el paso 1—. Relee, no redecidas: lo decidido ya está escrito. Lo cerrado —cada `capa:` de detrás de
la última `rehace:` o `retomada:`— no se repite, y los intentos gastados cuentan. Tres salvedades:

- si su último commit —`git log -1 --format=%s --grep='^<ID>: ' --grep='^contrato: <ID>$'`— es
  `<ID>: firmada`, `<ID>: bloqueada` o `<ID>: abre <otra>` con <otra> aún sin firmar, y no hay nada
  suyo en el árbol, la sesión
  murió antes de soltar el cursor: suéltalo como dice arriba —tras un bloqueo, con los puntos 5 y 6
  de `bloquear.md`— y para; o, si te han pedido `rehacer`, sigue por el paso 1;
- en una sesión nueva y sin oleada, antes la señal, como en el paso 1: si está encendida, dilo y
  para, **sin soltar el cursor**, que es el candado de lo que esta unidad tiene en el árbol;
- **si algo tuyo cambió después de tu último contrato, entra por `leer`** —o de tu última firma, si es
  posterior: lo de antes ya lo miró ella—. Lo dice una entrada de
  `DECISIONS.md` que no es tuya, posterior a él (`criterios.md` §3), que te nombra en su `reopens:`
  —o, si es de `/reslice`, entre las unidades a las que alcanza— o nombra una regla que citas, y que
  ninguna `rehace:` ni `reconstrucción:` tuya nombra ya. Lo que alguien cambió a mano tiene la suya
  en cuanto corre `/reslice`. En este orden, por si se corta: el cursor a `fase: leer`; los informes de
  `revisiones/`, menos `contrato.md`, a `revisiones/antes-<n>/`; `— sustituido` al final de cada
  `bloqueo:` sin cerrar; y en `result.txt`, la línea que lo da por visto,
  `rehace: <AAAA-MM-DD> — <DEC-nnn>: <qué cambió>`. Mira otra vez tu `after`, como en el paso 1;
  re-deriva los criterios que toca, cierra otra vez sus capas y, si ya se había evaluado, evalúa de
  nuevo, con otras dos vueltas (`bloquear.md` §Retomar, 5). Firmada contra lo viejo, `/reslice` la
  daría por buena.

## Las rutas de la unidad

`git status --porcelain`, menos `evidence/`, `history/`, `blueprint/`, `design/`, `obra/` y
`.claude/`. Como se construye en serie y se firma en un solo commit, lo que queda ahí sin
commitear es el código y los tests de esta unidad; las usan el paso 6 y `bloquear.md`. Por eso,
si la unidad está sin empezar y ya hay algo ahí, no es suyo —un arreglo a mano, lo que dejó una
sesión cortada—: dilo y para, antes de escribir nada.

## Lo que no hace falta pedirte en cada unidad

- Esta skill decide, en oleada o a mano: una duda de producto o de cómo no para la unidad. Abre
  `apoyo/decidir.md` antes de la primera decisión, resuélvela con él y escríbela con el apoyo
  que tuvo. No preguntes lo que la finalidad contesta ni pidas permiso entre pasos.
- Lo mínimo que cumpla los criterios, sin capas ni opciones para un futuro que nadie pidió.
- **Tres intentos reales contra el mismo fallo; al cuarto, la unidad se bloquea.** El mismo
  fallo es la misma comprobación cayendo por la misma causa: un lint que salta en otra línea por
  otra regla es otro. Cada intento, su línea `intento:` al gastarlo: tras compactar es lo único
  que los cuenta. Antes del segundo, una línea `causa:` con lo que crees que falla y qué lo
  sostiene. Si la causa es de herramienta o de entorno —un runner que falla a ratos, un
  servidor rancio—, antes del cuarto abre `trampas.md`: si se cierra de clase, ciérrala y
  vuelve a probar. Un verde que no prueba lo que dice cuenta como un rojo. Si dos arreglos
  seguidos a la misma función tumban cada uno un caso que antes pasaba, no hay tercer parche:
  relee juntas las reglas que cumple y reescríbela de una pieza.

## Cuando se bloquea

Bloquea la unidad cuando un paso lo diga, y siempre que ocurra uno de éstos: tres intentos al
mismo fallo; el runtime que no arranca, o `validate-runtime` que no puede correr; una orden que
no se puede averiguar —di cuál—; algo de fuera que no llega; un arreglo que pide rediseñar; un
bloqueo abierto tras la segunda vuelta. Abre `bloquear.md` y síguelo: deja la evidencia
commiteada, el código a medias apartado y el árbol limpio para la siguiente unidad.

---

## 1. Mirar

Comprobaciones baratas, en este orden, antes de la tanda del paso 2:

- La sincronía, antes de fiarte del disco: `"${CLAUDE_PLUGIN_ROOT}"/apoyo/sincronia.sh`
  (`apoyo/estado.md` §6). Fuera de una carpeta que sincroniza Google Drive dice «no aplica» y se
  sigue —también si te lanza `/build-loop`, que ya la corrió al abrir: Drive actúa cuando
  quiere—. Si sale con 1, lo que nombra lo trajo Drive: no es de esta unidad ni estado de
  ninguna. Dilo con sus rutas, pregunta qué hacer —también en modo autónomo— y para.
- ¿Existe `blueprint/unidades/<ID>-*.md`, y corrió `/init-build` —`git log -1
  --grep='^init-build:'` devuelve un commit—? Si no, para: falta `/init-build`, o `/new-unit`.
- El candado. Si `AHORA.md` nombra otra unidad en curso, o tiene líneas de oleada, para —salvo
  que te lance `/build-loop`, que ya lo miró—. Si es de una sesión que murió —nadie la toca—, dilo y pregunta:
  retomarla —su `/build-unit`— o soltarla —`bloquear.md`, con la razón «abandonada por
  <quien>»—. No borres el cursor sin más. En modo autónomo (`decidir.md` §8) esto no se elige:
  dilo y para.
- Su estado, como dice `apoyo/estado.md` §2:

```
   sin evidence/<ID>/ y con      ya le retiraron la prueba: es una reconstrucción.
   history/<ID>/                 `retirar-prueba.md` §Rehacer dice qué se anota
   sin empezar                   sigue
   a medias                      retómala: su result.txt y el árbol dicen por dónde iba.
                                 Si cambió algo suyo desde su último contrato, por
                                 `leer`, como dice §El cursor
   bloqueada                     ¿está resuelta la razón de su línea `bloqueada:`? Si no,
                                 para con la misma razón. Si sí: `bloquear.md` §Retomar,
                                 cuando pasen las comprobaciones de abajo
   firmada                       ya está hecha: dilo y para. Si una persona pide
                                 `/build-unit <ID> rehacer` —un fallo encontrado después—:
                                 `retirar-prueba.md` §Rehacer, antes de seguir
```

- ¿Están firmadas todas las de su `after`? Si no, para, sin bloquearla: no tiene ningún defecto.
  Salvo si ya tiene código en el árbol: bloquéala con esa razón (`bloquear.md`), que con él ahí la
  otra no podría empezar. En una oleada, la de su `after` que entró en el frente por delante de ella
  sin estar firmada ya tuvo su turno: si no firmó, para igual. Las demás del frente no cuentan.
- ¿Es una pantalla sin contrato visual? `kind: ui`, el `design_ref` vacío y ninguna decisión
  que la nombre en `sin_design_ref:`. Dilo —sin contrato, se reconstruye entera cuando llegue el
  diseño— y, si te lanzaron a mano, sigue contra `comun/armazon.md`.
- ¿Cambió el blueprint sin reconciliar? La señal de `estado.md` §4. Lanzada a mano: dilo y
  para, que la persona lance `/reslice`. En una oleada ya lo miró `/build-loop`.
- ¿Sin criterios —la marca «lo rellena el contrato de su oleada», o una unidad que pide
  re-derivarlos (`criterios.md` §3)—? Su contrato va ahora, antes de lo que sigue:
  `${CLAUDE_PLUGIN_ROOT}/apoyo/criterios.md` §5. En una oleada, solo si pide re-derivar —una
  regla que cita cambió después del contrato de la oleada—; si aún lleva la marca, no la
  construyas: el contrato de la oleada no la escribió, y no se repite por ella. Para sin
  bloquearla y dilo.
- ¿Espera algo de fuera? Si `obra/stack-infra.md` dice que esta unidad espera algo no
  concedido y un criterio depende de ello, bloquéala ahora, antes de escribir nada.
- ¿Qué existe ya que sirva? Busca en el código commiteado —la única verdad de lo construido— y,
  en `blueprint/unidades/`, quién más usa lo que esta unidad usa: te dice qué unidad firmada
  mirar y cómo resolvió lo mismo. Si te separas de lo establecido, a propósito y anotado.
- ¿Falta algo compartido que nadie ha construido, y se gana la fundación —la regla de
  `apoyo/cortar.md`—? Ábrela como dice `bloquear.md` §Una fundación que falta, y para; también
  si lo descubres al leer o al construir. No la construyas de paso ni la sustituyas por una
  semilla local. Lo pequeño que sirve a más de una —un formateador de cuatro líneas— no es una
  unidad: va al sitio compartido que ya exista.

## 2. Leer — una tanda

En un solo mensaje, todas las lecturas a la vez:

- su fichero de unidad, entero;
- cada fichero de su `uses`, y los que ésos nombren en el suyo;
- `blueprint/comun/`, los cuatro y `agentes.md` si está, sea la unidad del tipo que sea
  —`armazon.md` trae la convención de la API, `ARM-5`—;
- `blueprint/PRODUCT.md`, entero: es lo único que dice para qué se construye lo demás;
- `obra/stack.md`, con `Read` aunque ya esté cargado: la copia del arranque no trae lo que otra
  unidad de esta oleada escribió en «Patrones», el cómo ya decidido. Y de su tabla «Por zona»,
  si la hay, el fichero entero de `obra/patrones/` de cada zona que esta unidad va a tocar —su
  dato, su API, su pantalla, lo que encola o avisa—: obligan igual y no se cargan solos. En la
  duda, se lee; y si al construir tocas otra, la suya, antes. Sin «Patrones» —un
  producto anterior a ella—, las filas del índice de `DECISIONS.md` que deciden un cómo;
- de `blueprint/DECISIONS.md`, el cuerpo entero de cada entrada que salga de (`decidir.md` §6):
  - `Grep -E '\b(<su ID>|<cada ID de regla que cita>)\b'`, con el límite de palabra;
  - las de `written_to: []`, que solo existen ahí;
  - las posteriores a la `approved_through` de `PRODUCT.md` que nombran `PRODUCT.md` o un
    `BR-*` en su `written_to`;
- los recorridos que la nombran: `Grep` de su ID en `pantallas:` de `compartido/JOUR-*.md`;
- lo que apunte su `design_ref`, y lo que eso enlace.

`obra/stack-infra.md` no se carga solo. `ORIGINAL.md`, solo si vas a decidir algo de producto:
da la línea que separa una `derivada` de un `juicio`.

Con todo delante, tres cosas antes de escribir una línea:

- «Qué usa y por qué», línea a línea: el hueco peligroso es la regla que debería aplicar y
  nadie cita —guarda datos y no nombra su dato, está tras una sesión sin `PERM-*`, puede fallar
  sin `ERR-n`—. Un «no aplica» lleva su porqué. Si la regla existe y basta, añade la cita y
  sigue.
- Cada criterio pasa el test de la frase. Lo que no, decídelo ahora con `decidir.md`, no al
  nombrar el test: un test sin ese hecho pasa siempre.
- El tamaño: si describe menos de una acción completa de un actor, dilo y para.

Lo que falte: un hecho —una cita rota, un campo que falta— se arregla y deja rastro
(`decidir.md` §5); una intención se decide y aterriza donde dice su §4. Los huecos marcados «la
fija /build-unit» —la consulta, la sonda, el selector, el campo de la API de un dato— no son un
fallo del blueprint: los fijas al construir y los escribes en su fichero al firmar.

Si falta una orden en `stack.md`, haz lo que dice su «Política de evidencia». Si el proyecto
contradice `stack.md`, el proyecto es el hecho: corrige `stack.md` y su decisión. «Patrones» no
se corrige así: apartarse de un patrón es una entrada nueva con `supersedes` (`decidir.md` §3).

## 3. Construir

Al final de este paso alguien tiene que poder usar la capacidad de principio a fin —o, si es una
`foundation`, las unidades que la llevan en su `after`—; si no hay nada que nadie pueda usar,
estaba mal cortada: bloquéala con esa razón.

Abre `${CLAUDE_PLUGIN_ROOT}/skills/build-unit/construir.md`: lo que cada capa tiene que llevar
—su módulo, el dato y sus restricciones, los estados, los tokens, lo que se corre dos veces— y,
al cerrar la última, dónde se cita cada criterio. Escribe cada capa y pasa su test antes de
abrir la siguiente, contra lo real que acabas de escribir, nunca contra una simulación de lo que
vendrá:

```
   dato / esquema / migración          <COMMAND_TEST_DATA>
      → dominio y aplicación           <COMMAND_TEST_UNIT>     contra el dato real
         → la frontera de la API       <COMMAND_TEST_API>      contra dominio y dato reales
            → pantalla y flujo         <COMMAND_TEST_UI> · <COMMAND_TEST_E2E>
```

Corre el test de la capa que cierras, no la suite entera, y deja una línea `capa:` con la orden
con que pasó. Cada criterio acaba con un test que lo cita por su número —`"SCR-012 AC2: el
estado vacío enseña la acción principal"`—, escrito en la capa donde el criterio se vuelve
cierto —o, si solo una orden puede, en su línea `correr:`—; uno «anulado» no lleva test, y el
que tenía se quita.

## 4. Correr

La comprobación de conjunto: `<COMMAND_TEST>`, `<COMMAND_BUILD>`, `<COMMAND_LINT>` y
`<COMMAND_SMOKE>`, cada una con su salida como manda la «Política de evidencia» de `stack.md`, y las
órdenes que el paso 3 deja a `correr:`. Con
`sh obra/evidencia.sh evidence/<ID>/<nombre>.log <orden>`, que deja dentro la orden exacta y su
`exit=`: es lo que `review-unit` pide a un registro. Si el producto es de antes y no lo trae,
cópialo tal cual de `${CLAUDE_PLUGIN_ROOT}/templates/producto/obra/evidencia.sh`; va en el commit de
esta unidad. El código de salida es el hecho. Lo que falle aquí sin haber fallado capa a capa es de
integración: arréglalo donde esté, con los tres intentos —salvo un rojo esperado:
`retirar-prueba.md`—. En una reconstrucción acotada, al acabar, el código compartido y qué se prueba
en vivo: `retirar-prueba.md` §Rehacer.

Y antes de evaluar, el tamaño de los ficheros que son tuyos: `grep -c -H '' <fichero> <fichero> …`.
El que pasa de unas cuatrocientas líneas y mezcla cosas se parte ahora, como dice `construir.md`, y
las cuatro órdenes otra vez: los revisores leen ya el definitivo, y después de firmar es de la
higiene, que casi siempre lo aplaza.

## 5. Probar en vivo

Si la unidad tiene algo que arrancar —una pantalla, o un servicio con endpoints aunque no tenga
vista— o trae un motor, un flujo, un bloque de agentes o su núcleo, abre
`prueba-en-vivo.md` y `${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md`
—y, si existe `blueprint/comun/agentes.md`,
`${CLAUDE_PLUGIN_ROOT}/apoyo/bateria-agentes.md`—, y recorre el primero entero: su
§6 dice qué sacar de lo demás. Solo se salta este paso una unidad sin nada de eso: un esquema,
un módulo interno.

Si en este paso cambió código, corre la suite entera otra vez antes de evaluar, a un fichero
nuevo: lo que se revisa y se firma es código con su última suite en verde. En una acotada,
mira otra vez el código compartido.

## 6. Evaluar — una vez, todos a la vez, unidad congelada

Abre `evaluar.md` y síguelo de aquí al paso 9: dice cómo se lanzan, en un solo mensaje,
`anystack:review-unit`, `/code-review`, `/security-review` si toca una frontera y `/fit-unit` —en
una reconstrucción acotada, solo si tocó código compartido—, que aquí solo mira; y qué se hace con
lo que vuelve. **Mientras leen, no toques la unidad**, y espera a todos antes del triaje
(`evaluar.md` §Mientras leen).

## 7. Triaje

Cada hallazgo, a `result.txt` como `bloqueo:` o como `hallazgo:` con «nota», con la lista
cerrada y el formato de `evaluar.md` §Triaje.

Sin ningún bloqueo: al paso 10, con la evidencia del paso 5, si la última suite es posterior al
último cambio de código y está en verde. Las notas no abren vuelta ni tocan código: quedan
escritas, y las de código las recoge `/higiene` al cerrar la oleada.

## 8. Arreglar

Una vuelta, como dice `evaluar.md` §Arreglar: cada bloqueo abierto se cierra con un test que
fallaría sin el arreglo —su código, como manda `construir.md`—, lo tocado se vuelve a probar en
vivo con `prueba-en-vivo.md`, y la vuelta acaba en verde o la unidad se bloquea. Si lo que
falló era la regla y no el código: `decidir.md` §5.

## 9. Cierre

Lanza `anystack:cierre` con el ID y sigue `evaluar.md` §Cierre. Dice, bloqueo por bloqueo,
cerrado o abierto, y no añade nada; lo que solo pide corregir un papel lo devuelve como `apunte`,
que ni gasta vuelta ni bloquea. Con todo cerrado y la suite en verde, al paso 10; con algo
abierto tras la vuelta 1, la vuelta 2, con otro `cierre`; tras la vuelta 2 o la de una
retomada —dos, si se evaluó otra vez—, bloqueada. Lo que se firma es lo que `cierre` miró.

## 10. Firmar

- Antes, lo que deja esta unidad para las siguientes. Un fallo que se llevó dos intentos o más
  por herramienta o entorno, no por producto: `trampas.md`. Una orden que solo vale para ella
  —la consulta que de verdad comprueba lo que se ve, la semilla de un estado—: a «Cómo se
  comprueba» de su fichero, que sobrevive a una retirada de prueba y `result.txt` no. Si
  tocaste `CLAUDE.md`, `stack.md`, `obra/patrones/` u `obra/ordenes.md`: `trampas.md` §El tamaño.
- La evidencia, en `evidence/<ID>/`: ficheros de verdad —capturas, consola, red, registros,
  salidas de test, la consulta al almacén, `result.json` si es un motor— y el `result.txt` con
  los valores comparados y el porqué de lo decidido.
- Si es una reconstrucción, los tests de las que la tienen en su `after` ya corrieron con la
  suite: el que afirma la regla vieja es rojo esperado (`retirar-prueba.md` §Rehacer). Dilo.
- La señal, otra vez (`estado.md` §4), y las entradas posteriores que dice §El cursor.
  Si alguien cambió algo tuyo mientras la construías, no firmes: `/reslice` daría por buena una
  prueba hecha contra lo viejo. Entonces, con la señal encendida, en una oleada corre `/reslice`, y
  lanzada a mano dilo y para, sin soltar el cursor; y con ella apagada —la entrada ya está—, entra
  por `leer`. Si nada cambió, sigue.
- La línea: `firmada: <AAAA-MM-DD> — <qué se construyó>`, la última de `result.txt`.
- Antes del commit, la sincronía: `"${CLAUDE_PLUGIN_ROOT}"/apoyo/sincronia.sh`. Si el repo no
  vive en una carpeta que sincroniza Google Drive para Escritorio, dice «no aplica» y se sigue.
  Si encuentra una copia en conflicto («nombre (1).ext») o un fichero resucitado —una ruta que
  borró o movió un commit y que Drive volvió a bajar, con su fecha vieja o idéntico a como ya
  estuvo; la evidencia que esta unidad acaba de escribir al rehacerse no cuenta, mientras el
  cursor la nombre—, sale con 1: no es de la unidad, no se
  commitea ni se borra. Dilo con sus rutas y pregunta qué hacer —también en modo autónomo: es un
  fichero de la persona—; con su respuesta, vuelve a correrlo —si era de la unidad, con su `git add` hecho deja
  de salir—. Sus avisos —lo que git sigue y
  falta en disco, cambios aún por sincronizar, copias en lo que git ignora— y el 2 de «sin
  comprobar» no paran nada: se dicen en el resumen (`apoyo/estado.md` §6).
- Un solo commit, `<ID>: firmada — <qué>`, con lo que es de la unidad, ruta a ruta: su código y
  sus tests, `evidence/<ID>/`, lo que tocó de `blueprint/` y de `obra/`, lo que movió a
  `history/` al retirar una prueba, y la memoria de `validate-runtime` si la escribió. De un
  fichero del blueprint con cambios que no son tuyos, solo tus trozos:
  `apoyo/commit-a-trozos.md`. **Hasta que este commit existe, la unidad no está firmada.** No lo
  subas: sube la oleada.
- Suelta el cursor (§El cursor).
- Di, corto: qué se construyó; las decisiones irreversibles y las de `juicio`, con su
  `trip_wire`; cuántas vueltas costó; las notas, con su `fichero:línea`; lo pendiente; y qué se
  puede construir ahora. Y para: la siguiente la elige `/build-loop`, o la persona. Sin oleada,
  recomienda `/clear` antes de la siguiente unidad: la skill vuelve a leerlo todo de disco.
