# Los criterios de una unidad

> Cuándo y cómo se escriben «Criterios» y «Cómo se comprueba» de una unidad: la marca que los
> deja para su oleada, de qué se derivan, cómo se numeran, el contrato que los escribe —el de
> una oleada (`/build-loop` §2) o el que hace una unidad en su `/build-unit` (paso 1)— y cómo
> se retoma. Es el único sitio donde se dice; los demás ficheros apuntan aquí.

**Índice:** 1 la marca · 2 de qué se derivan, con los bordes · 3 los números no se reutilizan · 4 el contrato de
una oleada, y cómo se retoma · 5 el de una sola unidad.

Un criterio es el detalle comprobable de lo que la unidad ya declara. Escrito al cortar el
plan, llega antes de saber lo bastante —sin diseño, sin las vecinas que se construyen a la
vez— y se construye contra un texto que nadie volvió a mirar. Por eso `/blueprint` escribe toda
la información de producto de cada unidad, y sus criterios los deriva de ella el contrato de la
oleada que la va a construir, con el frente entero y el diseño delante.

---

## 1. La marca

La línea `«lo rellena el contrato de su oleada»`, sola, justo debajo de los títulos «Criterios»
y «Cómo se comprueba». La trae el molde, y se queda en toda unidad que escriben `/blueprint`,
`/new-unit` o `/audit-product`, y en la fundación que abre `/build-unit` desde el molde
(`bloquear.md`), donde va sola: nadie le dictó criterios. Qué unidades faltan es una búsqueda:
`Grep -l` de esa línea en `blueprint/unidades/`.

Debajo de la marca va solo lo que dijo una persona, porque es intención suya y no se deja para
después: los criterios que trae el original —o la petición de `/new-unit`—, ya numerados y cada
uno con su línea (`ORIGINAL.md:<n>`, o el `DEC-nnn` de la petición); y en «Cómo se comprueba»,
lo que ella pide comprobar, con su línea. Ningún ejemplo del molde. Una regla dicha en prosa —«no más
de dos a la vez»— es un `BR-*`, no un criterio: criterio es lo que ella escribió como comprobación.

Mientras está la marca, `/audit-blueprint`, `/init-build` y `/design-ref` no echan de menos lo
que falta debajo: juzgan lo declarado, y los criterios que ya haya, como cualquier criterio.

## 2. De qué se derivan

De toda afirmación observable del fichero de la unidad, cada una con un criterio al menos: lo
afirmado sin criterio no tiene test ni prueba en vivo, y se firma sin existir.

- «Al terminar»: lo que queda guardado, lo que responde, lo que deja en el registro, el aviso y
  el destino;
- «Lo que valida al entrar»: cada regla, también su rechazo; y repetir la acción, si dice que
  es seguro;
- cada variante de «Cómo ocurre»;
- cada `ERR-n`, provocado por su condición; cada transición prohibida y cada fallo de
  integración que cita;
- cada permiso que cita, y su negación con la segunda identidad;
- cada lado de cada `BR-*` que hace cierto: el caso que vale, y el que no se permite, rechazado;
- cada estado de `ui_states`, y cada acción que se deshabilita;
- cada número que se le asignó en «Mide»;
- lo que cita de `compartido/` sin copiarlo: cada regla de motor —`R-n`, `T-n`— con su
  precedencia, su resultado por defecto y sus casos de borde, y el `ejemplo_resuelto`, o el
  `umbral` y la `alternativa`, del motor; cada garantía, reintento, frescura y volumen del flujo
  que trae; cada fila de un `BLQ-*` —la salida que rechaza el código, el
  fallo que caza quien revisa, las vueltas agotadas, `salida_sin_resultado`, `a_la_vez`,
  `si_cambia_el_encargo`, su `umbral` y su `no_puede_fallar` y, si lo tiene él o el principal,
  `hacia_fuera`: sin el sí, y cortado a mitad—, cada `FI-n`
  que escribe, con su forma y su dueño, y cada `AGE-n` que hace cierto; las `guardas` del arnés por el que corre; los filtros, el orden y la paginación de
  la vista que pinta;
- en una `ui`, lo que dibuja su `design_ref`: sus estados, sus controles obligatorios y sus
  textos. Un texto que también fija el blueprint —el de una regla, un `ERR-n`, los «Textos» de
  la unidad— se toma del blueprint. Si la maqueta dibuja otro, corrige en ella ese literal y nada
  más, en el commit del contrato que lo vea. Deja su rastro (`decidir.md` §5), con la unidad en
  su `written_to`. Un texto fijado es producto, no diseño (`/design-ref` §5): la maqueta que lo
  contradice engaña a quien la abra después.

**Y los bordes de cada acción**, que el fichero no escribe y es por donde se escapan los fallos.
Por cada acción de la unidad —la de su actor, o la que lanza un horario o un evento— y cada dato
que enseña o cuenta, recorre estas clases; cada una dice cuándo le toca. Donde le toca, un
criterio que diga qué pasa y qué se ve; donde no, nada, ni criterio ni «no aplica».

```
   dos veces        si manda una petición o lanza un trabajo: repetida, o lanzada otra vez
                    antes de que vuelva la anterior, cuántas veces ocurre y qué se ve
   sin respuesta    si manda una petición: hecha, y la respuesta no llega, llega tarde o
                    rota, qué se ve; y que reintentar manda lo que se ve ahora, validado
   en otro sitio    si enseña un dato que otra sesión puede cambiar: qué se ve cuando
                    cambia; y, si es de una identidad, nada suyo tras cambiar a otra
   volver           si su pantalla guarda algo escrito o un estado que volver puede perder
                    o reenviar: atrás, adelante, recargar, volver de segundo plano
   la dirección     si tiene ruta o enlace: escritos de otra forma —mayúsculas, la barra
                    final, la raíz—
   en el límite     si enseña un número o un texto: vacío, o un negativo que redondea a cero
   la hora          si enseña una edad, un plazo o «hoy»: desde qué instante cuenta —no
                    desde que se pinta—, y qué pasa al cambiar el día en su zona
   el recuento      si cuenta o resume: lo hecho, no lo previsto, también si algo falla a
                    mitad
```

Lo que hace el servicio con dos a la vez o con un cliente atrasado ya lo dice el «A la vez y a
destiempo» de su `DOM-*`, y la batería lo provoca: aquí va lo que hace la acción de esta unidad.
No es el «por si acaso» de la regla 1 de `bateria.md`: una clase entra solo si le toca, y al
escribirla queda declarada. Un criterio puede cubrir la misma clase en varias acciones. El borde
que resuelve una pieza compartida —el cliente de la API, el enrutado, el marco— es de la unidad
que la construye o, si ya se firmó sin él, de la primera que lo necesita, una vez; si una
firmada ya lo cubre para todas —con `(borde: …)` o, anterior a esta lista, con un criterio que
lo dice para todas—, cuenta, y las demás no lo copian: escriben solo lo que añade su acción. En
una reconstrucción —tiene `history/<ID>/`—, solo las acciones de los criterios que re-derivas o
añades: lo demás ya se firmó así. Cada criterio de borde lleva `(borde: <clase>)` en su origen
y, si lo que se ve o se dice en él sale de una regla con ID —un `ERR-n`, un `ARM-n`—, también
ese ID detrás, `(borde: dos veces, ERR-3)`, para que un cambio de esa regla lo alcance (§3). Lo
demás sale del catálogo de textos, si lo hay, o de «Patrones»; si pide una elección de producto
nueva —un texto o un comportamiento que ninguna regla dice—, es una decisión, como cualquier
intención (abajo). Lo prueba su test; a la prueba en vivo va solo el que su test no provoca de
punta a punta (`prueba-en-vivo.md` §4).

Cada uno con las formas del molde —«Cuando…», «Si…», «Mientras…», «Donde…»—, que pase el test de
la frase (`blueprint/README.md`), sin palabras-señal ni cifras sin origen, y acabado en su
origen entre paréntesis: el ID de la regla de la que sale —`(ERR-2)`, `(DOM-pedido/TP-1)`,
`(PERM-3)`, `(BR-4)`—, o, lo que no tiene ID, una de estas formas fijas: `(Al terminar)`,
`(Lo que valida)`, `(Cómo ocurre)` para una variante, `(ui_states)`, `(Mide)`, `(design_ref)`,
`(borde: <clase>)` en un criterio de borde, con el ID de su regla detrás si lo tiene; y lo de
`compartido/` sin ID propio, su fichero y su campo: `(ENG-<motor>/umbral)`,
`(PIPE-<flujo>/reintentos)`, `(BLQ-<bloque>/vueltas)`; un fichero, `(EST-<obra>/FI-2)`. Por esa cita se sabe qué criterios toca un cambio de regla o de
diseño (§3), y quien revisa ve de dónde viene cada uno. Lo que promete de una respuesta o de un
formato es como lo fija «Patrones» de `obra/stack.md`, con lo que esa línea pide.

Lo que no se puede escribir como hecho es intención: se decide con `decidir.md` y se escribe en
el fichero. Si la decides con `juicio:`, va además a `DECISIONS.md` con `unidad: <ID>`, aunque
no la herede nadie: es intención que nadie escribió y que se va a construir, y esa entrada es lo
que el resumen enseña aparte y lo que `review-unit` comprueba. Una que escribas `derivada:`,
antes de commitearla: ¿la línea que cita la escribió una persona —`decidir.md` §1— y prohíbe
toda la alternativa? Si no, es `inclinada:` con una línea que ese §1 deje citar, o `juicio:`.

Si al escribirlos la unidad resulta tener dos objetivos de un actor (`cortar.md`), no los
escribas: sale del frente y del `frente` del cursor —con las que dependen de ella dentro del
frente (`estado.md` §3)—, cada una con su porqué al `fuera:` del cursor, de donde la nombra el
resumen. Partirla es de la persona: edita el blueprint a mano y `/reslice`. `/new-unit` no
parte una unidad que ya existe. Si con eso el `frente` se queda vacío, entra la siguiente
candidata de `estado.md` §3 que no dependa de ella, y su contrato va ahora: sin esto, con
`tope: 1`, cada oleada volvería a sacar la misma y no construiría nada. Si no queda ninguna, el
contrato acaba ahí: al paso 4 de `/build-loop`, y el resumen lo dice.

«Cómo se comprueba», desde el molde: en `tests`, los nombres de orden de `obra/stack.md` de las
capas que tiene; en `semilla`, los escenarios que piden sus criterios, de su `DOM-*` o de «Lo
propio»; los campos «la fija /build-unit», en hueco; la `evidencia` de sus plataformas. Ninguna
orden inventada.

## 3. Los números no se reutilizan

Los tests y la evidencia citan cada criterio por su número: un número reutilizado haría que un
test en verde probara otra cosa.

- Uno nuevo va al final, aunque toque a uno del medio.
- Uno que cambia conserva su número.
- Uno que se quita se queda como `- **AC4:** anulado — <por qué, o el DEC-nnn>`. Su test se va
  con él cuando la unidad se reconstruye.
- Lo que `/build-unit` dejó en «Cómo se comprueba» —los huecos que fijó, sus `ordenes_propias`—
  no se toca: es lo que se aprendió construyéndola.

**Cuándo se re-derivan.** Una unidad del frente sin la marca —reabierta (tiene `history/<ID>/`),
bloqueada que vuelve, o sin empezar que ya pasó por un contrato— conserva sus criterios, salvo
los que cita una regla que cambió después de su último contrato:

```
   su último contrato   git log -1 --format=%h -E \
                          --grep='^(contrato: (criterios )?<ID>|<ID>: contrato)$'
                        Sin ninguno —sus criterios los trajo una persona—, desde el principio.
                        De una unidad del frente de una oleada abierta, el `contrato: oleada`
                        de esa oleada si es posterior: lo de antes ya lo miró ese contrato
   las entradas         las que salen de «lo que la nombra» (decidir.md §6): su ID en un
                        `reopens:`, o una regla que cita
   posteriores          git log --format=%h -S 'id: <DEC-ID>' <su último contrato>..HEAD \
                          -- blueprint/DECISIONS.md
                        devuelve un commit. En una de /reslice cuenta el del cambio que ella
                        nombra, no el suyo: git rev-list --count \
                          <su último contrato>..<ese commit>   no da 0
   que cambiaron una    la entrada nombra una regla que la unidad cita, en su `written_to` o
   regla suya           en su cuerpo: las de /reslice y /audit-product la llevan en el cuerpo
```

Con una entrada así, se re-derivan los criterios que llevan esa regla entre paréntesis, con este
mismo apartado, y lo que la regla nueva pida va al final. Una entrada de `/design-ref`
posterior que la nombra en su `lote:` o en su `reopens:` re-deriva igual los que citan
`(design_ref)`. Un fallo encontrado después —también un hallazgo de `/audit-product` que cita
una regla que el código incumple— no cambia ninguna regla: no re-deriva nada. Y el commit de
contrato que la re-deriva deja esas entradas detrás: si ya hay uno posterior a la entrada, no
se re-deriva otra vez.

---

## 4. El contrato de una oleada

Lo corre `/build-loop` en su paso 2, con `fase: contrato` en el cursor. Tres pasos, y sus
commits dicen dónde se cortó.

**1. Los criterios, una unidad cada vez.** Las del frente que llevan la marca y las que piden
re-derivar (§3), en el orden del frente. Lee una vez, enteros, `PRODUCT.md`, `comun/`,
`blueprint/README.md` —el test de la frase—, «Patrones» de `obra/stack.md` —y, de las zonas que
toca cada unidad, su fichero de `obra/patrones/`— y el molde
`${CLAUDE_PLUGIN_ROOT}/templates/blueprint/unidades/unidad.md`; y por cada unidad, su fichero,
sus `uses`, lo que apunte su `design_ref`, los `JOUR-*` que la nombran en `pantallas:` y lo que
la toca de `DECISIONS.md`, con las búsquedas de `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` §6.
Para los bordes, una vez, `Grep` de `borde:` y de `ARM-` en `blueprint/unidades/`: qué unidad
cubre ya uno para todas (§2).
Escribe sus criterios y su «Cómo se comprueba» y repásalos contra la lista del §2, línea a
línea: lo que falte se escribe ahora. Solo entonces quita la marca de las dos secciones, y
commit `contrato: criterios <ID>` con su fichero, el literal de su maqueta que corregiste (§2)
y las entradas de `DECISIONS.md` que escribiste para ella, ruta a ruta; de un fichero con
cambios de otro, solo tus trozos
(`${CLAUDE_PLUGIN_ROOT}/apoyo/commit-a-trozos.md`).

**2. El agente lee el frente.** Lanza `anystack:contrato` con los ID del frente, los literales
de maqueta que corregiste (§2) y, de cada una con `history/<ID>/`, los criterios que
re-derivaste o añadiste: su punto 8 solo mira sus acciones. Devuelve hallazgos y no escribe
nada. En cuanto vuelva, su respuesta tal cual a
`evidence/OLEADA-<fecha>-<desde>/contrato.md`, antes de tocar nada.

Con más de cinco unidades en el frente, una sola lectura de todas no cabe en una cabeza: tandas
de cinco como mucho, agrupadas por los `uses` y los `JOUR-*` que comparten —lo que dos unidades
pueden decir distinto de lo mismo va en la misma tanda—, y cada una, si cabe, con la del frente
que lleva en su `after`, que deja hecho lo que ella da por hecho; un `contrato` por tanda con
sus ID —y sus literales de maqueta corregidos y los criterios de sus reconstrucciones, como
arriba—, y otro con todos los ID y la orden «pasada cruzada», que mira entre tandas sobre el
mapa. Todos en un mismo mensaje; cada respuesta, según vuelve, a `contrato.md`, bajo
`## tanda <n>: <IDs>` o `## pasada cruzada`.

**3. Las correcciones.** Con su lista, decides tú y corriges los ficheros, con
`${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md`. Comprueba cada puntero antes de usarlo: el agente
también se equivoca.

```
   un hecho —un puntero roto, un ID que falta,    se arregla en su fichero, ahora, y deja su
   dos nombres para lo mismo—                     rastro en DECISIONS.md: decidir.md §5

   una intención —un criterio que no nombra       se decide con la escala de decidir.md y se
   ningún hecho, un error declarado que nadie     escribe en su fichero; si la hereda otra
   provoca, un caso que falta—                    unidad, es irreversible o es un juicio,
                                                  también en DECISIONS.md (decidir.md §4)

   algo que no se sostiene al comprobarlo         se descarta
```

Lo que escribas en `DECISIONS.md` lleva `trigger: contrato de oleada`; cada `derivada:`, antes
del commit, con la pregunta del §2.

- Lo que una persona escribió o aprobó no se reescribe para que encaje: se rellena lo que falta
  y se arregla lo roto. Si dos cosas suyas chocan, decide diciéndolo —`juicio:`, con su
  `trip_wire`— y llévalo al resumen.
- La batería no crece aquí: el contrato escribe reglas en su fichero, y la batería las provoca
  porque ya están declaradas.
- Si una corrección cambia una regla que citan criterios de otra unidad del frente, re-deriva
  ésos ahora (§3): después de este commit, su `/build-unit` mide desde él.
- El contrato rellena y arregla las unidades del frente. Si cerrar un hallazgo pide cambiar una
  regla que ya cita una unidad firmada, decídelo igual, con su `reopens:`, y saca del frente
  —y del `frente` del cursor— las que tienen a esa firmada en su `after`, con las que dependen
  de ellas (`estado.md` §3): se quedarían sin base cuando se le retire la prueba. Cada una, con
  su porqué, al `fuera:` del cursor: el resumen lo lee de ahí.

Commit `contrato: oleada <fecha>` con lo tocado en `blueprint/` —y el literal de una maqueta,
§2— y la carpeta de la oleada, ruta a ruta; de un fichero con cambios de otro, solo tus trozos.

### Al retomar con `fase: contrato`

De arriba abajo; vale la primera fila que case:

```
   `contrato: oleada` está en `desde`..HEAD     hecho: al paso 3 de /build-loop
   contrato.md existe                           el agente ya volvió: no lo relances —con
                                                tandas, solo las que no tienen su apartado—.
                                                Lo sin commitear en blueprint/, o en una
                                                maqueta (§2), son tus correcciones a
                                                medias: sigue la lista
   el `frente` del cursor está vacío            entra la siguiente candidata (§2); si no queda
                                                ninguna, al paso 4 de /build-loop
   alguna del frente lleva la marca, pide       falta el paso 1: sigue por ella. Si su
   re-derivar sin su `contrato: criterios       fichero o su maqueta tienen cambios sin
   <ID>` en `desde`..HEAD, o su fichero o su    commitear, son tus criterios a medias —quizá
   maqueta (§2) tienen cambios sin commitear    ya sin la marca—: complétalos, y van en su
                                                commit
   ninguna                                      el agente nunca se lanzó: lánzalo
```

## 5. El contrato de una sola unidad

`/build-unit` lanzada a mano sobre una unidad que lleva la marca, o que pide re-derivar (§3), no
tiene sus criterios al día, y no la cubre el contrato de ninguna oleada. Tampoco, en una
oleada, la del frente que pide re-derivar: una regla que cita cambió después del contrato de la
oleada —casi siempre, la reescribió una unidad de antes en el frente—. Lo hace ella, antes de
lo que en su paso 1 mira criterios, con `fase: leer` y `paso: contrato` en el cursor. Antes de
escribir nada más, una línea `contrato: <AAAA-MM-DD>` en `evidence/<ID>/result.txt` —detrás de su
`reconstrucción:`, si la lleva—: con ella la unidad ya está a medias, y si la sesión se corta,
`/build-loop` §1 la retoma en vez de commitear sus criterios como «encontrado sin commitear».

1. Sus criterios, como en el §4.1, sin commit propio. Si resulta tener dos objetivos (§2), no
   los escribas: quita la línea `contrato:` —o la carpeta, si la abriste para ella—, suelta el
   cursor, para sin bloquearla y di que partirla es de la persona.
2. `anystack:contrato` con su ID —si tiene `history/<ID>/`, también los criterios que
   re-derivaste o añadiste; si corregiste un literal de su maqueta (§2), también ése—; su
   respuesta, tal cual, a `evidence/<ID>/revisiones/contrato.md`.
3. Las correcciones, como en el §4.3, con `trigger: /build-unit <ID>`. Y un solo commit:

```
   solo tocó su fichero, sus entradas de    `<ID>: contrato`, con eso y evidence/<ID>/
   DECISIONS.md y, si acaso, un literal
   de su maqueta (§2)

   tocó algo fuera de su fichero: una       `contrato: <ID>`, con eso mismo y las reglas
   regla de compartido/, comun/,            tocadas; y `/reslice` ahora, con la herramienta
   PRODUCT.md u otra unidad                 Skill: ese commit enciende la señal. Su evidencia
                                            va en él, así que /reslice no se la retira; las
                                            demás que citan la regla, sí
```

Al retomar con `paso: contrato`: si `revisiones/contrato.md` existe y está sin commitear, sigue las
correcciones —commiteado, es la respuesta de un contrato anterior—; si
no, el paso 1 —lo ya escrito se repasa contra el §2, no se reescribe— y el agente. Después, el
paso 1 de `/build-unit`, donde lo dejaste.
