# /build-unit — bloquear una unidad, abrir una fundación que falta, y retomar una bloqueada

Lo abren `/build-unit` —cuando una unidad no puede seguir o hay que soltar una abandonada, cuando
falta una fundación, y en el paso 1 al retomar una bloqueada— y `/build-loop`, cuando una se
quedó a medias sin decirlo. Bloquear es un resultado correcto. Lo que cuida este fichero es que
la siguiente unidad encuentre el árbol limpio: el código a medias de ésta no puede colarse en su
commit ni hacer pasar en tu máquina lo que fallará en cuanto falte.

---

## Bloquear

**1. La razón, escrita para quien no estaba.** Qué falla, cómo se reproduce —la orden—, qué se
probó y con qué resultado, y qué la desbloquearía y quién: una credencial, una decisión, un
rediseño, la fundación que espera, un bloqueo que siguió abierto. Va en
`evidence/<ID>/result.txt`, encima de la línea terminal.

Si la causa es de herramienta o de entorno —un servidor que no arranca, una herramienta que
falla a ratos— y no de producto, abre antes `trampas.md`: la siguiente unidad va a caer en lo
mismo, y ésta ya no llega al paso 10, donde se escriben.

**2. Aparta el código a medias.** Las rutas de la unidad (`SKILL.md` §Las rutas de la unidad),
nombradas una a una:

```
   git rev-parse --short HEAD                              el commit base: apúntalo
   git reset -q                                            vacía el índice; no toca ningún fichero
   git stash push -u -m "<ID>" -- <ruta> <ruta> …          -u se lleva también lo nuevo
   git rev-parse --short stash@{0}                         el commit del stash: apúntalo
```

El `reset` va siempre, porque el stash guarda el índice entero y no solo esas rutas: con código
movido o borrado con git, falla y deja el árbol sucio; y con la prueba de otra unidad movida a
`history/`, al recuperarlo borraría la evidencia que ésa ya haya vuelto a firmar. Saca las rutas de
`git status --porcelain` después de él: un fichero movido son dos, la de antes y la de ahora.

Nunca un `git stash` a secas: se llevaría la evidencia y el blueprint, que sí se commitean. Si
la unidad no dejó código —se bloqueó en el paso 1 o en el 2—, no hay nada que apartar, y la
línea lo dice.

**3. La línea terminal**, la última de `result.txt`:

```
   bloqueada: <AAAA-MM-DD> — <la razón, en una frase> — en: <fase>, vuelta <n> — stash: <commit del stash> — base: <commit>
```

Sin código: `— stash: ninguno`. `en:` es la fase del cursor en que se paró —`leer`, si fue en el
paso 1, que no lo escribe—, y `vuelta`, las vueltas de arreglos ya gastadas: al retomarla es lo
único que dice por dónde seguir. Si era una vuelta de arreglos, la razón nombra los bloqueos que
siguieron abiertos.

**4. Commitea todo lo suyo que no es código de producto**, ruta a ruta: lo de esta unidad que
quede en el árbol tras el stash —`evidence/<ID>/`, lo que cambió en `blueprint/`, el literal
de maqueta que corrigió su contrato (`apoyo/criterios.md` §2), lo que escribió en `obra/`, lo que
movió a `history/` y la memoria de `validate-runtime`—, y comprueba
con `git status` que no queda nada suyo. Dos cosas que se olvidan: si le retiró la prueba a otra, la
salida de su `evidence/<otra>/` ya no está preparada, y se añade aunque la carpeta no exista
—`git add history/<otra>/<fecha> evidence/<otra>`—; y una orden de `obra/stack.md` que corre código
que acabas de apartar se deja como estaba, con ella apuntada en `result.txt`: la siguiente unidad la
daría por buena. De un fichero con cambios de otro, solo tus trozos:
`apoyo/commit-a-trozos.md`. Lo de otra sesión sin commitear en `blueprint/` o `design/` no se
toca. Mensaje: `<ID>: bloqueada — <razón corta>`. Lo decidido en esta unidad vale aunque ella
no se haya cerrado, y la línea `bloqueada:` solo cuenta commiteada.

**5. Reinicia el almacén y el runtime locales**, con `<COMMAND_RESET>` de `obra/stack.md`, y
para el servidor que arrancaste: una migración o una semilla a medias de esta unidad no puede
ser el punto de partida de la siguiente. Si esa orden es «no aplica», dilo en el resumen.

**6. Comprueba y suelta el cursor.** Tras el reinicio, `git status --porcelain` sigue sin
enseñar nada de esta unidad. Suelta el cursor como dice `SKILL.md` §El cursor.

**7. Di, corto**: qué se bloqueó, por qué, qué la desbloquea y quién. Si la desbloquea una
decisión de una persona, el camino entero: su entrada en `DECISIONS.md`, a su nombre y con
`unidad: <ID>`, commiteada como `blueprint: decisión para <ID>`; y después
`/anystack:build-loop`, que reconcilia solo, o, a mano, `/anystack:reslice` —ese commit al
blueprint no es de una unidad, y `/build-unit` no retoma hasta que se reconcilie— y
`/anystack:build-unit <ID>`. En los demás casos, cuando esté: `/anystack:build-loop` o
`/anystack:build-unit <ID>`. Y para. En una oleada, el control vuelve a `/build-loop`: una
bloqueada no cancela la oleada ni se reintenta en ella.

Lo firmado antes no se toca. Y si esta unidad reescribió una regla que otra firmada cita, esa
otra perdió su prueba cuando se reescribió —`decidir.md` §4—, y no la recupera porque ésta se
bloquee.

---

## Una fundación que falta

Lo compartido que hace falta, que nadie ha construido y que se gana una unidad propia según
`apoyo/cortar.md`. Se ve en el paso 1, o más tarde, al leer o al construir, que es cuando
aparece el valor que la hace fundación. Sin su fichero, el día que le toque no tendrá nada que
leer; sin los `after`, la hermana que también la necesita arrancaría igual y construiría lo
mismo otra vez.

1. Comprueba que no depende —directa o indirectamente— de ésta ni de ninguna que dependa de
   ella: sería un ciclo. Si lo es, no la escribas: bloquea ésta (arriba) y dilo, para que lo
   rediseñe una persona.
2. Escribe su fichero de unidad desde
   `${CLAUDE_PLUGIN_ROOT}/templates/blueprint/unidades/unidad.md`, con `kind: foundation`,
   `redactado_por: /build-unit <AAAA-MM-DD>` y su `order` justo delante del de ésta.
   «Criterios» y «Cómo se comprueba», con la marca del molde y nada debajo: los escribe el
   contrato de su oleada (`apoyo/criterios.md` §1).
3. Mete su ID en el `after` de ésta y de toda unidad que la necesite: un `Grep` en
   `blueprint/unidades/` de lo compartido que va a construir.
4. Commitea solo eso, `<ID>: abre <ID de la fundación>`; de un fichero con cambios de otro, solo
   tus trozos. Ese mensaje es como `/build-loop` reconoce una fundación nacida en su oleada.
5. Si esta unidad aún no ha dejado nada —ni `evidence/<ID>/` ni código—, suelta el cursor si
   ya lo escribiste (`SKILL.md` §El cursor), di qué se abrió y para: no tiene ningún defecto. Si
   ya dejó cosas, bloquéala (arriba) con la razón «espera a <ID de la fundación>».

---

## Retomar

Su última línea terminal es `bloqueada:`. ¿Está resuelto lo que la bloqueaba?

```
   esperaba algo de fuera          llegó: la credencial, el acceso, el entorno de pruebas
   esperaba una fundación          esa fundación está firmada
   esperaba una decisión, o un     hay una entrada en DECISIONS.md que lo decide, o la regla
   arreglo pedía rediseñar         está reescrita. Si no la hay, es de una persona: no la
                                   decidas tú aquí para poder seguir
   un bloqueo siguió abierto       una persona ha dicho qué se hace con él —cómo se arregla,
   tras la segunda vuelta, o la    que no era un bloqueo, o que la regla cambia— en una
   bloqueó una pasada de           entrada de DECISIONS.md a su nombre con `unidad: <ID>`.
   conjunto                        Sin ella no está resuelta: volver a intentarlo sin nada
                                   nuevo es una tercera vuelta con otro nombre
   esperaba que se rehiciera otra  esa otra está firmada otra vez. O lleva ésta en su `after`,
                                   directa o indirectamente: entonces no se espera —ella no
                                   entra sin tu firma—, y lo que quedó abierto se arregla aquí
                                   (`evaluar.md` §Arreglar)
   un fallo de herramienta o de    lo que lo causaba ya no está, comprobado: el commit que
   entorno agotó los intentos      cambió la orden o la configuración, o el servicio que
                                   vuelve a responder
   la abandonó una persona         ella lo dice, en una entrada de DECISIONS.md con
                                   `unidad: <ID>`
```

Si no lo está, para con la misma razón. Si tiene más de una línea `bloqueada:`, dilo antes de
seguir: puede ser la misma pregunta con otra cara.

**1.** Escribe una línea nueva en `result.txt`: `retomada: <AAAA-MM-DD> — <qué cambió>`. Y reescribe
el cursor con la fase de `en:` —o `leer`, si no la trae o no es una fase; si `en:` es `arreglar` o
`cierre`, `fase: arreglar` con la `vuelta:` siguiente, para que una compactación no relance `cierre`
sin haber arreglado nada— (`estado.md` §1).

**2. Recupera el código**, si la línea nombra un stash. Por su commit, que es lo único que no
depende de cuántos stashes haya encima:

```
   git stash apply <commit del stash>                       apply: el stash se queda
```

- Si el commit actual no es el `base:` de la línea, otras unidades se firmaron entre medias:
  es lo normal. Si `apply` da conflictos, resuélvelos a favor de lo firmado —es lo que tiene
  prueba— y vuelve a escribir encima lo de esta unidad.
- Si dice `already exists, no checkout`, otra unidad creó entre medias un fichero que aquí era
  nuevo: lo demás vuelve, y ése se queda como está. El tuyo lo enseña
  `git show <commit del stash>^3:<ruta>`: júntalos a mano antes del punto 4, que suelta el stash.
- Si ese commit ya no existe —otra máquina, se soltó—, no hay código que recuperar: construye
  la unidad desde su `result.txt`, que dice qué capas estaban cerradas y qué costó.
- La orden de `obra/stack.md` que el bloqueo dejó como estaba, si la hubo, vuelve con su código:
  está en `result.txt`.

**3. Corre la suite entera antes de seguir**, con la salida a `evidence/<ID>/suite-retomada-<n>.log`
y cada rojo esperado que traiga en su línea `pendiente:`: con ella compara `cierre`, no con la de
antes del bloqueo. Con lo recuperado encima del código de ahora,
cualquier capa que se dio por cerrada puede no estarlo: las líneas `capa:` anteriores a la
`bloqueada:` valen como historia, no como estado. Vuelve a cerrar cada capa con su orden.

**4. Cuando la suite pase —verde admite el rojo esperado de `retirar-prueba.md`—, suelta el
stash.** `drop` no acepta un commit: hay que darle su posición.

```
   git stash list --format='%gd %h'        busca la línea de ese commit: te da su stash@{n}
   git stash drop stash@{n}
```

**5. Sigue por la fase que dice `en:`**, con los intentos a cero para lo que cambió y los
gastados contra un fallo que sigue igual, contando. Si la línea no trae `en:` —la bloqueó una
pasada de conjunto, no su obra—, por el paso 2.

- Si se bloqueó en una vuelta de arreglos, y no le toca evaluarse otra vez —el punto siguiente—,
  las líneas `bloqueo:` abiertas siguen siendo la
  lista: arréglalas y pasa por `cierre`, con una sola vuelta por retomada —en el cursor, la
  `vuelta:` siguiente a la última gastada; si `cierre` deja alguno abierto, se bloquea otra
  vez—. El fichero de ese cierre es `revisiones/cierre-<n>.md`, con `n` el siguiente al último
  que haya en `revisiones/`.
- La evaluación del paso 6 no se repite si ya ocurrió —sus hallazgos están en `revisiones/`, en
  `review-unit.md`, `code-review.md`, `security-review.md` o `fit-unit.md`; `revisiones/contrato.md`
  no cuenta: es de su contrato—, salvo en tres casos, y entonces sí, de nuevo y una sola vez, con lo
  que `evaluar.md` lanza para su alcance. En cuanto sepas que le toca —casi siempre al retomarla, en
  el punto 1—, mueve los informes de la vez anterior, menos `contrato.md`, a
  `revisiones/antes-<n>/`: con ellos en su sitio, la evaluación pasaría por hecha. Y a cada
  `bloqueo:` sin cerrar, `— sustituido` al final: lo que pedía puede no ser ya verdad, y lo que siga en
  pie lo vuelven a encontrar los revisores. Evaluada otra
  vez, tiene otra vez dos vueltas, las dos siguientes a la última gastada:
  - cambió una regla que la unidad cita, o un criterio de su fichero —al volver, su contrato
    re-deriva los que citan una regla cambiada (`apoyo/criterios.md` §3)—;
  - cambió su `design_ref`;
  - al retomarla se reescribió más de lo que los bloqueos pedían: un rediseño, o no había
    stash y se construyó de nuevo. Ese código no lo ha mirado nadie.
