---
name: build-unit
description: "Construye una unidad del blueprint de principio a fin: código, tests, prueba en vivo, una evaluación, como mucho dos vueltas de arreglos y la firma en un commit. La invoca /build-loop por cada unidad; a mano, cuando una persona pide construir o rehacer una unidad, o para retomar la que nombra AHORA.md sin oleada."
argument-hint: "[ID] [rehacer]"
allowed-tools: Read, Grep, Glob, Bash(git *)
---

# /build-unit

Una unidad, vertical, de principio a fin. `$ARGUMENTS` es su ID, más `rehacer` si una persona
pide rehacer una firmada; sin ID, la primera del frente.

**El resultado es código y tests que pasan, más la prueba de que funciona de verdad.** No documentos.

```
    1 mirar       ¿se puede empezar?, ¿en qué estado está?, ¿qué existe ya?
    2 leer        una tanda: su fichero, sus `uses`, comun/, PRODUCT.md, el índice de decisiones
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

## El cursor, antes de cada paso

**Antes de empezar cada paso desde el 2, reescribe las líneas de unidad de `AHORA.md`**, como
manda `apoyo/estado.md` §1. Lo que ocurra va a `evidence/<ID>/result.txt` según ocurre, con su
prefijo (`estado.md` §2).

El paso 1 no escribe el cursor: mira primero, y así no pisa el de otra unidad antes de ver el
candado. Si paras en el paso 1, no lo toques: aún no es tuyo.

Al salir por cualquier camino —firmar, bloquear, abrir una fundación, parar—: en oleada,
`unidad: —` y `fase: construir`; sin oleada, borra `AHORA.md`.

Si llegas aquí tras compactar o reanudar —`AHORA.md` ya nombra esta unidad—: lee `AHORA.md` y
su `result.txt`, mira `git status`, **vuelve a hacer la tanda de lecturas del paso 2** —sin
ellas construyes sin los criterios delante— y entra por la fase que dice el cursor, no por el
paso 1. Relee, no redecidas: lo decidido ya está escrito. Lo ya cerrado —cada `capa:`— no se
repite; los intentos gastados cuentan.

## Las rutas de la unidad

`git status --porcelain`, menos `evidence/`, `history/`, `blueprint/`, `design/`, `obra/` y
`.claude/`. Como se construye en serie y se firma en un commit, lo que queda sin commitear ahí
es el código y los tests de esta unidad. Las usan el paso 6 y `bloquear.md`. Por eso, si la
unidad está sin empezar y ya hay algo ahí, no es suyo —un arreglo a mano, lo que dejó una sesión
cortada—: dilo y para, antes de escribir nada.

## Lo que no hace falta pedirte en cada unidad

- Esta skill decide. Una duda de producto o de cómo no para la unidad: abre `apoyo/decidir.md`
  antes de la primera decisión, resuélvela con él y escríbela con el apoyo que tuvo.
- Lo mínimo que cumpla los criterios. Ni capas ni opciones para un futuro que nadie pidió.
- **Tres intentos reales contra el mismo fallo; al cuarto, la unidad se bloquea.** Si la causa
  es de herramienta o de entorno —un runner que falla a ratos, un servidor rancio—, antes del
  cuarto abre `trampas.md`: si se cierra de clase, ciérrala una vez y vuelve a probar. El mismo
  fallo es la misma comprobación cayendo por la misma causa: un lint que salta en otra línea por
  otra regla es otro. Antes del segundo intento, escribe una línea `causa:` con lo que crees que
  falla y qué lo sostiene. Un verde que no prueba lo que dice cuenta como un rojo y gasta
  intento igual. Si dos arreglos seguidos a la misma función tumban cada uno un caso que antes
  pasaba, no hay tercer parche: relee juntas las reglas que cumple y reescríbela de una pieza.

---

## 1. Mirar

Comprobaciones baratas, antes de leer nada:

- ¿Existe `blueprint/unidades/<ID>-*.md`, y corrió `/init-build` —`git log -1
  --grep='^init-build:'` devuelve un commit—? Si no, para: falta `/init-build`, o `/new-unit`.
- El candado. Si `AHORA.md` nombra otra unidad en curso, para —salvo que te lance
  `/build-loop`, que ya lo miró—. Si esa otra es de una sesión que murió —nadie la está
  tocando—, dilo y pregunta a la persona: retomarla —su `/build-unit`— o soltarla
  —`bloquear.md`, con la razón «abandonada por <quien>»—. No borres el cursor sin más.
- Su estado, como dice `apoyo/estado.md` §2:

```
   sin evidence/<ID>/ y con      ya le retiraron la prueba: es una reconstrucción.
   history/<ID>/                 `retirar-prueba.md` §Rehacer dice qué se anota
   sin empezar                   sigue
   a medias                      retómala: su result.txt y el árbol dicen por dónde iba
   bloqueada                     ¿está resuelta la razón de su línea `bloqueada:`? Si no,
                                 para con la misma razón. Si sí: `bloquear.md` §Retomar
   firmada                       ya está hecha: dilo y para. Rehacerla lo pide una persona
                                 —`/build-unit <ID> rehacer`, por un fallo encontrado
                                 después—, y entonces: `retirar-prueba.md` §Rehacer,
                                 antes de seguir
```

- ¿Están firmadas las de su `after`? Si no, para, sin bloquearla: no tiene ningún defecto.
- ¿Es una pantalla sin contrato visual? `kind: ui` con el `design_ref` vacío y sin una
  decisión que la nombre en `sin_design_ref:`. Dilo —sin contrato, se reconstruye entera cuando
  llegue el diseño— y, si te lanzaron a mano, sigue contra `comun/armazon.md`.
- ¿Espera algo de fuera? Si `obra/stack-infra.md` dice que esta unidad espera algo no
  concedido y un criterio depende de ello, bloquéala ahora, antes de escribir nada.
- ¿Cambió el blueprint sin reconciliar? La señal de `apoyo/estado.md` §4. Lanzada a mano: dilo
  y para: la persona lanza `/reslice` antes. En una oleada ya lo miró `/build-loop`.
- ¿Qué existe ya que sirva? Busca en el código commiteado: es la única verdad de lo
  construido. Busca en `blueprint/unidades/` quién más usa lo que esta unidad usa: te dice qué
  unidad firmada ir a mirar, y cómo resolvió un formulario, un estado de carga o una carpeta.
  Si te separas de lo establecido, hazlo a propósito y anótalo. Lo compartido que reutilices no
  lo vuelves a probar ni lo sustituyes por una simulación: lo tuyo es la costura —lees el campo
  que declara como salida, su modo de fallo aparece entre tus estados, y el
  `BD == API == pantalla` de ese campo—.
- ¿Falta algo compartido que nadie ha construido? Si se gana la fundación —la regla de
  `apoyo/cortar.md`—: escribe su fichero de unidad desde el molde, con su `order` justo delante
  de ésta; mete su ID en el `after` de ésta y de toda unidad que lo necesite; commitea solo eso,
  `<ID>: abre <ID de la fundación>`; y para. No la construyas de paso ni la sustituyas por una
  semilla local. Si dependiera, directa o indirectamente, de ésta o de alguna que dependa de
  ella, sería un ciclo: bloquea ésta y dilo. Si lo descubres más tarde —al leer o al
  construir, que es cuando se ve el valor que la hace fundación—, haz lo mismo, pero esta unidad ya dejó cosas: después del commit `abre`, bloquéala
  con `bloquear.md` y la razón «espera a <ID de la fundación>». Un formateador de cuatro líneas
  no es una unidad: va al sitio compartido que ya exista.

## 2. Leer — una tanda

En un solo mensaje, todas las lecturas a la vez:

- su fichero de unidad, entero;
- cada fichero de su `uses`, y los que ésos nombren en el suyo;
- `blueprint/comun/`, los cuatro, sea la unidad del tipo que sea: `armazon.md` trae también
  la convención de la API propia (`ARM-5`);
- `blueprint/PRODUCT.md`, entero: es lo único que dice para qué se construye lo demás;
- el índice de `blueprint/DECISIONS.md`, y un `Grep` de su ID y de los de sus reglas en él;
- los recorridos que la nombran: `Grep` de su ID en `pantallas:` de `compartido/JOUR-*.md`;
- lo que apunte su `design_ref`, y lo que eso enlace.

`obra/stack.md` suele estar ya cargado —lo importa `CLAUDE.md`—; si no ves sus órdenes en tu
contexto, entra en la tanda. `ORIGINAL.md`, solo si vas a decidir algo de producto: da la línea
que separa una `derivada` de un `juicio`. Los cuerpos de `DECISIONS.md`, solo los que el índice
o el `Grep` señalen, como dice `decidir.md` §6.

Con todo delante, tres cosas antes de escribir una línea:

- «Qué usa y por qué», línea a línea. El hueco peligroso no es la regla mal escrita: es la que
  debería aplicar y nadie cita. Guarda datos y no nombra su dato; está tras una sesión y no
  cita un `PERM-*`; puede fallar y no tiene `ERR-n`. Un «no aplica» cuesta una cláusula con su
  porqué. Si la regla existe y basta pero la unidad no la cita, añade la cita y sigue.
- Cada criterio pasa el test de la frase: se puede escribir el hecho que lo haría verdadero o
  falso. Lo que no, decídelo ahora con `decidir.md`, no al nombrar el test.
- El tamaño: si describe menos de una acción completa de un actor, dilo y para.

Los huecos que el blueprint trae marcados «la fija /build-unit» —la consulta, la sonda, el
selector, el campo de la API de un dato— no son un fallo suyo: los fijas tú al construir, y los
escribes en el fichero de la unidad al firmar.

Lo que falte se resuelve con `decidir.md`: un hecho —una cita rota, un campo que falta— se
arregla y deja rastro (§5); una intención se decide y aterriza donde dice §4.

Si falta una orden en `stack.md`, haz lo que dice su «Política de evidencia». Si el proyecto
contradice `stack.md`, el proyecto es el hecho: corrige `stack.md` y su decisión.

## 3. Construir

Al final de este paso alguien tiene que poder usar la capacidad de principio a fin.

Escribe cada capa y pasa su test antes de abrir la siguiente, contra lo real que acabas de
escribir, nunca contra una simulación de lo que vendrá:

```
   dato / esquema / migración          <COMMAND_TEST_DATA>
      → dominio y aplicación           <COMMAND_TEST_UNIT>     contra el dato real
         → la frontera de la API       <COMMAND_TEST_API>      contra dominio y dato reales
            → pantalla y flujo         <COMMAND_TEST_UI> · <COMMAND_TEST_E2E>
```

Corre el test de la capa que cierras, no la suite entera, y deja una línea `capa:` con la orden
con que pasó. Cada capa, en su propio módulo: el dominio, separado de los adaptadores y nunca
dentro del manejador de la API ni del componente. Antes de abrir cada capa, vuelve a buscar qué
existe ya, ahora por lo que hace y no por el nombre que le darías tú.

Añade las restricciones y los índices que la regla del dato exige, no solo la columna; valida
la entrada en cada frontera, sin un secreto en el código; deja registros que ayuden a
verificar, nunca un dato privado.

- Cada criterio acaba con un test que lo cita por su número —`"SCR-012 AC2: el estado vacío
  enseña la acción principal"`—, escrito en la capa donde el criterio se vuelve cierto.
- Cada estado de `ui_states` existe en el código y tiene su test. Si hay un componente
  compartido para esos estados, úsalo para todos, no para alguno; si te apartas, dilo en el
  fichero de la unidad, con su porqué.
- Nada de datos falsos, respuestas de demostración ni rutas que solo funcionan con
  simulaciones: el dato sale del almacén por su API real.
- Colores, tipografía y espaciado, de la fuente de tokens que nombra `ARM-6`, nunca inventados.
  Lo que el diseño no contrata —cómo se mueve y cómo responde— lo rellenan las skills de diseño
  que el stack deja encendidas; estructura, estados y controles siguen saliendo del `design_ref`.
- Lo que genere dato —migración, semilla, relleno— se puede correr dos veces sin duplicar. Una
  migración que cambia una tabla con datos trae su vuelta atrás, o una decisión que diga por qué
  no.
- Si el proyecto no existe, esta unidad crea el esqueleto, solo lo que ella necesita, en las
  carpetas que fijó `/init-build`.
- Si al escribir tests, un motor o un flujo sus reglas —`.claude/rules/testing.md`,
  `engines-pipelines.md`— no se han cargado solas, ábrelas con `Read` y deja una línea
  `pendiente:` con el glob que no casa. **Esta skill no escribe en `.claude/`**: pide permiso a
  una persona y pararía la oleada.

## 4. Correr

La comprobación de conjunto: `<COMMAND_TEST>`, `<COMMAND_BUILD>`, `<COMMAND_LINT>` y
`<COMMAND_SMOKE>`, cada una con su salida como manda la «Política de evidencia» de `stack.md`.
El código de salida es el hecho. Lo que falle aquí sin haber fallado capa a capa es de
integración: arréglalo donde esté, con los tres intentos.

## 5. Probar en vivo

Si la unidad tiene algo que arrancar —una pantalla, un servicio con endpoints aunque no tenga
vista— o trae un motor o un flujo, abre `prueba-en-vivo.md` y
`${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md`, y recorre el primero entero: su §6 dice qué sacar del
segundo. «Sin pantalla» no es «sin nada que arrancar»: una fundación que levanta un servicio
con endpoints reales pasa por aquí, se arranca y se la llama de verdad. Solo se salta este paso
una unidad sin nada de eso: un esquema, un módulo interno.

Si en este paso cambió código, corre la suite entera otra vez antes de evaluar, a un fichero
nuevo: lo que se manda a revisar y lo que se firma es código con su última suite en verde.

## 6. Evaluar — una vez, todos a la vez, unidad congelada

Abre `evaluar.md` y síguelo: dice qué se lanza, con qué encargo y qué se hace con lo que vuelve
—este paso, el triaje y los arreglos—. Los cuatro, en un solo mensaje:

```
   anystack:review-unit    la unidad contra el blueprint. Recibe solo el ID
   /code-review            el código como código, sobre las rutas de la unidad
   /security-review        en un subagente, si la unidad toca una frontera
   /fit-unit               si encaja con las ya firmadas. Aquí solo mira
```

**Mientras leen, no toques la unidad**, y espera a todos antes del triaje: `evaluar.md`
§Mientras leen.

## 7. Triaje

Escribe cada hallazgo en `result.txt` como `bloqueo:` o como `hallazgo:` con «nota», con la
lista cerrada y el formato de `evaluar.md` §Triaje.

Sin ningún bloqueo: al paso 10, con la evidencia del paso 5, si la última suite es posterior al
último cambio de código y está en verde. Las notas no abren una vuelta ni tocan código: quedan
escritas, y las de código las recoge la higiene al cerrar la oleada.

## 8. Arreglar

Abre `evaluar.md` §Arreglar y haz una vuelta: cada bloqueo abierto se cierra con un test que
fallaría sin el arreglo, y la vuelta acaba en verde o la unidad se bloquea. Si lo que falló era
la regla y no el código: `decidir.md` §5.

## 9. Cierre

Lanza `anystack:cierre` con el ID, como dice `evaluar.md` §Cierre. Devuelve, bloqueo por
bloqueo, «cerrado», «cerrado (desmentido)» —un discutido que da por desmentido— o «abierto»,
y no añade nada. Con su veredicto:

```
   todos cerrados, y la suite en verde     →  paso 10
   todos cerrados, pero la suite no está   →  cuenta como un bloqueo abierto más, y sigue la
   en verde o un test se debilitó              fila que toque de abajo
   queda alguno abierto, y era la vuelta 1 →  vuelta 2: otra vez 8 y 9, solo con los abiertos,
                                              y con otro `cierre`
   queda alguno abierto tras la vuelta 2   →  bloqueada, con ésos como razón
```

Lo que se firma es lo que `cierre` miró.

## 10. Firmar

- Antes, lo que deja esta unidad para las siguientes. Si un fallo se llevó dos intentos o
  más y la causa no fue producto sino herramienta o entorno: `trampas.md`. Si necesitó una
  orden que solo vale para ella —la consulta que de verdad comprueba lo que se ve, la semilla
  de un estado—, va a «Cómo se comprueba» de su fichero. Y si tocaste `CLAUDE.md` o
  `stack.md` y pasa de ~200 líneas —se cargan en cada sesión—, mueve a `stack-infra.md` lo que
  la obra no ejecuta.
- La evidencia, en `evidence/<ID>/`: ficheros de verdad —capturas, consola, red, registros,
  salidas de test, la consulta al almacén, `result.json` si es un motor— y el `result.txt` con
  los valores comparados y el porqué de lo decidido.
- Si es una reconstrucción —su `result.txt` empieza por `reconstrucción:`—, antes de firmar
  corre los tests de las unidades que la tienen en su `after`: se firmaron contra la versión
  vieja. Si alguna falla, retírale la prueba (`retirar-prueba.md`) y dilo; no la arregles aquí.
- La línea: `firmada: <AAAA-MM-DD> — <qué se construyó>`, la última de `result.txt`.
- Un solo commit, `<ID>: firmada — <qué>`, con lo que es de la unidad, ruta a ruta: su código y
  sus tests, `evidence/<ID>/`, lo que tocó de `blueprint/` y de `obra/`, lo que movió a
  `history/` al retirar una prueba, y la memoria de `validate-runtime` si la escribió. Si un
  fichero del blueprint lleva cambios que no son tuyos, solo tus trozos:
  `apoyo/commit-a-trozos.md`. **Hasta que este commit existe, la unidad no está firmada.** No lo
  subas: sube la oleada.
- Suelta el cursor (§El cursor).
- Di, corto: qué se construyó; las decisiones irreversibles y las de `juicio`, con su
  `trip_wire`; cuántas vueltas costó; las notas, con su `fichero:línea`; lo pendiente; y qué se
  puede construir ahora. Y para: la siguiente la elige `/build-loop`, o la persona. Sin oleada,
  recomienda a la persona `/clear` antes de la siguiente unidad: la skill vuelve a leerlo todo
  de disco.

## Cuando se bloquea

Bloquea la unidad cuando un paso lo diga, y siempre que ocurra uno de éstos: tres intentos al
mismo fallo; el runtime que no arranca, o `validate-runtime` que no puede correr; una orden que
no se puede averiguar —di cuál—; algo de fuera que no llega; un arreglo que pide rediseñar; un
bloqueo abierto tras la segunda vuelta. Abre `bloquear.md` y síguelo: deja la evidencia
commiteada, el código a medias apartado y el árbol limpio para la siguiente unidad.
