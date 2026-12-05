# /build-unit — bloquear una unidad, y retomarla

Lo abren `/build-unit` cuando una unidad no puede seguir o hay que soltar una abandonada,
`/build-loop` cuando una se quedó a medias sin decirlo, y el paso 1 de `/build-unit` al
retomar una bloqueada. Bloquear es un resultado correcto. Lo que cuida este fichero es que la
siguiente unidad encuentre el árbol limpio: el código a medias de ésta no puede colarse en su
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
   git stash push -u -m "<ID>" -- <ruta> <ruta> …          -u se lleva también lo nuevo
   git rev-parse --short stash@{0}                         el commit del stash: apúntalo
```

Nunca un `git stash` a secas: se llevaría la evidencia y el blueprint, que sí se commitean. Si
la unidad no dejó código —se bloqueó en el paso 1 o en el 2—, no hay nada que apartar, y la
línea lo dice.

**3. La línea terminal**, la última de `result.txt`:

```
   bloqueada: <AAAA-MM-DD> — <la razón, en una frase> — en: <fase>, vuelta <n> — stash: <commit del stash> — base: <commit>
```

Sin código: `— stash: ninguno`. `en:` es la fase del cursor en que se paró, y `vuelta` las
vueltas de arreglos ya gastadas: al retomarla es lo único que dice por dónde seguir. Si era una
vuelta de arreglos, nombra en la razón los bloqueos que siguieron abiertos.

**4. Commitea todo lo suyo que no es código de producto.** Commitea, ruta a ruta, todo lo de
esta unidad que quede en el árbol tras el stash —`evidence/<ID>/`, lo que cambió en
`blueprint/`, lo que escribió en `obra/`, lo que movió a `history/` y la memoria de
`validate-runtime`— y comprueba con `git status` que no queda nada suyo. De un fichero con
cambios de otro, solo tus trozos: `apoyo/commit-a-trozos.md`. Lo de otra sesión sin commitear
en `blueprint/` o `design/` no se toca. Mensaje: `<ID>: bloqueada — <razón corta>`. Lo decidido
en esta unidad vale aunque ella no se haya cerrado, y la línea `bloqueada:` solo cuenta
commiteada.

**5. Reinicia el almacén y el runtime locales**, con `<COMMAND_RESET>` de `obra/stack.md`, y
para el servidor que arrancaste. Una migración o una semilla a medias de esta unidad no puede
ser el punto de partida de la siguiente. Si esa orden es «no aplica», dilo en el resumen.

**6. Comprueba y suelta el cursor.** Tras el reinicio, `git status --porcelain` sigue sin
enseñar nada de esta unidad. Suelta el cursor como dice `SKILL.md` §El cursor.

**7. Di, corto**: qué se bloqueó, por qué, qué la desbloquea y quién. Y para. En una oleada,
el control vuelve a `/build-loop`: una bloqueada no cancela la oleada ni se reintenta en ella.

Lo que se firmó antes no se toca. Y si esta unidad había reescrito una regla que otra firmada
cita, esa otra ya perdió su prueba cuando se reescribió —`decidir.md` §4—: no se deshace por
bloquear ésta.

---

## Retomar

Su última línea terminal es `bloqueada:`. ¿Está resuelto lo que la bloqueaba?

```
   esperaba algo de fuera          llegó: la credencial, el acceso, el entorno de pruebas
   esperaba una fundación          esa fundación está firmada
   esperaba una decisión, o un     hay una entrada en DECISIONS.md que lo decide, o la regla
   arreglo pedía rediseñar         está reescrita. Si no la hay, es de una persona: no la
                                   decidas tú aquí para poder seguir
   un bloqueo siguió abierto       una persona ha dicho qué se hace con él: cómo se arregla,
   tras la segunda vuelta          que no era un bloqueo, o que la regla cambia. Sin eso, no
                                   está resuelta: volver a intentarlo sin nada nuevo es una
                                   tercera vuelta con otro nombre
   un fallo de herramienta o de    lo que lo causaba ya no está, comprobado: el commit que
   entorno agotó los intentos      cambió la orden o la configuración, o el servicio que
                                   vuelve a responder
   la abandonó una persona         ella dice que se retoma
```

Si no lo está, para con la misma razón. Si tiene más de una línea `bloqueada:`, dilo antes de
seguir: puede ser la misma pregunta con otra cara.

**1.** Escribe una línea nueva en `result.txt`: `retomada: <AAAA-MM-DD> — <qué cambió>`. Y
reescribe el cursor con la fase de `en:` (`estado.md` §1).

**2. Recupera el código**, si la línea nombra un stash. Por su commit, que es lo único que no
depende de cuántos stashes haya encima:

```
   git stash apply <commit del stash>                       apply: el stash se queda
```

- Si el commit actual no es el `base:` de la línea, otras unidades se firmaron entre medias:
  es lo normal. Si `apply` da conflictos, resuélvelos a favor de lo firmado —es lo que tiene
  prueba— y vuelve a escribir encima lo de esta unidad.
- Si ese commit ya no existe —otra máquina, se soltó—, no hay código que recuperar: construye
  la unidad desde su `result.txt`, que dice qué capas estaban cerradas y qué costó.

**3. Corre la suite entera antes de seguir.** Con lo recuperado encima del código de ahora,
cualquier capa que se dio por cerrada puede no estarlo: las líneas `capa:` anteriores a la
`bloqueada:` valen como historia, no como estado. Vuelve a cerrar cada capa con su orden.

**4. Cuando la suite pase, suelta el stash.** `drop` no acepta un commit: hay que darle su
posición.

```
   git stash list --format='%gd %h'        busca la línea de ese commit: te da su stash@{n}
   git stash drop stash@{n}
```

**5. Sigue por la fase que dice `en:`**, con los intentos a cero para lo que cambió y los
gastados contra un fallo que sigue igual, contando. Si la línea no trae `en:` —la bloqueó una
pasada de conjunto, no su obra—, por el paso 1.

- Si se bloqueó en una vuelta de arreglos, las líneas `bloqueo:` abiertas siguen siendo la
  lista: arréglalas y pasa por `cierre`, con una sola vuelta por retomada —en el cursor, la
  `vuelta:` siguiente a la última gastada; si `cierre` deja alguno abierto, se bloquea otra
  vez—. El fichero de ese cierre es `revisiones/cierre-<n>.md`, con `n` el siguiente al último
  que haya en `revisiones/`.
- La evaluación del paso 6 no se repite si ya ocurrió —sus hallazgos están en
  `revisiones/`—, salvo en tres casos, y entonces sí, entera y una vez:
  - cambió una regla que la unidad cita;
  - cambió su `design_ref`;
  - al retomarla se reescribió más de lo que los bloqueos pedían: un rediseño, o no había
    stash y se construyó de nuevo. Ese código no lo ha mirado nadie.
