---
name: retro
description: Mira cómo se construyó este producto desde la última /retro —qué se reabrió, qué costó vueltas e intentos que no eran producto, qué tuvo que pedir una persona una y otra vez— y propone cambios al orquestador con su evidencia. No toca el orquestador ni el producto, solo escribe su evidencia. Úsala tras varias oleadas o tras un /audit-product.
disable-model-invocation: true
argument-hint: "[desde <commit o fecha>]"
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(ls *), Bash(wc *), Bash(grep *)
---

# /retro

`$ARGUMENTS` puede fijar desde cuándo mirar. Sin él, desde la última `/retro` —el commit más
reciente que empieza por `RETRO-`— o, si no hubo, desde el commit `init-build:`.

**Esto no mira el producto: mira el método con el que se construyó.** `/audit-product` busca lo
que está mal entre unidades; esto busca por qué el orquestador lo dejó pasar o lo encareció. Y
lo devuelve como propuestas de cambio, cada una con su evidencia, para que una persona elija.

**No edita el orquestador, ni `CLAUDE.md`, ni el blueprint**: si cada fallo dejara una regla,
las reglas acabarían contradiciéndose. Lo único que escribe es su evidencia.

Con menos de tres unidades firmadas en el periodo, dilo y para: no hay con qué ver un patrón.

**Lo primero, el commit en el que empiezas** —`git rev-parse --short HEAD`—: el periodo es
`<desde>..<ese commit>`, porque otra sesión puede commitear mientras lees.

---

## 1. Los números

Primero los números: salen del disco, no de un juicio, y dicen si lo último que se cambió en el
orquestador funcionó. Del periodo:

```
   firmadas               git log --grep ': firmada —'                       por unidad
   re-firmas              las unidades con más de un commit de firma, qué las reabrió y
                          cuánto se rehizo: sus líneas `reconstrucción:` —entera o acotada, y
                          cuáles tocaron código compartido (`con costura:`)—
   pruebas retiradas      lo que entró en history/, y por qué: una regla reescrita, un
                          rediseño, un «no» a una irreversible, una pasada de conjunto; y
                          si las mismas unidades caen en pasadas seguidas
   bloqueadas             git log --grep ': bloqueada —' y las líneas `bloqueada:` que dejó
                          una pasada de conjunto, con su razón, y cuántas se
                          retomaron: las líneas `retomada:`
   vueltas de arreglos    por unidad: 0, 1 o 2 —sus ficheros revisiones/cierre-*, sin contar
                          los `-apuntes`, que no son una vuelta—, y qué
                          revisor trajo cada bloqueo: las líneas `bloqueo:`
   bloqueos discutidos    cuántos, y cuántos dio `cierre` por desmentidos
   intentos               las líneas `intento:` por unidad, y cuántas llegaron a tres
                          contra el mismo fallo. Cuáles fueron de herramienta o entorno,
                          solo si lo dice su `causa:` o una trampa escrita; si no, «no medible»
   arreglos tras firmar   commits `<ID>: …` que no son firma, bloqueo, `abre` ni `contrato`,
                          y los de CI
   decisiones             en DECISIONS.md, por unidad y por apoyo —irreversibles,
                          juicio—; y las líneas `decisión:` de los result.txt
   contrato               qué corrigió cada `contrato: oleada` —o `<ID>: contrato` y
                          `contrato: <ID>`, el de una sola unidad—, y cuántos de sus hallazgos
                          volvieron a salir como bloqueo en esa oleada
   higiene                qué aplicó y qué revirtió cada commit `higiene:`
   oleadas                cuántas, de cuántas unidades, y cuántas murieron sin cerrarse
   lo que pesa            líneas de CLAUDE.md y caracteres de obra/stack.md —tope, 40.000—, al
                          principio y al final
   la persona             correcciones, peticiones repetidas, interrupciones y
                          compactaciones — sale del paso 2
```

Cada número, con la orden que lo dio. Uno que no se puede sacar sin clasificar a mano es «no
medible», con su porqué: no se estima. Y si hay una `/retro` anterior, ponlo al lado de los
suyos —están en su `evidence/RETRO-*/result.txt`—.

## 2. Lo que pasó, con su evidencia

Las fuentes, de más a menos fiable:

- **git**: los mensajes de commit son señal —`${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md` §4—;
- **`evidence/*/result.txt` y `evidence/*/revisiones/`, y lo mismo bajo `history/*/*/`** —las
  revisiones de una unidad que se reabrió se archivaron con ella, y son las que enseñan qué se
  dejó pasar—: los intentos con su causa, lo que trajo cada revisor, lo que dijo `cierre`, lo
  pendiente, por qué se retiró una prueba;
- **`evidence/AUDIT-*`, `evidence/HIGIENE-*`, `evidence/BLUEPRINT-*`**: lo que encontró cada
  pasada; y **`evidence/OLEADA-*/`**, de cada oleada: lo que devolvió su contrato
  (`contrato.md`), su higiene (`higiene/`) y su resumen, con lo que contestó la persona
  (`resumen.md`);
- **la carpeta de este proyecto en Claude Code**, bajo el `projects/` de cada carpeta de
  configuración de esta máquina: `~/.claude`, la de `CLAUDE_CONFIG_DIR` y las demás `~/.claude-*`
  —`find ~ -maxdepth 1 -type d -name '.claude*'`—, porque quien trabaja con varias cuentas tiene las
  sesiones repartidas. Di cuáles miraste. Su nombre es la ruta del repo con cada carácter que no es
  letra ni número cambiado por `-`; ese formato no está documentado, y si no casa, es la que guarda
  la `memory/` de este proyecto:
  - **`memory/`**, sobre todo las correcciones de la persona;
  - **las sesiones, los `.jsonl`**. Son grandes: **no los leas enteros**. Saca lo que escribió la
    persona en el periodo: las líneas `"type":"user"` que no son resumen de compactación
    (`isCompactSummary`), ni de un subagente (`isSidechain`), ni avisos (`isMeta`), descartando las
    que solo traen el resultado de una herramienta (`tool_result`) —son casi todas— y lo que empieza
    por `<system-reminder>`, `<task-notification>` o `<local-command`. Lo que trae `<command-args>`
    se queda: lo que alguien pega detrás de una orden una y otra vez es una petición repetida. Y
    aparte, sus respuestas a las preguntas, que llegan como resultado de la herramienta de
    preguntar. Dentro: correcciones, peticiones repetidas, interrupciones (`[Request interrupted`).
    Di qué fechas cubren: las sesiones viejas se borran solas —`cleanupPeriodDays`, en los ajustes
    de usuario, lo alarga—, y pueden faltar semanas;
  - **cuántas veces se compactó cada sesión** —`isCompactSummary`; el formato es interno, y si
    sale cero en todas, míralo antes de creerlo—, y si después se retomó bien: tras cada
    compactación, ¿lo siguiente fue releer `AHORA.md` y volver a invocar la skill, o se siguió
    de memoria? Es la medida de si el cursor hace su trabajo;
  - **qué se leyó en el paso de leer de cada unidad**: cuántos ficheros y de qué zona —es la
    medida de si las tres zonas ahorran lo que prometen—; y qué ficheros de instrucciones se
    cargaron: una regla de `.claude/rules/` que no aparece en ninguna sesión no la ha leído
    nadie, por bien escrita que esté.

Si lo de las sesiones no cabe en una lectura, es lo único que compensa repartir: un agente que
las lea y devuelva citas cortas con su fecha. Lo demás son búsquedas, y las haces tú.

**Y lee enteras las revisiones de `review-unit`** del periodo, las de `evidence/*/revisiones/` y las
de `history/*/*/revisiones/`, con lo que haya en sus `antes-<n>/`: es el juez, y no se afina con
ejemplos sino mirando qué dejó pasar y qué subió a bloqueo sin serlo.

**Un patrón es lo que pasa dos veces o más**: en unidades u oleadas distintas; y lo que dice
la persona, en sesiones o días distintos. Una vez es ruido. Y no es un defecto del producto: es
el sitio del método que lo dejó pasar o lo encareció. Por cada uno:

```
   qué pasó       una frase
   evidencia      commits, fichero:línea, citas con su fecha
   dónde          qué skill, qué paso, qué agente
   ¿ya lo cubre?  búscalo en el plugin —${CLAUDE_PLUGIN_ROOT}/skills, /agents, /apoyo y
                  /templates— y en lo que el molde dejó en este producto: CLAUDE.md y
                  .claude/rules/. Si lo cubre y no se cumplió, la pregunta es por qué. Si
                  vive solo en la copia de este producto, dilo: un cambio en el molde no
                  llega a un producto ya arrancado
   coste          cuántas reaperturas, vueltas, intentos o mensajes de la persona
```

Ordenados por coste. Y **lo que funcionó**, una línea por cosa: es lo que impide que una
propuesta lo rompa.

## 3. Las propuestas

Por cada patrón que lo merezca, **el cambio mínimo que lo habría evitado**, en un solo sitio y
diciendo qué sustituye. Uno que costó poco puede quedarse sin propuesta: dilo así. Cinco varas,
en orden:

- **El filtro**: ¿reduce fallos al crear el producto, u obliga a llevar contabilidad? Una
  propuesta que añade un registro, un contador o una puerta no pasa.
- **¿Se cierra quitando?** Una regla que no se disparó nunca, dos que se contradicen, un paso
  que nadie cumplió: quitar vale tanto como añadir. Cada pieza del orquestador supone algo que
  el modelo no hace solo; la que ya no hace falta, sobra.
- **¿Se cierra con algo que corre?** Una orden de `obra/stack.md`, un campo que una búsqueda
  encuentra: eso gana a una frase, que el modelo puede saltarse. Nunca un guion que bloquee.
- **Si es prosa, donde la lee quien la necesita**: en el paso de la skill donde muerde —o, si
  tiene que sobrevivir a una compactación, al principio del `SKILL.md`—, no en un fichero que se
  lee «cuando hace falta».
- **Si ya estaba escrito y no se cumplió**, la propuesta no es escribirlo otra vez: es la
  razón —estaba lejos de donde muerde, chocaba con otra regla, no lo comprobaba nada, no se
  cargaba— y lo que la quita.

## 4. Escribir y parar

- **`evidence/RETRO-<AAAA-MM-DD>-<commit>/result.txt`**, con el commit del principio: su
  primera línea, la `alcance:` de `estado.md` §2 —lo que mira es el periodo, `<desde>..<ese
  commit>`—; después, qué fechas cubren las sesiones, los números con sus órdenes, los patrones
  y las propuestas. Es lo que leerá la siguiente `/retro`.
- **Un commit**, solo con esa carpeta, con un mensaje que empiece por su nombre,
  `RETRO-<AAAA-MM-DD>-<commit>`.
- **Enséñale a la persona los números** —al lado de los de la vez anterior— **y las
  propuestas, y para.** Elige ella.

Aplicar una propuesta no es de esta skill: la aplica el autor del plugin —su licencia no deja a
nadie más cambiarlo; quien lo usa se la manda—, en el repo del plugin, no en este producto,
un cambio por commit, revisado por alguien que no lo escribió y recorrido sobre un producto de
prueba antes de darlo por bueno. En un orquestador de prosa cada regla vive en varios sitios, y
las costuras que deja un cambio no las ve quien lo escribe.
