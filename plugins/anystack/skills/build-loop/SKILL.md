---
name: build-loop
description: Construye una oleada — revisa el contrato de las unidades que ya se pueden construir, las construye y firma en serie con /build-unit, pasa /higiene y sube a main. Úsala cuando una persona pida construir lo que toca o seguir con la obra, cuando AHORA.md tenga una oleada abierta que retomar, o con `cerrar` para cerrar con lo firmado una oleada que se quedó parada.
argument-hint: "[cuántas unidades como mucho] | cerrar"
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(mkdir *)
---

# /build-loop

Una **oleada** son las unidades que ya se pueden construir, de principio a fin y sin nadie
delante entre una y otra. `$ARGUMENTS` es el tope de unidades; sin él, el frente entero.

```
   1 abrir       el cursor; el mapa y el frente; el blueprint, reconciliado
   2 contrato    un agente lee las unidades del frente contra el producto entero, y tú
                 corriges lo que encuentre, antes de construir nada
   3 construir   cada unidad con /build-unit, en serie
   4 higiene     todo el repo: duplicación y código muerto                    /higiene
   5 resumen     lo firmado, lo bloqueado, lo decidido
   6 subir       si hay algo irreversible, espera el visto bueno; git push; el CI
```

Cada unidad pasa su `/build-unit` entero, igual que lanzada a mano: la oleada no relaja nada.
Una oleada por llamada. El frente se congela al abrir: lo que se desbloquee al firmar, y la
fundación que abra una unidad —su fichero lo acaba de escribir una máquina y no lo ha leído
nadie—, entran en la siguiente, que abre una persona después de leer el resumen de ésta.

Cómo se guarda y se lee el estado está en `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md`: ábrelo con
`Read` al empezar. Antes de cada fase, reescribe las líneas de oleada de `AHORA.md`; con
`unidad: —`, la `fase` es la de la oleada. Lo que la oleada necesita recordar y no es de una
unidad va a `evidence/OLEADA-<fecha>-<desde>/`: la fecha en que se abrió y su commit `desde`,
para que dos oleadas del mismo día no compartan carpeta.

## Si se retoma

`AHORA.md` existe: léelo antes de nada. Una oleada abierta se retoma siempre, y `hechas` es solo
un resumen (`estado.md` §1).

```
   lleva `oleada:`           es esta oleada, sea de hoy o de otro día —si es de otro día,
                             dilo, con lo que le queda—. Sigue por su `fase`, con su
                             `desde`, su `frente` y su `tope`. Si nombra una unidad,
                             retómala lo primero: /build-unit <ID>, y al volver, el paso 3d
   no lleva `oleada:`        es una unidad lanzada a mano que se quedó a medias: el paso 1
   y nombra una unidad       la retoma, ya dentro de la oleada
```

## Con `cerrar`

La salida de una oleada que se quedó parada: deja de construir y cierra con lo firmado; lo que
falta queda para otra. Sin oleada abierta, no hay nada que cerrar: dilo y para. La unidad que
dejó cosas suyas en el árbol sin firmarse ni bloquearse, la nombre o no el cursor, no se retoma:
bloquéala con `${CLAUDE_PLUGIN_ROOT}/skills/build-unit/bloquear.md` y la razón por la que paró
la oleada, porque la higiene necesita el árbol limpio. Después, el paso 4, o la fase del cursor
si ya es `higiene` o `subir`.

---

## 1. Abrir

- **¿Corrió `/init-build`?** `git log -1 --format=%h --grep='^init-build:'` devuelve un commit.
  Si no, para: lo siguiente es `/blueprint`, `/audit-blueprint` e `/init-build`. Sin él no hay
  punteros comprobados ni órdenes en `obra/stack.md`.
- **¿Está aprobado `PRODUCT.md`?** Si su cabecera no dice `status: approved`, enséñale a la
  persona lo que cambió desde que se aprobó, si lo estuvo, y pregunta si lo aprueba. Con su sí,
  `status: approved` y los tres campos que escribe la aprobación (`approved_by`,
  `last_reviewed`, `approved_through`), y commit `blueprint: PRODUCT.md aprobado por <quien>`.
  Sin él, para.
- **El cursor, ya**, si no venías de uno: `oleada: <hoy>`, `desde: <git rev-parse --short
  HEAD>`, `tope`, `frente: []`, `hechas: []`, `fase: abrir`; si `AHORA.md` nombraba una unidad
  lanzada a mano, conserva su `unidad`. Escríbelo antes de retomar nada: si la sesión se corta
  dentro de esa unidad, lo que se reanuda es la oleada.
- **¿Hay una unidad a medias?** Con las búsquedas de `estado.md` §3. Va la primera, antes que
  nada de lo de abajo: lo que haya sin commitear en `blueprint/` es casi seguro suyo, y
  commitearlo como «de fuera» haría que `/reslice` le retirara la prueba. Retómala con
  `/build-unit <ID>` —si hay varias, de una en una— y sigue aquí cuando firme o se bloquee.
- **¿Hay otra skill a medias en otra sesión?** Un `/new-unit`: un fichero sin commitear con
  `redactado_por: /new-unit`, o una entrada sin commitear de `blueprint/DECISIONS.md` con
  `trigger: /new-unit`. Un `/design-ref` o un `/audit-product`: una entrada sin commitear con
  `trigger: conversación (/design-ref…)` o `/audit-product AUDIT-…`, un fichero con
  `redactado_por: /audit-product`, o una carpeta `evidence/AUDIT-*` o `evidence/DESIGN-*` sin
  commitear. No lo commitees, ni nada de lo que haya sin commitear en `blueprint/` o `design/`
  mientras eso exista —un trozo o una regla ampliada no llevan marca—. Dilo; las unidades que
  toca esperan a otra oleada.
- **El resto de lo que haya sin commitear en `blueprint/` o en `design/`** es lo que quien
  lanza esto quiere construir: commitéalo tal cual, solo esas rutas, `blueprint: encontrado sin commitear
  al abrir la oleada`.
- **¿Cambió el blueprint sin reconciliar?** La señal de `estado.md` §4. Si se enciende, invoca
  `anystack:reslice` con la herramienta `Skill` y síguelo entero antes de calcular el frente: un
  reslice lo cambia.
- **El frente**: el que define `estado.md` §3, en su `order` y hasta el tope. Las bloqueadas
  sin resolver no se reintentan solas. Di lo que queda fuera y por qué.
- **Si el frente está vacío** y hay commits sin subir —`git log origin/main..HEAD`; sin remoto,
  los de después del último cierre de higiene—, la oleada no construye pero sigue: directa al
  paso 4. Si no los hay, borra el cursor y para.
- **El cursor**, ahora con su `frente` y `fase: contrato`.

## 2. El contrato de la oleada

Lanza `anystack:contrato` con los ID del frente. Devuelve hallazgos y no escribe nada. En
cuanto vuelva, guarda su respuesta tal cual en `evidence/OLEADA-<fecha>-<desde>/contrato.md`,
antes de tocar nada. Al retomar con `fase: contrato`:

```
   su commit `contrato:` está en      el contrato está hecho: al paso 3
   `desde`..HEAD
   contrato.md existe                 el agente ya volvió: no lo lances otra vez. Lo que
                                      haya sin commitear en blueprint/ son tus correcciones
                                      a medias: sigue la lista desde donde ibas
   no existe                          nunca volvió: lánzalo
```

Con su lista, decides tú y corriges los ficheros, con `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md`.
Comprueba cada puntero antes de usarlo: el agente también se equivoca.

```
   un hecho —un puntero roto, un ID que falta,    se arregla en su fichero, ahora, y deja su
   dos nombres para lo mismo—                     rastro en DECISIONS.md: decidir.md §5

   una intención —un criterio que no nombra       se decide con la escala de decidir.md y se
   ningún hecho, un error declarado que nadie     escribe en su fichero; si la hereda otra
   provoca, un caso que falta—                    unidad o es irreversible, también en
                                                  DECISIONS.md (decidir.md §4)

   algo que no se sostiene al comprobarlo         se descarta
```

Lo que escribas en `DECISIONS.md` lleva `trigger: contrato de oleada`.

- Lo que una persona escribió o aprobó no se reescribe para que encaje: se rellena lo que falta
  y se arregla lo roto. Si dos cosas suyas chocan, decide diciéndolo —`juicio:`, con su
  `trip_wire`— y llévalo al resumen.
- La batería no crece aquí: el contrato escribe reglas en su fichero, y la batería las provoca
  porque ya están declaradas.
- El contrato rellena y arregla las unidades del frente, que no tienen evidencia. Si cerrar un
  hallazgo pide cambiar una regla que ya cita una unidad firmada, decídelo igual, con su
  `reopens:`, y saca del frente las unidades que tienen a esa firmada en su `after`: se
  quedarían sin base cuando se le retire la prueba. Dilo en el resumen.

Commit `contrato: oleada <fecha>` con lo tocado en `blueprint/` y la carpeta de la oleada, ruta
a ruta; de un fichero que lleve cambios de otro, solo tus trozos
(`${CLAUDE_PLUGIN_ROOT}/apoyo/commit-a-trozos.md`). Si tocó `blueprint/`, enciende la señal a
propósito: la apaga el `/reslice` de antes de la primera unidad (3a), que además obedece los
`reopens:`. El contrato va una vez por oleada: no se repite al retomarla ni entre unidades.

## 3. Construir, en serie

Por cada unidad del `frente`, en su `order`. Antes de cada una, mira en disco su estado
(`estado.md` §2) y el de su `after`, que son quienes mandan:

```
   firmada                               ya está: añádela a `hechas` si falta, y la siguiente
   su commit `<ID>: bloqueada — …` o     ya pasó por esta oleada: no se toca
   `<ID>: abre <otra>` está en
   `desde`..HEAD
   sin evidencia, pero su commit         se le retiró la prueba dentro de esta oleada: no se
   `<ID>: firmada` está en               rehace aquí. Al resumen, y entra en la siguiente
   `desde`..HEAD
   alguna de su `after` ya no está       espera a otra oleada, sin bloquearse: al resumen, con
   firmada                               la que le falta
   a medias, o bloqueada de antes        retómala: /build-unit <ID>
   sin empezar                           constrúyela
```

**a. La señal, antes de cada una.** Si se enciende, `/reslice` y sigue: la oleada no para por
esto. Lo que haya sin commitear en `blueprint/` o en `design/` y no escribiste tú es de alguien
que aún está escribiendo —un `/new-unit` en otra sesión—: no lo commitees, no lo reconcilies a
medias y no lo cuentes entre las rutas de ninguna unidad. La unidad del frente cuyo fichero o
cuyas reglas toca espera a otra oleada, sin bloquearse. Dilo.

**b. El runtime vivo** se recarga o se relanza antes de su prueba en vivo, como dice
`${CLAUDE_PLUGIN_ROOT}/skills/build-unit/prueba-en-vivo.md` §1.

**c. Constrúyela**: `fase: construir` en el cursor, e invoca `anystack:build-unit` con la
herramienta `Skill`, con su ID, y síguelo de principio a fin.

**d. Al volver, mira el disco, no tu memoria**: `git log -1`, `git status --porcelain` y la
última línea de su `result.txt`.

```
   su commit `<ID>: firmada — …` existe      añádela a `hechas`
   su commit `<ID>: bloqueada — …` existe    al resumen, con su razón. La oleada sigue: no
                                             se reintenta ni se rodea
   abrió una fundación y paró —su commit     no tiene ningún defecto: le falta algo que ahora
   `<ID>: abre <otra>` está en el log—       está en el plan. Al resumen
   paró sin dejar nada, con el árbol         si fue una dependencia sin firmar, no tiene
   limpio                                    ningún defecto: al resumen, con lo que dijo. Si
                                             está mal cortada —nada usable de punta a punta—,
                                             bloquéala con bloquear.md y esa razón: si no,
                                             vuelve a cada oleada sin que la mire nadie
   dijo que lo sin commitear no es suyo      no la bloquees ni apartes nada: lo que hay es de
   —estaba sin empezar—                      una persona. Para la oleada y di qué rutas son
   nada de eso, y hay cosas suyas en el      se quedó a medias sin decirlo: bloquéala tú, con
   árbol                                     ${CLAUDE_PLUGIN_ROOT}/skills/build-unit/bloquear.md
                                             y la razón literal
```

Después, en el cursor: `unidad: —`, `fase: construir`, y las cuatro líneas de prosa con el
estado de la oleada. Y la siguiente.

Lo que para la oleada entera es lo que van a compartir todas:

```
   ¿lo que la ha parado le va a pasar igual a sus hermanas?
   no →  bloqueada esa unidad, y la oleada sigue
   sí →  para la oleada: un token caducado, un servidor que no conecta, la red caída. Una
         causa, dicha una vez, y qué hace falta para seguir. El cursor se queda: al
         relanzar se retoma, o con `cerrar` se cierra con lo firmado
```

Y para que esto termine: si dos unidades seguidas vuelven con cosas suyas en el árbol sin
firmarse ni bloquearse —la última fila de la tabla—, deja de construir: dilo, y al paso 4 con lo
firmado. Las que faltan quedan para otra oleada.

## 4. Higiene

`fase: higiene`. Si desde el último `higiene: … — cierre` —o en todo el historial, si no lo
hay— ningún commit toca código, fuera de `evidence/`, `history/`, `blueprint/`, `design/`,
`obra/` y `.claude/`, no corre: al paso 5. Si alguno lo toca, invoca `anystack:higiene` con la
herramienta `Skill` y síguela entera; si se cortó a medias, ella misma se retoma. Si se niega
porque la suite está en rojo, la oleada no sube así: el paso 6 lo dice.

## 5. Resumen

`fase: subir`. La señal, una última vez: si algo cambió en el blueprint mientras se construía la
última unidad, `/reslice` ahora, y lo que reabra entra en este resumen.

Di, corto, de todo lo que va a subir —lo que va por delante del remoto, sea de esta oleada o de
una que se quedó sin subir—:

- qué se firmó, qué se bloqueó y por qué, y qué quedó fuera —«`/design-ref` primero», una
  dependencia que perdió su prueba, lo que paró sin defecto—;
- las decisiones irreversibles, primero y aparte, cada una con qué se decidió, con qué apoyo y
  su `trip_wire`; después las de `juicio:`; de las demás, un recuento. Salen de lo que cambió en
  `blueprint/DECISIONS.md` desde lo último que subió: `git diff origin/main..HEAD --
  blueprint/DECISIONS.md`, o desde `desde` si no hay remoto;
- lo que cambió el contrato, lo que retiró cada `/reslice` y por qué, y lo que tocó la higiene;
- las notas de los revisores que nadie arregló, con su `fichero:línea`;
- lo pendiente: lo que no se pudo comprobar, dicho como pendiente;
- si alguna unidad trajo un framework o una plataforma que cambia la tabla de skills de diseño
  del paso 4 de `/init-build`: el cambio exacto en el `skillOverrides` de
  `.claude/settings.json`, para que lo aplique la persona —la obra no escribe ahí, y
  `/init-build` ya no corre con la obra empezada—;
- si algún fichero pasa de lo que mide `/status`.

## 6. Subir

Todo arreglo de esta fase es un commit de la unidad dueña del fallo, con su test y tres
intentos al mismo fallo; si cambia lo que afirma su evidencia, se le retira la prueba.

**No se sube con la suite en rojo.** La última corrida entera —la de la higiene, si corrió—
tiene que estar en verde. Si no, arréglalo —`<ID>: arreglo — <qué>`—; si no se consigue, la
oleada se queda en `fase: subir`, dicho con la unidad y el fallo, para que lo mire una persona.

Si lo que va a subir trae alguna decisión irreversible, **espera el visto bueno de la persona**:
enséñaselas y pregunta, una sola vez, si suben así. Es la única pregunta de esta fase. Mientras
contesta, el cursor sigue en `fase: subir`: si la sesión se cierra, al relanzar se retoma aquí.

- Con su sí, o sin ninguna irreversible: se sube.
- Con un «no» a una, lo rechazado no sube, ni su código:
  1. Qué va en su lugar lo dice la persona con su «no», o se le pide entonces: es parte de la
     misma respuesta.
  2. Una entrada nueva en `DECISIONS.md`, a su nombre, que sustituye a la rechazada
     —`supersedes`—, con el qué reescrito en su fichero —su `written_to`— y en su `reopens:` la
     unidad que la tomó, o, si no la tomó una unidad firmada —una de `/init-build`, del contrato,
     de `/new-unit` o de una bloqueada—, las firmadas que cumplen esa regla. Commit `blueprint:
     <DEC nueva> sustituye a <DEC rechazada>`.
  3. Si la tomó una unidad firmada, se deshace su código, no su registro: `git revert
     --no-commit` de su commit de firma, y lo
     que ese commit tocó en `blueprint/`, `evidence/`, `history/` y `obra/`, de vuelta a como
     está —`git checkout HEAD -- <esas rutas>`—: la decisión rechazada se queda, sustituida, y
     la evidencia la retira `/reslice`. Commit `<ID>: revertida — <DEC rechazada>`: un commit
     nuevo, sin reescribir la historia. Después, la suite entera. Si queda en rojo porque otra
     unidad firmada después se apoyaba en ese código, revierte ésa igual y escribe otra entrada
     que la nombre en su `reopens:` —una entrada commiteada no se edita—, hasta verde. Si no la
     tomó ninguna unidad firmada, no hay código que revertir: directo al 4.
  4. `/reslice`, que retira la prueba de las del `reopens:`. Vuelven en la siguiente oleada, y
     leerán la regla ya corregida.
  5. Lo demás sube.

Antes de `git push`, tres lecturas:

```
   remoto   `git remote get-url origin` no está vacío. Sin remoto: dilo y cierra la oleada
            en local, que es el estado normal de un repo sin conectar
   rama     estás en `main`. Aquí no hay otras
   árbol    `git status --porcelain` no enseña nada tuyo sin commitear. Lo que haya en
            blueprint/ o design/ de alguien que aún escribe no impide subir: el push lleva
            commits
```

Y `git push`, nunca `--force`. Si falla —rechazado, sin red—, dilo tal cual y no lo reintentes a
ciegas: el cursor se queda en `fase: subir`.

Después, el CI, si `<COMMAND_CI_WAIT>` no es «no aplica»: en segundo plano, y espera su salida.
En rojo, arréglalo —`<ID>: arreglo de CI — <qué>`— y vuelve a subir; si tocó código de
producto y no solo tests, dilo. Sin arreglo tras los tres intentos, dilo y para con `main` en
rojo nombrado. Si el rojo es del instrumento, relánzalo. Y si subir despliega,
`<COMMAND_SMOKE_DEPLOYED>` cuando acabe.

Cierra: borra `AHORA.md`. Y la siguiente orden:

- si la oleada firmó dos unidades o más, `/anystack:audit-product <IDs>`: cada una se firmó
  mirando la suya, y lo que la oleada dejó entre ellas no lo ha mirado nadie. Las que volvían de
  una pasada de conjunto —el repaso pendiente de `estado.md` §5— no cuentan para esas dos: para
  ésas, aunque sea una, `/anystack:audit-product repaso <IDs>`;
- si no, `/anystack:build-loop` otra vez, si se desbloqueó algo; o `/anystack:status`.

Y para.
