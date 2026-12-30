---
name: design-ref
description: Diseña o rediseña pantallas — propone el diseño, lo hace aprobar a una persona pantalla a pantalla, lo materializa en design/screens/, lo cablea como design_ref y retira la prueba de lo que cambió. Úsala antes de construir pantallas, cuando algo del producto hecho no gusta, y para la pasada de cierre de un rediseño.
disable-model-invocation: true
argument-hint: "[qué quieres rediseñar, o los IDs]"
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(mkdir *), Bash(grep *)
---

# /design-ref

`$ARGUMENTS` es lo que se quiere diseñar o rediseñar: una frase, unos IDs, o nada.

**El contrato visual es de la persona, y esta skill, su dueña.** `design_ref` dice contra
qué se juzga una pantalla: `/build-unit` lo abre al escribirla y `review-unit` compara las
capturas con él. Cambiarlo a mano deja evidencia que probaba otro diseño, y nadie se entera.

Vale igual al empezar el producto —no habrá nada que retirar— que con todo construido.

```
    0 /new-unit     el camino corto
    1 Mirar         ¿hay un rediseño abierto?, ¿qué contrato hay de verdad?
    2 Preguntar     antes de diseñar nada
    3 Alcance       se calcula, con su precio, y lo confirma la persona
    4 Pedir         el diseño, una vez, con todo el lote
    5 Aprobar       pantalla a pantalla: la persona
    6 Materializar  una maqueta por pantalla en design/screens/, y releer
    7 Anotar        DECISIONS.md, commit design-ref: y /reslice
    8 Parar         no se construye nada aquí
    9 Cierre        otra llamada, cuando todo el lote esté firmado otra vez
```

**Dos cosas que no se saltan, aunque el contexto se compacte:** antes de escribir encima de una maqueta,
se archiva la que había (paso 6); y tras el commit va `anystack:reslice`, en el momento (paso 7).

Abre con `Read` cuando toque: `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md` en el paso 1 —qué está
firmado, el candado y el rediseño abierto—, y en el paso 9, con su `cierre.md`,
`${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md` y
`${CLAUDE_PLUGIN_ROOT}/skills/build-unit/retirar-prueba.md`.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

**Escribe según avanzas**: esta skill no tiene cursor, y el contexto se compacta. Al empezar el paso
2 abre `evidence/DESIGN-<AAAA-MM-DD>-<commit>/result.txt` —el nombre y su primera línea `alcance:`,
como dice `estado.md` §2— y ve dejando ahí lo contestado, el lote, el encargo y cada pantalla en
cuanto se aprueba, con la ruta de su propuesta. Nunca en `AHORA.md`: es el cursor de la obra. Si al
empezar ya hay una carpeta así sin commitear, es una pasada que no llegó a su commit: dilo y
pregunta si la está escribiendo otra sesión —también en modo autónomo: solo lo sabe quien te lanza—.
Si no, y con el candado del paso 1 mirado otra vez, termínala antes que nada, traiga lo que traiga
`$ARGUMENTS`, por donde iba y sin volver a
preguntar lo contestado ni a pedir lo aprobado; si `$ARGUMENTS` pide otras pantallas, es otra
llamada. Si la persona ya no la quiere, ciérrala sin diseño (paso 5).

**Con cinco pantallas o más en el lote, reparte la lectura**, que entera te ahoga el contexto
antes de aprobar: antes de proponer, un lector `Explore` por pantalla y otro que barra
`DECISIONS.md` y `comun/armazon.md` buscando lo que un rediseño desharía; y en la relectura «por
pantalla» del paso 6. Cada hallazgo vuelve con su `fichero:línea`, que compruebas antes de
usarlo; los lectores solo leen: no aprueban, no deciden ni escriben. Con menos de cinco,
léelas tú.

---

## 0. Si la sigue `/new-unit`

Te pasa unidades recién escritas: las `ui` nuevas, y la que recibe un trozo visible. No es un
rediseño —nada de lo que estaba cambia de piel—: se busca que lo nuevo encaje en el diseño que
hay, no que invente su versión de la cabecera, de la tarjeta y del estado vacío.

```
   paso 1     las cuatro búsquedas, sí: son el diseño en el que tiene que caber. La puerta
              del rediseño abierto no aplica; si hay uno abierto, se diseña contra su
              contrato aprobado. El candado tampoco: la unidad en curso y la oleada abierta
              ya las miró /new-unit, y aquí no se para por ellas
   paso 2     no se pregunta. El encargo es la petición que /new-unit dejó en DECISIONS.md,
              y lo que no puede cambiar —comun/armazon.md y las decisiones que hay— va al
              diseño como límite
   paso 3     sin precios: nada pierde su prueba, salvo lo que /new-unit ya reabrió. Si la
              entrada es un control en una pantalla ya hecha y su maqueta tiene que
              enseñarlo, esa pantalla entra con su precio: dilo, y decide la persona
   4 · 5 · 6  como siempre, con las maquetas de las hermanas y del armazón delante: mandan ellas
   paso 7     el design_ref va a la cabecera de la unidad nueva. Una entrada en DECISIONS.md
              con lo aprobado y `trigger: /new-unit <ID>`; su `reopens:`, solo las pantallas
              ya hechas cuya maqueta cambió y /new-unit no reabrió. Sin `lote:` ni cierre,
              y ni commit —tampoco el del paso 6— ni /reslice: los hace /new-unit, en uno solo.
              Tampoco abras carpeta en evidence/: lo aprobado va a esa entrada
```

Si la persona no aprueba ninguna propuesta, el `design_ref` se queda vacío **y se escribe**, en
esa entrada, `sin_design_ref: [<ID>]`: es lo único que deja a esa pantalla entrar en una oleada.
Sin ese campo se la tomaría por una que aún no pasó por aquí, y esperaría para siempre.

Después, vuelve a «El commit» del paso 6 de `/new-unit`.

## 1. Mirar

**¿Hay rediseños abiertos?** Cómo se reconocen, y que cada uno se mide por su `lote:`, lo dice
`estado.md` §5. Puede haber más de uno: cada cual tiene su entrada, su lote y su cierre, y uno
a medias no impide empezar otro. De arriba abajo; vale la primera fila que case:

```
   alguno tiene todo su lote        toca su paso 9. Si $ARGUMENTS nombra pantallas,
   firmado después de su decisión,  ciérralo primero, y para: ésas son otra llamada
   y no su entrada de cierre
   $ARGUMENTS dice qué diseñar, o   empieza uno nuevo con eso, y di qué les falta a los que
   hay `ui` sin firmar ni           sigan abiertos. Si una pantalla es también de un lote
   design_ref que nadie dejó así    abierto, su contrato pasa a ser el nuevo, y aquel lote la
   en `sin_design_ref:`             espera firmada otra vez
   nada de eso, y hay uno abierto   di qué unidades de su lote faltan por firmar, y para
   nada de eso, y no hay ninguno    empieza uno nuevo
```

**El candado.** Si `AHORA.md` existe —una unidad en curso o una oleada abierta—, espera:
escribir el `design_ref` que alguien está leyendo le cambia el contrato a mitad de trabajo.

**Qué contrato hay de verdad.** Cuatro búsquedas, que deciden el tamaño de todo lo demás:

```
   1. ¿a dónde apunta cada design_ref?      Grep de ^design_ref: en blueprint/unidades/
   2. ¿qué hay en design/ que nadie cite?   lo huérfano es un pasivo: parece autoridad y
                                            no obliga a nada
   3. ¿contrata algo comparable?            maqueta, imagen o prosa valen. Lo que no vale
                                            es que no contrate estructura, estados ni
                                            controles obligatorios
   4. ¿dibuja los estados?                  cuántos ui_states declara el lote, y cuántos
                                            dibuja su contrato
```

**La diferencia del punto 4 es el número que importa**: son los estados que hoy se inventa cada
pantalla por su cuenta. Dilo antes de preguntar nada.

Si hay pantallas construidas, ábrelas en el runtime, no en la maqueta: lo que la app hace
contra lo que la maqueta promete es la mitad del diagnóstico. Si son web y está
`impeccable`, pásales su detector por ancho, como dice
`${CLAUDE_PLUGIN_ROOT}/skills/build-unit/prueba-en-vivo.md` §3. Lo que marque va al paso 2 como
diagnóstico, nunca como propuesta. Y detén el que arrancaste.

## 2. Preguntar, antes de nada

Aquí sí se pregunta la intención: qué le disgusta a una persona de usar su producto no está escrito
en ninguna parte, y adivinarlo son pantallas reconstruidas sin motivo. **De una en una, con su
explicación en el chat antes, y lo que es intención, nunca con una opción recomendada**:
recomendarla es inventarla. Elegir herramienta (paso 4) no es intención, y ahí sí va tu
recomendación. En modo autónomo —el de por defecto: todo repo cuyo `obra/stack.md` no diga
`Modo: con pausas`; `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` §8, ábrelo con `Read`— no se pregunta
nada de este paso, ni se confirma el alcance en el 3, ni se aprueba en el 5: contestas desde lo
escrito y la referencia que encuentres, eliges la propuesta que recomendarías por pantalla con la
misma vara del 5, y todo va como elegido por la obra, nunca como aprobado: las entradas de este paso
y la del 7 conservan su `trigger` y llevan `decided_by: "juicio: modo autónomo — …"`, no el nombre
de nadie. Y el lote, en este modo, es solo lo que nombra `$ARGUMENTS`; si no nombra nada, las `ui`
sin firmar y sin `design_ref` que nadie dejó así en `sin_design_ref:`: una pantalla firmada que nadie nombró no
se reabre por una intención que escribiste tú.

- **¿Qué quieres arreglar?** No «hazlo bonito»: qué falla hoy —se pierde el usuario, no se ve
  la acción principal, hay tres formas de hacer lo mismo—.
- **¿Qué no puede cambiar?** No en abierto: lleva candidatos. Barre antes `DECISIONS.md` y
  `comun/armazon.md` buscando lo que un rediseño desharía sin enterarse —«una cuenta limitada
  no ve la barra, ni en gris»—, y que los confirme. Lo que añada encima es lo que solo ella
  sabe: un control que parece decorativo y es un requisito legal, un orden ya aprendido.
- **¿Hay una identidad que respetar, y contra qué nivel se mide?** La referencia de oficio ni
  se pregunta en abierto ni se sortea: búscala. Productos reales para el mismo tipo de usuario
  y de tarea que tengan un reconocimiento que se pueda citar —un premio de diseño (Apple Design
  Awards, Red Dot, iF, Webby, Awwwards) o una selección editorial de una tienda—, y no los que
  a ti te parezcan mejores: el premio es lo que hace la vara comprobable. Cada uno, abierto
  antes de proponerlo, con su enlace, su reconocimiento y el año, y una línea de qué se tomaría
  de él. Si para esta tarea no encuentras ninguno premiado ni seleccionado, dilo, y propón los
  de puntuación pública más alta. La persona elige una, varias o ninguna, o escribe su marca. Lo
  elegido es la vara: su nivel, no su marca.
- **¿Qué pantallas?** El paso 3 calcula la lista; la persona la corrige.

Escribe lo contestado ya en `DECISIONS.md`, a su nombre, con `trigger: conversación
(/design-ref, antes de diseñar)` —no `/design-ref` a secas: ése marca la entrada del paso 7, y
se leería como un rediseño abierto—. Antes de seguir, comprueba que las respuestas no se
contradicen: contrato, alcance y estados pueden chocar sin que se note.

## 3. El alcance se calcula, y lo confirma la persona

`Grep` sobre `blueprint/unidades/`: las `kind: ui`, las que tienen en su `after` una fundación
que entra en el lote, y las que apuntan al mismo fichero de `design/` o comparten su hoja o sus
tokens. **Enséñale la lista.** Ella la amplía o la recorta; tú no la recortas nunca: una
pantalla que se escape se queda firmada sobre evidencia que ya no prueba nada.

**Y pon el precio de cada alcance, porque el precio es la decisión:**

```
   firmada                  pierde su prueba: rehacer su capa de pantalla, su prueba en vivo y su firma
   a medias con evidencia   lo mismo, al retomarla; no se le retira nada
   sin empezar              gratis: nunca hubo evidencia que retirar
   bloqueada                gratis, y se dice: leerá el diseño nuevo al retomarse
```

**Mira los recorridos que cruzan el lote.** Si se rediseñan la primera y la tercera, la
segunda cambia aunque no se toque: su entrada y su salida ya no son las mismas. Trae las
vecinas, y si la persona las deja fuera, que quede dicho. Y la pregunta que solo se hace bien
aquí: ¿hay algún paso de un recorrido que ninguna unidad cubre? No lo arregles: va a la persona.

## 4. Pedir el diseño

**Una sola vez, con todo el lote.** Quién diseña lo elige la persona entre lo que tenga esta sesión
—mira tus skills y herramientas—: Claude Design, `impeccable`, o maquetas HTML que escribes tú y
ella abre. **Con Claude Design e `impeccable`, recomienda los dos juntos**: `impeccable` fija la
dirección y el estilo, y Claude Design los baja a cada pantalla. Pregúntalo una vez, con lo que da
cada uno y tu recomendación; si solo hay uno, dilo y sigue con él.

**Claude Design es un tipo de artefacto, «Design»**, no un sitio aparte: claude.ai/design cerró. Se
pide con el servidor `claude-artifacts` —`guide` con `intent: design`, que dice de qué tipo partir,
y `create_from_type`— o, sin él, con la skill `design`. Un lienzo para todo el lote, con un tablero
por pantalla y ancho; nace privado, y la persona lo abre por su enlace. Si `list_types` no enseña
«Design», está apagado para esa cuenta: en un plan de equipo lo
enciende, y elige para quién, quien administra la organización, en claude.ai, ajustes de Artefactos,
«Tipos de artefactos». Dilo, y sigue con lo que haya.
Una sesión sin terminal, `claude -p`, no tiene artefactos.

**Las unidades con la misma `route` son una sola pantalla**: una maqueta con los estados de todas, y el mismo
`design_ref` en cada una; todas van en el lote.

Dale —a cada uno, si son dos—, por pantalla:

- su `design_ref` actual, **sus `ui_states` declarados** y sus controles obligatorios: sin eso
  propondrá algo bonito que se come un estado;
- en qué marco vive: casi todas dentro del de `ARM-1`, y algunas inmersivas sin él;
- los recorridos: de dónde se llega, a dónde se sale, y qué lleva el usuario al entrar. Una
  pantalla diseñada aislada sale preciosa y sin salida;
- lo que el detector marcó como fallo, y la referencia que la persona eligió, con lo que se
  toma de ella: es la vara de oficio, no un molde.

**Si diseña `impeccable`**, solo o con Claude Design, antes escribe con la persona, en palabras
que se puedan citar, el mundo —qué se toma de la referencia— y la primera pantalla —qué ve y
qué hace quien entra—, y que ella lo confirme: con un hueco en cualquiera de los dos,
`impeccable` elige la dirección al azar. El hueco que ella deje abierto se cierra con lo que
hace la referencia elegida —su fondo, su acento, su letra—, dicho así, y ella lo confirma.

**Lo abre la persona**: elige, ajusta y dice cuál vale para cada pantalla.

## 5. Aprobar, pantalla a pantalla

**«Me gusta en general» no es una aprobación.** Por cada pantalla, la misma vara que usará
`review-unit`, sobre lo que la unidad declara y sus criterios —la que aún lleva la marca no
tiene: los escribe su contrato—:

```
   cambia color, tipografía, espaciado, posición, un texto
   que el blueprint no fija                                  →  es DISEÑO. Adelante

   se pierde o se funde un estado, falta un control o un
   texto fijado, deja de cumplirse algo que declara o un
   criterio que ya tenga                                     →  es PRODUCTO. Fuera del lote

   desaparece la puerta por la que un recorrido entra o sale →  es PRODUCTO. Fuera del lote
```

Lo que es producto no se cuela como rediseño: se decide en el fichero de la unidad, y si ya
tiene criterios, con uno nuevo al final.

**Si no se aprueba ninguna** —la persona las descarta, deja la pasada, o todo resulta ser producto—,
también se cierra. Antes, si llegó a escribir algo (pasos 6 y 7), déjalo todo como estaba, sin
borrar nada de nadie, y en este orden: sus maquetas, a `evidence/DESIGN-…/descartado/`; lo que esa
pasada archivó en `history/design-<fecha>/`, de vuelta a su sitio —también lo que movió de `design/`
porque no lo citaba nadie, que puede no estar commiteado—; los `design_ref` que puso, como estaban;
y su entrada del paso 7, la de `trigger: /design-ref`, fuera, con su fila: `/reslice` la obedecería.
Y entonces, una línea `cerrada: <AAAA-MM-DD> — sin diseño nuevo: <por qué>` en su `result.txt`,
commit `design-ref: sin cambios — <por qué>` con esa carpeta y las entradas del paso 2, ruta a ruta,
y `anystack:reslice`. Sin él, `/build-loop` la tomaría siempre por una pasada a medias, y no
commitearía nada de `blueprint/` ni de `design/`.

## 6. Materializar, y releer

**Cada pantalla del lote acaba como un HTML en `design/screens/`**, autónomo: una maqueta que no se
abre sola en un navegador no sirve de contrato. Si lo que te dieron no lo es, llévalo tú a HTML
plano. Un tablero de Claude Design no lo es: es un `.dc.html` que solo se ve en su lienzo. Léelo
—`read_file` de `project/<tablero>.dc.html`, como quedó tras lo que tocara la persona—, resuelve sus
`{{…}}` y deja sus imágenes en `design/`. Los tokens y las hojas compartidas se materializan una
vez, no por pantalla.

**Nada de lo que había se pierde: antes de escribir encima, archívalo.** Si la carpeta de hoy ya
existe y es de otro rediseño, con sufijo: `-b`.

```
   el design_ref apuntaba a un HTML de design/   se copia a history/design-<fecha>/, y el
                                                 nuevo va en su sitio
   apuntaba a prosa del blueprint o una imagen   se copia tal cual a history/design-<fecha>/.
                                                 La sección no se borra del blueprint: es una
                                                 regla; lo que cambia es que el design_ref
                                                 deja de apuntarla
   ficheros de design/ que no cita nadie         a history/design-<fecha>/. Nunca se borran. Los
                                                 que nombra el result.txt de esta pasada, no:
                                                 son suyos, aún sin cablear
```

**Si el `design_ref` cambia de destino, dilo**: es un cambio de contrato aunque diga lo mismo,
y va en la entrada del paso 7.

Antes de dar una pantalla por materializada, **sus `ui_states` siguen ahí, uno a uno.** Si
falta uno, para: no se retira la prueba de nadie sobre una promesa sin comprobar. Y si hay
detector, pásaselo a cada maqueta con la orden de `prueba-en-vivo.md` §3, nombradas una a una
—sobre una carpeta sale vacío y en silencio—, una corrida por cada ancho de la «Adaptación» de
`ARM-7` —los `vistas` de la unidad pueden estar aún bajo la marca—, con la salida a fichero; si
no pudo escanear, no es limpio:

```
   fallo   un contraste que no llega, un texto bajo el mínimo,   se arregla en la maqueta,
           un texto que desborda, una imagen rota                ahora, sin preguntar
   gusto   lo que la persona aprobó en el paso 5                 se le enseña antes del
                                                                 commit; no se cambia callando
```

**Y relee lo escrito, dos o tres veces y mirando cosas distintas** —tres pasadas iguales
encuentran lo mismo tres veces—:

```
   por pantalla   ¿lo suyo se sostiene solo? Su design_ref donde debe, sus estados
                  dibujados, sus controles y sus textos, y el contrato coincide con lo que
                  declara
   cruzada        ¿resuelven las referencias? Cada fichero de design/ lo cita alguien, los
                  recorridos siguen cruzando lo que decían
   de conjunto    ¿lo que acabo de escribir contradice algo escrito antes?
```

Y se cierra ahí, sin repetirlas hasta que salgan limpias: lo que quede lo cazan los tests y la
prueba en vivo de cada unidad. Dos ficheros del blueprint que se contradicen son producto: van
a la persona antes del commit, con tu propuesta; lo que decida, a su fichero y a
`DECISIONS.md`, en un commit `blueprint:` previo.

## 7. Anotar y retirar la prueba

- **Una entrada en `DECISIONS.md` para todo el rediseño**, con `trigger: /design-ref`,
  `decided_by` la persona —en modo autónomo, `juicio: modo autónomo — …` (paso 2)—, qué cambió y por qué, **todas las pantallas del rediseño en
  `lote:`** —tengan o no evidencia— y, de ellas, las firmadas o a medias con evidencia **en
  `reopens:`**, como en la tabla del paso 3: es el único campo que lee `/reslice`. Las que la persona dejó sin contrato a propósito, en
  `sin_design_ref:`.
- **El campo `design_ref` de cada unidad del lote**, y nada más de su fichero: si hubo que
  tocarle algo de lo que declara, algo del lote era producto y no debía estar aquí.
- **Commit** `design-ref: <qué>` con `design/`, `history/design-<fecha>/`, `DECISIONS.md`, esas
  cabeceras y la carpeta `evidence/DESIGN-…` de la pasada, ruta a ruta. Este commit enciende la
  señal de blueprint sin reconciliar, a propósito: si la sesión muere aquí, esa señal es lo que hace
  que alguien lo reconcilie.
- **Y `/reslice`, ahora**: invoca `anystack:reslice` con la herramienta `Skill` y síguelo entero. Entre cablear
  el `design_ref` y retirar la prueba no puede haber un momento con una unidad firmada sobre
  evidencia que ya no prueba nada.

No se abre una unidad nueva por pantalla: es la misma pantalla con otra piel, y se reconstruye
y se firma como ella misma. Ni se anota el recordatorio del cierre: `/status` ve el rediseño
abierto en esta entrada y lo dice cada vez.

## 8. Parar

Di cuántas unidades perdieron la prueba y en qué orden las obliga `after` —el armazón y lo
compartido primero—. **No construyas nada**: de aquí en adelante es la obra de siempre, con
dato, dominio y API sin tocar, y la capa de pantalla contra el `design_ref` nuevo.

## 9. La pasada de cierre, cuando estén todas

Otra llamada, cuando **la última unidad del `lote:` esté firmada otra vez**. Si no, di cuáles
faltan y nada más. Si lo están, abre `${CLAUDE_PLUGIN_ROOT}/skills/design-ref/cierre.md` y
síguelo entero: lo que una revisión por unidad no puede ver, provocado en vivo, y al final su
entrada de cierre (`trigger: /design-ref cierre <DEC-ID>`), su commit `design-ref: cierre
<DEC-ID>` y `anystack:reslice`.

**Corre una vez.** Una pasada de cierre que se relanza a sí misma no termina nunca.
