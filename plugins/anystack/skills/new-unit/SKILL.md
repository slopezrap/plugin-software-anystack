---
name: new-unit
description: Añade al blueprint algo que el producto aún no hace (una pantalla, una funcionalidad, un módulo) — decide si es unidad nueva, trozo de otra o ya existe, escribe sus reglas y su fichero con la forma que /build-unit necesita, lo comprueba contra el plan entero y lo reconcilia. Úsala con la obra empezada, cuando la persona pida una capacidad nueva.
disable-model-invocation: true
argument-hint: "<qué quieres que haga el producto, en tus palabras>"
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(grep *), Bash(python3 *)
---

# /new-unit

`$ARGUMENTS` es lo que se quiere que el producto haga y hoy no hace, dicho como se diría. Si
viene vacío, y no hay una pasada cortada que retomar (paso 1), pídelo y espera.

Aquí se decide con el plan entero delante, antes de que `/build-unit` abra la unidad mirando solo
lo suyo. **No construye nada**, y el aspecto no lo escribe: si se ve, lo aprueba una persona en
`/design-ref`.

Abre con `Read`: `blueprint/README.md`, `${CLAUDE_PLUGIN_ROOT}/apoyo/cortar.md`,
`${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` y `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md`.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

## 1. Antes de empezar

- **¿Se cortó un `/new-unit`?** Una entrada sin commitear de `DECISIONS.md` con
  `trigger: /new-unit …`, o un fichero sin seguir por git con `redactado_por: /new-unit …`, es una
  pasada que no llegó a su commit, y mientras siga ahí ninguna oleada commitea nada de `blueprint/`
  ni de `design/`. Dilo y pregunta si la está escribiendo otra sesión —también en modo autónomo:
  solo lo sabe quien te lanza—. Si no, termínala antes que nada, traiga lo que traiga `$ARGUMENTS`:
  la petición está en esa entrada, con sus palabras; mira qué reglas, qué fichero de unidad y qué
  diseño existen ya, y haz lo que falte de los pasos 4 a 7. Lo que dejó ella no es un «ya existe»
  del paso 3. Si `$ARGUMENTS` pide otra cosa, es otra llamada.
- **Sin obra empezada** (`estado.md` §2): lo que se quiera añadir se escribe en el blueprint y
  lo revisa `/init-build` con lo demás. Dilo y para.
- **El candado.** Si `AHORA.md` nombra una unidad en curso y lo que decidas toca su fichero o una
  regla que cita, **para antes de escribir** y espera a que cierre: terminaría contra la regla
  que ya leyó y se firmaría después de tu cambio, en falso. Si no la tocas, o hay una oleada
  abierta, sigue; el paso 6 dice qué cambia.

## 2. Leer

- `blueprint/PRODUCT.md` y `blueprint/comun/`, enteros;
- la cabecera y el «Qué consigue el actor» de cada unidad: sin el plan delante no se puede
  decidir si esto ya existe, si es un trozo de otra o dónde va;
- los nombres de `blueprint/compartido/`, y entero cada fichero que vayas a usar o a extender;
- de `blueprint/DECISIONS.md`, lo que toca a las unidades y las reglas que vas a usar o a
  extender, como dice `decidir.md` §6: lo general ya está en los ficheros que lees;
- el estado de cada unidad que vayas a tocar;
- `blueprint/ORIGINAL.md`, solo si la petición y lo anterior no contestan algo;
- los moldes que vayas a usar: `${CLAUDE_PLUGIN_ROOT}/templates/blueprint/unidades/unidad.md`, y
  para un fichero nuevo de `compartido/`, el suyo en
  `${CLAUDE_PLUGIN_ROOT}/templates/blueprint/compartido/`: `DOM-entidad.md`, `DATA-vista.md`,
  `INT-sistema.md`, `ENG-motor.md`, `PIPE-flujo.md`, `AGT-arnes.md`, `BLQ-bloque.md`,
  `EST-estructura.md` o `JOUR-recorrido.md`. Si trae el primer chat o el primer bloque de agentes, también
  `${CLAUDE_PLUGIN_ROOT}/templates/blueprint/comun/agentes.md`.

## 3. Qué es esto — la decisión que más pesa

Una unidad de más cuesta su vertical entera, su prueba en vivo y su firma; un criterio metido
donde no toca deja una unidad que hace dos cosas y no se puede probar ninguna por separado. La
vara es la de `cortar.md` §«Qué es una unidad».

```
   YA EXISTE       una unidad o una regla ya lo cubre. Di cuál y para. Si está firmada y no
                   lo hace, es un defecto de esa unidad: `/build-unit <ID> rehacer`

   ES UN TROZO     un control, un campo, un paso de algo que ya existe. No abre unidad: se
                   declara en la que lo contiene, con su criterio al final

   ES UNA UNIDAD   una capacidad que un actor completa de principio a fin, con criterios
                   propios que alguien puede comprobar por separado

   SON VARIAS      describe más de un objetivo de actor. Un fichero por cada uno
```

- Si lo pedido **cambia** lo que ya hace —otro criterio, no uno más—, no es esta skill: dilo y
  para. Lo que toca es editar esa regla, con su decisión y su `reopens:`, y después `/reslice`.
- **Un trozo dentro de una unidad con evidencia le cambia el contrato**: perderá su firma y se
  reconstruirá. Es el coste correcto, y se dice con su ID. No lo escondas abriendo una unidad
  aparte para no tocarla.
- **Si `PRODUCT.md` lo dejaba fuera de la v1**, quien lo pide ahora es quien lo escribió, y lo
  de ahora es más nuevo: sácalo de la lista, dilo en su decisión bajo «Qué sustituye», y ponlo
  lo primero del resumen. Busca los `measured_by` que citaban esa línea: cada decisión que se
  apoyaba en ella se sustituye con una entrada nueva que la declare en `supersedes`, y si su
  unidad tiene evidencia, va al `reopens:`.

**Si es un trozo, una unidad o varias, escribe ya la entrada de la petición** (paso 6), con el
ID que tendrá —el de cada unidad nueva, por la regla del paso 5, o el de la que recibe el
trozo—. Hasta el commit es lo único escrito que dice que esto lo pidió una persona: una
compactación se llevaría sus palabras, y por ella reconoce una oleada abierta en otra sesión
que esto no es suyo.

## 4. Las reglas, antes que la unidad

Una unidad que cita un ID que no existe es un puntero roto desde el primer commit.

Contesta «Qué usa y por qué», línea a línea, como en el paso 2 de `/build-unit`. Por cada cosa
que aplique, una de tres:

- **Ya existe y basta** → se cita. Busca antes de crear: una entidad nueva que resulta ser una
  que ya existe con otro nombre es el fallo de dos nombres para una cosa.
- **Existe y hay que extenderla** —un campo, una transición, un rol—: busca quién cita esa
  regla y pregúntate si su evidencia sigue probando lo que afirma. Añadir lo que nadie más usa
  no invalida nada; cambiar lo que una regla ya significaba, sí. Si le cambia el significado a
  quien la cita, mejor una regla nueva.
- **No existe** → regla nueva, con su ID, donde dice `cortar.md` §«Qué va en cada zona»: en el
  fichero de la unidad si es solo suya —un `BLQ-*` va siempre a `compartido/`—, en
  `compartido/` si la usan dos, en `comun/` si vale para todo; un `BR-*` nuevo, en `PRODUCT.md`. Que pase el test de la frase.

Tres cosas que se cuelan siempre en una unidad añadida tarde:

- **Lo que hoy vive dentro de otra unidad y ahora tiene dos consumidores.** Si esa unidad está
  sin construir: la regla sube a `compartido/` —una mudanza, mismo contenido—, y si se gana la
  fundación, con las dos detrás. Si ya está construida: no se abre una fundación para lo que ya
  existe; la regla sube igual, la unidad que lo aloja va en el `after` de ésta, y su «Qué usa y
  por qué» dice que usa ese módulo. Es apartarse a propósito, con su decisión y su `trip_wire`.
- **La entrada.** De dónde se llega es parte de la unidad: si es por la navegación, extiende
  `ARM-2` y cítalo; si es un control en otra pantalla, lo declara esta unidad, en «Llega desde»
  y en sus controles obligatorios; y si entra en un recorrido, actualiza el `pantallas:` de ese
  `JOUR-*`: un recorrido que no la nombra no la anda nadie.
- **El aspecto.** El `design_ref` se deja vacío. Lo que sí se escribe son sus `ui_states` y sus
  controles obligatorios, que es lo que el diseño no puede perder.

## 5. El fichero de la unidad, y comprobarlo

Desde el molde, `blueprint/unidades/<ID>-<slug>.md`. Cada fichero que crees, éste o uno de
`compartido/`, con `redactado_por: /new-unit <AAAA-MM-DD>`.

- **`id`**: el siguiente libre que no aparezca ni en `unidades/`, ni en `history/`, ni en
  `DECISIONS.md`. Un ID que ya fue de otra unidad hereda sus decisiones y su expediente.
- **`after`**, en una línea: lo que tiene que estar firmado antes. Si tiene pantalla, el
  armazón va en su `after`. No puede cerrar un ciclo.
- **`uses`**, y en el cuerpo los ID concretos; cada dato visible, con su fila de valor único.
- **Lo que declara**, entero y no solo el camino feliz: sus variantes, sus errores y sus
  estados —vacío, cargando, error y sin permiso, salvo que se diga por qué no—, y en «Hace
  cierta», los dos casos de cada `BR-*`.
- **«Criterios» y «Cómo se comprueba»**, con la marca del molde, «lo rellena el contrato de su
  oleada»: los escribe el contrato de la oleada que la construya. Debajo, ya, lo observable de
  la petición, numerado y con el `DEC-nnn` de su entrada: es lo que dijo la persona
  (`${CLAUDE_PLUGIN_ROOT}/apoyo/criterios.md` §1).

**Si es un trozo**: lo suyo se declara en la unidad que lo contiene, y lo observable de la
petición va como criterio al final de su lista —lleve o no la marca—, para no renumerar los que
ya tienen test. Si la unidad ya tiene criterios, cada afirmación que añadiste lleva el suyo, y
cada acción nueva sus bordes, también al final (`criterios.md` §2–§3).

**Y comprueba lo que tocaste.** Primero el guion, desde la raíz del repo:
`python3 "${CLAUDE_PLUGIN_ROOT}/apoyo/comprobar.py"`: lo suyo, arreglado; un fallo que ya
estaba, dicho; y un nombre del mundo que se parece a un ID se deja. Después, con el alcance de lo escrito y
con `Grep`, no de memoria: cada ID que creaste lo cita alguien; un paso, una variante o un criterio que
habla de reintentos, de permisos o de un estado cita su regla; si es `ui` y hay armazón, está en su
`after`; sin `python3`, que cada puntero resuelve y `after` sigue sin ciclos; y la lista «Antes de darla por buena» del molde, que se juzga desde allí y no se queda en el fichero.
Lo que salga se arregla aquí.

## 6. Registrar, diseñar, commitear, reconciliar

**`DECISIONS.md`**:

- **Una entrada para la petición** —si no la escribiste ya en el paso 3—, con `decided_by` a
  nombre de quien la hizo y sus palabras
  literales en el cuerpo: es lo que convierte lo que dijo en una línea escrita por una persona.
  Su `written_to`, **solo** lo que pidió: el ID de la unidad, o el de la que recibe el trozo.
  Las reglas que escribiste tú van en el `written_to` de la entrada que las decidió: si no, un
  juicio tuyo llevaría el nombre de una persona.
- **Una entrada por cada hueco que cerraste tú**, con su apoyo tal cual, su alternativa y su
  `trip_wire`; las irreversibles, con `irreversible: true`. La petición puede ser la línea de
  una `derivada` si de verdad prohíbe la alternativa; lo que no dijo no se le atribuye.
- **`reopens:`** con las unidades cuya evidencia deja de probar lo que afirma.
- En todas, `trigger: /new-unit <ID>` y `unidad: <ID>`: por ahí las encuentra `review-unit`.
- El número de cada entrada, leído justo antes de escribirla: otra sesión puede haber escrito
  uno entre medias.

**Si algo de esto se ve** —una `kind: ui` nueva, o un trozo que cambia lo que se ve de una
pantalla—, **pasa por el diseño antes del commit**: abre con `Read`
`${CLAUDE_PLUGIN_ROOT}/skills/design-ref/SKILL.md` y síguela por su paso 0, con esos ID. Antes
y no después: con el diseño en otro commit, una oleada podría construirla entre los dos sin
maqueta. Mientras esperas la aprobación, avisa a la persona de que no lance `/build-loop` hasta
que esto se commitee.

**El commit**: uno, con lo tuyo de `blueprint/` y lo que dejó el diseño en `design/` e
`history/`, ruta a ruta, con un mensaje que empiece por **`new-unit:`** —nunca por el ID de la
unidad: este commit tiene que encender la señal—. Si un fichero lleva cambios de otro, solo
tus trozos: `${CLAUDE_PLUGIN_ROOT}/apoyo/commit-a-trozos.md`.

**Y reconcilia**: vuelve a mirar `AHORA.md` —una oleada pudo abrirse mientras escribías o
esperabas la aprobación—. Sin unidad en curso ni oleada abierta, invoca `anystack:reslice` con
la herramienta `Skill` y síguelo entero. Con una de las dos, no lo corras: para en el commit y deja
la señal encendida; la oleada la reconcilia antes de su siguiente unidad, o antes de su resumen
si ya no le queda ninguna.

## 7. Cerrar

Di, corto:

- qué decidiste que era —unidad, trozo, varias, o ya existía— y por qué, en una frase;
- si sacaste algo de lo que `PRODUCT.md` dejaba fuera;
- el ID o los ID, su `after`, y si se puede construir ya o qué espera;
- el diseño aprobado, o que se quedó sin él y por qué;
- **qué unidades pierden su firma** y por qué. Nunca en silencio;
- qué decidiste en nombre de la persona: las irreversibles, las de `juicio:`, y un recuento de
  las demás;
- la siguiente orden: `/anystack:build-unit <ID>`, o `/anystack:build-loop`. Si quedó sin
  reconciliar por una oleada abierta, dilo: ésa lo reconcilia, pero su frente ya está fijado, y
  una unidad nueva espera a la siguiente.

Para aquí.
