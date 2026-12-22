---
name: build-loop
description: Construye una oleada — revisa el contrato de las unidades que ya se pueden construir, las construye y firma en serie con /build-unit, pasa /higiene y sube a main. Úsala cuando una persona pida construir lo que toca o seguir con la obra, cuando AHORA.md tenga una oleada abierta que retomar, o con `cerrar` para cerrar con lo firmado una oleada que se quedó parada.
argument-hint: "[cuántas unidades como mucho] | cerrar"
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(mkdir *), Bash(grep *)
---

# /build-loop

Una **oleada** son las unidades que ya se pueden construir —y las que solo esperan a otra de
ellas—, de principio a fin y sin nadie delante entre una y otra. `$ARGUMENTS` es el tope de
unidades.

```
   1 abrir       el cursor; el mapa y el frente; el blueprint, reconciliado
   2 contrato    escribes los criterios del frente, un agente lo lee contra el producto
                 entero, y corriges lo que encuentre, antes de construir nada
   3 construir   cada unidad con /build-unit, en serie
   4 higiene     todo el repo, con /higiene: duplicación y código muerto
   5 resumen     lo firmado, lo bloqueado, lo decidido
   6 subir       si hay algo irreversible, espera el visto bueno —en modo autónomo,
                 no—; git push; el CI
```

Cada unidad pasa su `/build-unit` entero, igual que lanzada a mano: la oleada no relaja nada.
Una oleada por llamada. El frente se congela al abrir: lo que se quedó fuera, y la
fundación que abra una unidad —su fichero lo acaba de escribir una máquina y no lo ha leído
nadie—, entran en la siguiente, que abre una persona después de leer el resumen de ésta.

Cómo se guarda y se lee el estado está en `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md`: ábrelo con
`Read` al empezar. Y el modo: salvo que `obra/stack.md` diga `Modo: con pausas`, la oleada es
autónoma —también sin línea `Modo:`— y no pregunta nada: qué se hace en cada pregunta lo dice
`${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` §8; ábrelo también. Antes de cada fase, reescribe las líneas de oleada de `AHORA.md`. Lo que es
de la oleada y no de una unidad va a su carpeta, `evidence/OLEADA-<fecha>-<desde>/`:
`contrato.md` (§2), `higiene/` (§4) y `resumen.md` (§5).

## Lo primero: la sincronía

Antes de leer `AHORA.md`, de buscar unidades a medias y de commitear nada:
`"${CLAUDE_PLUGIN_ROOT}"/apoyo/sincronia.sh` (`estado.md` §6). Si el repo no vive en una carpeta
que sincroniza Google Drive dice «no aplica», y se sigue. Si sale con 1, lo que nombra lo trajo
Drive y no es estado: un `cursor viejo:` no se retoma, un `resucitado:` no es una unidad a
medias ni algo «encontrado sin commitear» en `blueprint/` o `design/`. Dilo con sus rutas,
pregunta qué hacer —también en modo autónomo— y para hasta que conteste: no abras ni retomes
una oleada sobre un disco que no es de fiar. Sus avisos, y el 2 de «sin comprobar», se dicen y
van al resumen.

## Si se retoma

`AHORA.md` existe: léelo antes de nada —después de la sincronía—. Una oleada abierta se retoma
siempre (`estado.md` §1).

```
   lleva `oleada:`           es esta oleada —si es de otro día, dilo, con lo que le queda—.
                             Con `frente: []`, `fuera: []` y una `fase` que no es `higiene`
                             ni `subir`, el paso 1 no terminó: vuelve a él. Si no, sigue por
                             su `fase` —`subir` entra por el paso 5—, con su `desde`, su
                             `frente` y su `tope` (`estado.md` §1); si nombra una unidad, lo
                             primero la señal (`estado.md` §4) —encendida, /reslice— y ella:
                             /build-unit <ID>, y al volver, el paso 3d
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
  Si no, para: lo siguiente es `/blueprint`, `/audit-blueprint` e `/init-build`.
- **¿Está aprobado `PRODUCT.md`?** Si su cabecera no dice `status: approved`, enséñale a la
  persona lo que cambió desde que se aprobó, si lo estuvo, y las irreversibles posteriores a su
  `approved_through` anterior, y pregunta si lo aprueba. Con su sí, `status: approved` y los
  tres campos que escribe la aprobación (`approved_by`, `last_reviewed`, `approved_through`), y
  commit `blueprint: PRODUCT.md aprobado por <quien>`. Sin él, para. En modo autónomo
  (`decidir.md` §8) no se pregunta ni se aprueba: se sigue con él sin aprobar, y el resumen
  lo dice en una línea.
- **El cursor, ya**, si no venías de uno: `oleada: <hoy>`, `desde: <git rev-parse --short HEAD>`,
  `tope`, `frente: []`, `hechas: []`, `fuera: []`, `fase: abrir`; si `AHORA.md` nombraba una unidad
  lanzada a mano, conserva sus líneas, `fase` incluida. Escríbelo antes de retomar nada: si la
  sesión se corta dentro de esa unidad, lo que se reanuda es la oleada.
- **¿Hay una unidad a medias?** Con las búsquedas de `estado.md` §3. Va la primera, antes que nada
  de lo de abajo: lo que haya sin commitear en `blueprint/` es casi seguro suyo, y no es «de fuera».
  Antes, la señal (`estado.md` §4): encendida, `/reslice`, que a una a medias no le quita nada. Y
  retómala con `/build-unit <ID>`; si hay varias, de una en una. Sigue aquí cuando firme o se
  bloquee; si para sin una cosa ni la otra, la fila que case de la tabla del 3d.
- **¿Hay otra skill a medias en otra sesión?** Un `/new-unit`: un fichero sin seguir con
  `redactado_por: /new-unit`, o una entrada sin commitear de `DECISIONS.md` con
  `trigger: /new-unit`. Un `/design-ref`, un `/audit-product` o un `/audit-blueprint`: una
  entrada sin commitear con `trigger: conversación (/design-ref…)` o `/audit-product AUDIT-…`,
  un fichero con `redactado_por: /audit-product`, o una carpeta `evidence/AUDIT-*`, `DESIGN-*`
  o `BLUEPRINT-*` sin commitear. No lo commitees, ni nada de lo que haya sin commitear en
  `blueprint/` o `design/` mientras eso exista —un trozo o una regla ampliada no llevan marca—.
  Dilo, con la orden que la termina, que es relanzar esa misma skill —a `/anystack:new-unit`, sin
  nada detrás—; las unidades que toca esperan a otra oleada.
- **El resto de lo que haya sin commitear en `blueprint/` o en `design/`** es lo que quien
  lanza esto quiere construir: commitéalo tal cual, solo esas rutas, `blueprint: encontrado
  sin commitear al abrir la oleada`.
- **¿Cambió el blueprint sin reconciliar?** La señal de `estado.md` §4. Si se enciende, invoca
  `anystack:reslice` con la herramienta `Skill` y síguelo entero antes de calcular el frente: un
  reslice lo cambia.
- **El frente**: el que define `estado.md` §3, en su orden y hasta el tope; sin él, pregunta
  (`estado.md` §1) —en modo autónomo no: `tope: 3`, y el resumen lo dice—. La fundación que abrió la
  unidad retomada arriba —su `<ID>: abre <otra>` ya está en `desde`..HEAD— no entra: entra en la
  siguiente. Las bloqueadas sin resolver no se reintentan solas. Di lo que queda fuera y por qué.
- **Si el frente está vacío** y hay commits sin subir —`git log origin/main..HEAD`; con remoto
  y sin `origin/main`, todos; sin remoto, los de después de la última oleada cerrada, o todos
  si no hay ninguna (`estado.md` §5)—, la oleada no construye pero sigue: directa al paso 4. Si
  no los hay, borra el cursor y para.
- **El cursor**, ahora con su `frente` y `fase: contrato`.

## 2. El contrato de la oleada

Los criterios de una unidad se escriben aquí, justo antes de construirla, con el diseño y el
frente entero delante. Tres pasos: escribes los de cada unidad del frente que lleva la marca o
pide re-derivarlos, cada una con su commit `contrato: criterios <ID>`; `anystack:contrato` lee
el frente contra el producto entero; y corriges lo que encuentre, commit `contrato: oleada
<fecha>`. Cómo, y cómo se retoma con `fase: contrato`, en
`${CLAUDE_PLUGIN_ROOT}/apoyo/criterios.md` §4: ábrelo con `Read` y síguelo entero.

Esos commits tocan `blueprint/` y encienden la señal a propósito: la apaga el `/reslice` de
antes de la primera unidad (3a), que además obedece los `reopens:`. El contrato va una vez por
oleada: no se repite al retomarla ni entre unidades. Si después cambia una regla que cita una
del frente, la re-deriva su `/build-unit`.

## 3. Construir, en serie

Por cada unidad del `frente`, en su orden. Antes de cada una, mira en disco su estado
(`estado.md` §2) y el de su `after`, que son quienes mandan; de arriba abajo, vale la primera
fila que case:

```
   firmada                               ya está: añádela a `hechas` si falta, y la siguiente
   su commit `<ID>: bloqueada — …` o     ya pasó por esta oleada: no se toca
   `<ID>: abre <otra>` está en
   `desde`..HEAD
   sin evidencia, pero su commit         se le retiró la prueba dentro de esta oleada: no se
   `<ID>: firmada` está en               rehace aquí. Al resumen, y entra en la siguiente
   `desde`..HEAD
   alguna de su `after` no está          espera a otra oleada, sin bloquearse ni lanzarla: al
   firmada —no firmó en esta oleada,     resumen, con la que le falta
   o perdió la prueba—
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
   `<ID>: abre <otra>` está en               está en el plan. Al resumen
   `desde`..HEAD—
   paró sin dejar nada, con el árbol         si fue una dependencia sin firmar, aún llevaba la
   limpio                                    marca o tiene dos objetivos, no tiene ningún
                                             defecto: a `fuera:`, con lo que dijo. Si está mal
                                             cortada —nada usable de punta a punta—, bloquéala
                                             con bloquear.md y esa razón: si no, vuelve a cada
                                             oleada sin que la mire nadie
   dijo que lo sin commitear no es suyo      no la bloquees ni apartes nada: es de una persona.
   —estaba sin empezar—, o lo paró lo que    Para la oleada y el runtime (3b); di qué rutas son
   trajo Drive (`estado.md` §6)
   nada de eso, y hay cosas suyas en el      se quedó a medias sin decirlo: bloquéala tú, con
   árbol                                     bloquear.md y la razón literal
```

Después, en el cursor: `unidad: —`, `fase: construir`, y las cuatro líneas de prosa con el
estado de la oleada. Y la siguiente.

Lo que para la oleada entera es lo que van a compartir todas:

```
   ¿lo que la ha parado le va a pasar igual a sus hermanas?
   no →  bloqueada esa unidad, y la oleada sigue
   sí →  para la oleada y el runtime (3b) —un token caducado, la red caída—. Una
         causa, dicha una vez, y qué hace falta para seguir. El cursor se queda: al
         relanzar se retoma, o con `cerrar` se cierra con lo firmado
```

Y para que esto termine: si dos unidades seguidas caen en la última fila de la tabla —cosas
suyas en el árbol, sin firma ni bloqueo—, deja de construir: dilo, y al paso 4 con lo
firmado. Las que faltan quedan para otra oleada.

## 4. Higiene

`fase: higiene`; detén el runtime vivo (3b). Si desde el último `higiene: … — cierre` —o en
todo el historial, si no lo hay— ningún commit toca código, fuera de `evidence/`, `history/`,
`blueprint/`, `design/`, `obra/` y `.claude/`, no corre: al paso 5. Si alguno lo toca, invoca
`anystack:higiene` con la herramienta `Skill` y síguela entera: deja lo suyo en la `higiene/` de
la oleada, y si se cortó a medias, ella misma se retoma. Si se niega porque la suite está en
rojo, la oleada no sube así: el paso 6 lo dice.

## 5. Resumen

`fase: subir`. Si el `resumen.md` de esta oleada ya está commiteado, la persona ya contestó, o no
había pregunta: a las lecturas del paso 6. Si en `desde`..HEAD hay un `blueprint: … sustituye a …`
sin un `reslice:` detrás, un «no» se cortó: sigue por el punto que le falte de
`${CLAUDE_PLUGIN_ROOT}/skills/build-loop/rechazo.md` —el 3 si a esa entrada la tomó una unidad
firmada y no hay `<ID>: revertida` detrás; si no, el 4—. Después, o si ése ya acabó, los «no» que el
final de un `resumen.md` sin commitear apunte sin deshacer, y sin volver a preguntar por ellos. Si
no hay nada de eso, la señal, una última vez: si algo cambió en el blueprint mientras se construía
la última unidad, `/reslice` ahora, y lo que reabra entra en este resumen.

Escríbelo en `resumen.md` y dilo, corto, de todo lo que va a subir —lo que va por delante del
remoto, sea de esta oleada o de una que se quedó sin subir—. Su primera línea, cómo acabó cada
unidad: `unidades: SCR-012 firmada · SCR-013 bloqueada · SCR-014 fuera`. Debajo, en modo autónomo,
«Elegido sin preguntar» (`decidir.md` §8), y después:

- qué se firmó, qué se bloqueó, por qué y qué la desbloquea (`build-unit/bloquear.md`, paso 7),
  y qué quedó fuera —«`/design-ref` primero», lo que esperó a una de su `after` que no firmó o
  perdió la prueba, y lo que guarda el `fuera:` del cursor (`estado.md` §1). Partir la que tenía
  dos objetivos es de la persona, a mano y con `/reslice`—;
- las decisiones irreversibles, primero y aparte, cada una con qué se decidió, con qué apoyo y
  su `trip_wire`; después, aparte, los `juicio:` del contrato —`trigger: contrato de oleada`—:
  intención que nadie escribió y que ya está construida, para que la vea una persona antes de
  subir; después los demás `juicio:`; de las demás, un recuento. Salen de lo que va a subir de
  `blueprint/DECISIONS.md` (`estado.md` §5);
- lo que cambió el contrato, lo que retiró cada `/reslice` y por qué, y lo que tocó la higiene;
- las notas de los revisores que nadie arregló, con su `fichero:línea`;
- lo pendiente: lo que no se pudo comprobar, dicho como pendiente;
- si alguna unidad trajo un framework o una plataforma que cambia la tabla de skills de diseño
  del paso 4 de `/init-build`: el cambio exacto en el `skillOverrides` de
  `.claude/settings.json`, para que lo aplique la persona —la obra no escribe ahí, e
  `/init-build` ya no vuelve a correr—;
- si algún fichero pasa de lo que mide `/status`.

## 6. Subir

Todo arreglo de esta fase es un commit de la unidad dueña del fallo, con su test y tres
intentos al mismo fallo; si cambia lo que afirma su evidencia, se le retira la prueba.

**No se sube con la suite en rojo.** La última corrida entera —la de la higiene, si corrió—
tiene que estar en verde. Si no, arréglalo —`<ID>: arreglo — <qué>`—; si no se consigue, la
oleada se queda en `fase: subir`, dicho con la unidad y el fallo, para que lo mire una persona.
Un rojo esperado (`build-unit/retirar-prueba.md`) no se arregla aquí ni para esta fase: sigue,
con su pregunta y su resumen, y la lectura «suite» deja la oleada en local.

Si lo que va a subir —lo que no ha visto una persona, `estado.md` §5— trae alguna decisión
irreversible, **espera el visto bueno de la persona**: enséñaselas y pregunta, una sola vez, si
suben así. Es la única pregunta de esta fase. Mientras contesta, el cursor sigue en
`fase: subir`: si la sesión se cierra, al relanzar `subir` entra por el paso 5, que sabe si ya
contestó. En modo autónomo (`decidir.md` §8) no se pregunta: suben, y ya van las primeras en
`resumen.md`.

- Con su sí, o sin ninguna irreversible: se sube.
- Con un «no» a una, lo rechazado no sube, ni su código: qué va en su lugar y cómo se deshace,
  en `${CLAUDE_PLUGIN_ROOT}/skills/build-loop/rechazo.md`. Ábrelo con `Read` y síguelo entero.

Después, lo que contestó al final de `resumen.md` —o nada, si no hubo pregunta—, y commit
`oleada: <fecha> — resumen: <los ID que firmó, o «ninguna firmada»>` con la carpeta de la oleada
(`estado.md` §5). Antes de `git push`, seis lecturas:

```
   remoto   `git remote get-url origin` no está vacío. Sin remoto: dilo y cierra la oleada
            en local, que es el estado normal de un repo sin conectar
   rama     estás en `main`. Aquí no hay otras
   árbol    `git status --porcelain` no enseña nada tuyo sin commitear. Lo que haya en
            blueprint/ o design/ de alguien que aún escribe no impide subir: el push lleva
            commits
   suite    la última corrida entera no trae ningún rojo esperado. Si lo trae, no se sube:
            dilo, con las unidades que faltan por rehacer, y cierra en local
   retenido en lo que no ha subido, ningún `blueprint: … — sin revertir` (rechazo.md) tiene
            en el `reopens:` de su entrada una unidad del blueprint sin firmar después de
            ella (`estado.md` §5). Si la tiene, no se sube: dilo, con ellas, y cierra en local
   nube     `"${CLAUDE_PLUGIN_ROOT}"/apoyo/sincronia.sh` sale con 0: «no aplica» si el repo no
            vive en una carpeta que sincroniza Google Drive. Si sale con 1, algo que trajo
            Drive está en el árbol: no se sube; dilo con sus rutas y pregunta qué hacer,
            también en modo autónomo. Con 2 no pudo mirar: dilo como pendiente, y sube
            (`estado.md` §6)
```

Y `git push origin main` —la primera vez, `main` no sigue a ninguna rama—, nunca `--force`. Si
falla —rechazado, sin red—, dilo tal cual y no lo reintentes a ciegas: el cursor se queda en
`fase: subir`.

Después, el CI, si `<COMMAND_CI_WAIT>` no es «no aplica»: en segundo plano, y espera su salida.
En rojo, arréglalo —`<ID>: arreglo de CI — <qué>`— y vuelve a subir; si tocó código de
producto y no solo tests, dilo. Sin arreglo tras los tres intentos, dilo y para con `main` en
rojo nombrado. Si el rojo es del instrumento, relánzalo. Y si subir despliega,
`<COMMAND_SMOKE_DEPLOYED>` cuando acabe.

Cierra: borra `AHORA.md`. Y la siguiente orden:

- si hay dos firmadas o más, de esta oleada o de las de antes, que ninguna pasada de conjunto
  posterior a su última firma lleva en su `alcance:` —la primera línea de cada
  `evidence/AUDIT-*/result.txt`, como las cuenta `/status`—, `/anystack:audit-product <esas IDs>`:
  cada una se firmó mirando la suya, y lo que hay entre ellas no lo ha mirado nadie. Con oleadas de
  una unidad, contando solo las de ésta no tocaría nunca. Las que volvían de una pasada de conjunto
  —el repaso pendiente de `estado.md` §5— no cuentan para esas dos: para ésas, aunque sea una,
  `/anystack:audit-product repaso <IDs>`;
- si no, `/anystack:build-loop` otra vez, si se desbloqueó algo; o `/anystack:status`.

Y para.
