---
name: build-loop
description: Construye una oleada — revisa el contrato de las unidades que ya se pueden construir, las construye y firma en serie con /build-unit, pasa /higiene y sube a main. Úsala cuando una persona la pida o cuando AHORA.md tenga una oleada abierta que retomar.
argument-hint: "[cuántas unidades como mucho] | cerrar"
allowed-tools: Read, Grep, Glob, Bash(git *)
---

# /build-loop

Una **oleada** son las unidades que ya se pueden construir, de principio a fin y sin nadie
delante entre una y otra. `$ARGUMENTS` es el tope de unidades; sin él, el frente entero. Con
`cerrar`, la oleada abierta deja de construir y pasa a la higiene, al resumen y a subir con lo
que tenga firmado: es la salida de una oleada que se quedó parada.

```
   abrir       el cursor; el mapa y el frente; el blueprint, reconciliado
   contrato    un agente lee las unidades del frente contra el producto entero, y tú
               corriges lo que encuentre, antes de construir nada
   construir   cada unidad con /build-unit, en serie
   higiene     todo el repo: duplicación y código muerto                    /higiene
   resumen     lo firmado, lo bloqueado, lo decidido
   subir       si hay algo irreversible, espera el visto bueno; git push; el CI
```

**No relaja nada**: cada unidad pasa su `/build-unit` entero, igual que lanzada a mano.

Una oleada por llamada. El frente se congela al abrir: lo que se desbloquee al firmar entra en
la siguiente, que abre una persona después de leer el resumen de ésta.

Cómo se guarda y se lee el estado está en `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md`: ábrelo con
`Read` al empezar. **Antes de cada fase, reescribe las líneas de oleada de `AHORA.md`**; con
`unidad: —`, la `fase` es la de la oleada. Lo que la oleada necesita recordar y no es de una
unidad va a `evidence/OLEADA-<fecha>-<desde>/` —la fecha en que se abrió y su commit `desde`:
dos oleadas del mismo día no comparten carpeta—.

## Si se retoma

`AHORA.md` existe. Léelo antes de nada. Que una oleada abierta se retoma siempre y que `hechas`
es solo un resumen lo dice `estado.md` §1.

```
   lleva `oleada:`           es esta oleada, sea de hoy o de otro día. Si es de otro día,
                             dilo, con lo que le queda. Sigue por su `fase`, con su
                             `frente` y su `tope`. Si nombra una unidad, retómala lo
                             primero: /build-unit <ID>; al volver, el paso 3d
   no lleva `oleada:`        es una unidad lanzada a mano que se quedó a medias: el paso 1
   y nombra una unidad       la retoma, ya dentro de la oleada
```

---

## 1. Abrir

- **¿Corrió `/init-build`?** `git log -1 --format=%h --grep='^init-build:'` tiene que devolver
  un commit. Si no, para: lo siguiente es `/blueprint`, `/audit-blueprint` e `/init-build`.
  Sin él no hay punteros comprobados ni órdenes en `obra/stack.md`.
- **¿Está aprobado `PRODUCT.md`?** Si su cabecera no dice `status: approved` —alguien lo volvió
  a borrador, o cambió después de aprobarse—, enséñale a la persona lo que cambió y pregunta
  si lo aprueba. Con su sí, escribe los campos de aprobación y commitea `blueprint: PRODUCT.md
  aprobado por <quien>`. Sin él, para.
- **El cursor, ya**: `oleada: <hoy>`, `desde: <git rev-parse --short HEAD>`, `tope`,
  `frente: []`, `hechas: []`, `fase: abrir` —y si `AHORA.md` ya nombraba una unidad lanzada a
  mano, conserva su `unidad`—. Escríbelo antes de retomar nada: si la sesión se corta dentro de
  esa unidad, lo que se reanuda es la oleada.
- **¿Hay una unidad a medias?** Con las búsquedas de `estado.md` §3. Si la hay, va la primera,
  antes que nada de lo de abajo: lo que haya sin commitear en `blueprint/` es casi seguro suyo,
  y commitearlo como «de fuera» haría que `/reslice` le retirara la evidencia. Retómala con
  `/build-unit <ID>` y sigue aquí cuando firme o se bloquee.
- **¿Hay un `/new-unit` a medias en otra sesión?** Un fichero sin commitear con
  `redactado_por: /new-unit`, o una entrada sin commitear de `blueprint/DECISIONS.md` con
  `trigger: /new-unit`: no lo commitees. Dilo, y las unidades que toca esperan a otra oleada.
- **El resto de lo que haya sin commitear en `blueprint/` o en `design/`** es lo que quien lanza
  esto quiere construir: commitéalo tal cual, solo esas rutas, `blueprint: encontrado sin
  commitear al abrir la oleada`.
- **¿Cambió el blueprint sin reconciliar?** La señal de `estado.md` §4. Si se enciende, invoca
  `/reslice` con la herramienta `Skill` y síguelo entero: un reslice cambia el frente.
- **El frente**: el que define `estado.md` §3, en su `order` y hasta el tope. Las bloqueadas
  sin resolver no se reintentan solas. Di lo que queda fuera y por qué.
- **Si el frente está vacío**: mira si hay commits sin subir —`git log origin/main..HEAD`, o
  todo el historial si no hay remoto—. Si los hay, la oleada no construye nada pero sigue: va
  directa a la higiene, al resumen y a subir. Si no los hay, borra el cursor y para.
- **El cursor**, ahora con su `frente` y `fase: contrato`.

## 2. El contrato de la oleada

Lanza **`anystack:contrato`** con los ID del frente. Devuelve hallazgos y no escribe nada.

**En cuanto vuelva, guarda su respuesta tal cual en
`evidence/OLEADA-<fecha>-<desde>/contrato.md`**, antes de tocar nada. Si la sesión se corta
aquí, al retomar con `fase: contrato`:

```
   ese fichero existe      el agente ya volvió: no lo lances otra vez. Lo que haya sin
                           commitear en blueprint/ son tus correcciones a medias: sigue
                           aplicando la lista desde donde ibas
   no existe               nunca volvió: lánzalo
```

Con su lista, **decides tú y corriges los ficheros**, con `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md`.
Comprueba cada puntero antes de usarlo.

```
   un HECHO —un puntero roto, un ID que falta,    se arregla en su fichero, ahora, y deja su
   dos nombres para lo mismo—                     rastro en DECISIONS.md: decidir.md §5

   INTENCIÓN —un criterio que no nombra ningún    se decide con la escala de decidir.md, se
   hecho, un error declarado que nadie provoca,   escribe en su fichero y, si la hereda otra
   un caso que falta—                             unidad, también en DECISIONS.md

   algo que no se sostiene al comprobarlo         se descarta
```

Lo que escribas en `DECISIONS.md` lleva `trigger: contrato de oleada`.

- No reescribas lo que una persona escribió o aprobó para que encaje: rellena lo que falta y
  arregla lo roto. Si dos cosas suyas chocan, decide diciéndolo —`juicio:`, con su
  `trip_wire`— y llévalo al resumen.
- La batería no crece aquí: se sigue derivando de lo declarado. Lo que el contrato añade es una
  regla escrita en su fichero, y la batería la provoca porque ya está declarada.
- El contrato rellena y arregla en las unidades del frente, que no tienen evidencia. Si cerrar
  un hallazgo pide **cambiar** una regla que ya cita una unidad firmada, decídelo igual, con su
  `reopens:`, y saca de esta oleada las unidades del frente que la tienen en su `after`: se
  quedarían sin base cuando se le retire la prueba. Dilo en el resumen.

Commit `contrato: oleada <fecha>` con lo tocado en `blueprint/` y la carpeta de la oleada, ruta
a ruta; de un fichero que lleve cambios de otro, solo tus trozos
(`${CLAUDE_PLUGIN_ROOT}/apoyo/commit-a-trozos.md`). Ese commit enciende la señal a propósito:
la apaga el `/reslice` de justo antes de la primera unidad, que además obedece los `reopens:`.

El contrato va una vez por oleada: con su commit hecho, no se repite ni al retomarla ni entre
unidades.

## 3. Construir, en serie

Por cada unidad del `frente`, en su `order`. **Antes de cada una, mira su estado en disco**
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

**c. Constrúyela**: `fase: construir` en el cursor, e invoca `anystack:build-unit <ID>` con la
herramienta `Skill`, con el ID, y síguelo de principio a fin.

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

Después, en el cursor: `unidad: —`, `fase: construir`, y las cuatro líneas de prosa
reescritas con el estado de la oleada. Y la siguiente.

**Lo que para la oleada entera** es lo que van a compartir todas:

```
   ¿lo que la ha parado le va a pasar igual a sus hermanas?
   no →  bloqueada esa unidad, y la oleada sigue
   sí →  PARA LA OLEADA: un token caducado, un servidor que no conecta, la red caída. Una
         causa, dicha una vez, y qué hace falta para seguir. El cursor se queda: al
         relanzar se retoma, o con `cerrar` se cierra con lo que haya firmado
```

Y dos reglas que hacen que esto termine:

- **Una fundación que nace dentro de la oleada no entra en ella**: su fichero lo acaba de
  escribir una máquina y no lo ha leído nadie. Entra en la siguiente.
- **Si dos unidades seguidas vuelven con cosas suyas en el árbol y sin firmarse ni bloquearse
  —la última fila de la tabla—, deja de construir**: dilo, y pasa al paso 4 con lo que haya
  firmado. Las que faltan quedan para otra oleada.

## 4. Higiene

`fase: higiene`. Invoca `anystack:higiene` con la herramienta `Skill` y síguela entera.

- Sin ningún commit de código sin subir, no corre.
- Si su commit de cierre —`higiene: … — cierre`— ya está en `desde`..HEAD, ya se hizo: no la
  repitas. Si se cortó a medias, ella misma se retoma.
- Si se niega porque la suite está en rojo, la oleada no sube así: el paso 6 lo dice.

## 5. Resumen

`fase: subir`. **La señal, una última vez**: si algo cambió en el blueprint mientras se
construía la última unidad, `/reslice` ahora, y lo que reabra entra en este resumen.

Di, corto, de todo lo que va a subir —lo que va por delante del remoto, sea de esta oleada o de
una que se quedó sin subir—:

- qué se firmó, qué se bloqueó y por qué, y qué quedó fuera —«`/design-ref` primero», una
  dependencia que perdió su prueba, lo que paró sin defecto—;
- **las decisiones irreversibles**, primero y aparte, cada una con qué se decidió, con qué
  apoyo y su `trip_wire`; después las de `juicio:`; de las demás, un recuento. Salen de lo que
  cambió en `blueprint/DECISIONS.md` desde lo último que subió —`git diff
  origin/main..HEAD -- blueprint/DECISIONS.md`, o desde `desde` si no hay remoto—;
- lo que cambió el contrato, lo que retiró cada `/reslice` y por qué, y lo que tocó la higiene;
- las notas que dejaron los revisores y nadie arregló, con su `fichero:línea`;
- lo pendiente: lo que no se pudo comprobar, dicho como pendiente;
- si alguna unidad trajo un framework o una plataforma que deja apagada en
  `.claude/settings.json` una skill de diseño que haría falta: lo ajusta la persona, o
  `/init-build`; la obra no escribe ahí;
- y si algún fichero se ha pasado de lo que mide `/status`.

## 6. Subir

**No se sube con la suite en rojo.** La última corrida entera —la de la higiene— tiene que
estar en verde. Si no: arréglalo con un commit de la unidad dueña del fallo —`<ID>: arreglo —
<qué>`, con su test; tres intentos al mismo fallo— y, si no se consigue, la oleada se queda en
`fase: subir`, dicho con la unidad y el fallo, para que lo mire una persona.

**Si lo que va a subir trae alguna decisión irreversible, espera el visto bueno de la
persona**: enséñaselas y pregunta, una sola vez, si suben así. Es la única pregunta de esta
fase. Mientras contesta, el cursor se queda en `fase: subir`: si la sesión se cierra, al
relanzar se retoma aquí.

- Con su sí, o sin ninguna irreversible: se sube.
- **Con un «no» a una, lo rechazado no sube, ni su código**:
  1. Qué va en su lugar lo dice la persona con su «no», o se le pide entonces: es parte de la
     misma respuesta.
  2. Una entrada nueva en `DECISIONS.md`, a su nombre, que sustituye a la rechazada
     —`supersedes`—, con el qué reescrito en su fichero —su `written_to`— y la unidad que la
     tomó en su `reopens:`.
  3. Su código se deshace con `git revert` del commit de firma de esa unidad: un commit nuevo,
     sin reescribir la historia. Después, la suite entera. Si queda en rojo porque otra unidad
     firmada después se apoyaba en ese código, revierte también ésa —va al `reopens:`—, y así
     hasta verde.
  4. `/reslice`, que retira la prueba de las del `reopens:`. Vuelven en la siguiente oleada,
     y leerán la regla ya corregida.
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

Y `git push`, **nunca `--force`**. Si falla —rechazado, sin red—, dilo tal cual y no lo
reintentes a ciegas: el cursor se queda en `fase: subir`.

**Después, el CI**, si `<COMMAND_CI_WAIT>` no es «no aplica»: en segundo plano, y espera su
salida. En rojo: arréglalo con un commit nuevo que empieza por el ID de la unidad dueña del
fallo —`<ID>: arreglo de CI — <qué>`—, con su test, y vuelve a subir; si tocó código de
producto y no solo tests, va al resumen; si cambia lo que afirma su evidencia, se le retira la
prueba. Tres intentos al mismo fallo, y si no, dilo y para con `main` en rojo nombrado. Si el
rojo es del instrumento, relánzalo. Y si subir despliega, `<COMMAND_SMOKE_DEPLOYED>` cuando
acabe.

**Cierra**: borra `AHORA.md`. Y la siguiente orden:

- con dos unidades o más firmadas por primera vez —o firmadas otra vez porque cambió una regla
  o por un bug—, `/anystack:audit-product` con sus ID: cada una se firmó mirando la suya, y lo
  que la oleada dejó entre ellas no lo ha mirado nadie. Para
  las que volvían de una pasada de conjunto, `/anystack:audit-product repaso <IDs>`;
- si no, `/anystack:build-loop` otra vez, si se desbloqueó algo; o `/anystack:status`.

Y para.
