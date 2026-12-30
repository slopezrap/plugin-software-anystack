# Decidir lo que el blueprint no dice

La escala con que se decide lo que nadie escribió, y dónde se escribe lo decidido. Lo abre toda
skill que decide algo, antes de su primera decisión.

**Índice:** 1 la escala · 2 lo irreversible · 3 el cómo que escapa de la unidad · 4 dónde aterriza · 5 hecho o
intención · 6 cómo se lee `DECISIONS.md` · 7 lo que sí para · 8 modo autónomo.

Una pregunta de producto no para la obra: una oleada corre sin nadie delante. Lo que falta se
decide desde la finalidad declarada, eligiendo lo que más calidad le dé al producto. Lo único que no se inventa es el
apoyo que se tuvo, y eso se dice tal cual.

---

## 1. La escala

```
   DERIVADA    `derivada:`    citas una línea que escribió una persona, y esa línea
                              prohíbe la alternativa. Cualquiera lo diría igual

   INCLINADA   `inclinada:`   citas la línea, pero solo inclina: no cierra la puerta
                              a la otra opción

   DE JUICIO   `juicio:`      no hay línea. Decides desde la finalidad: qué resultado
                              busca PRODUCT.md §2, qué quiere cada actor y qué lo
                              limita §3, qué queda fuera §5, qué prohíben los
                              contraejemplos de los BR-*, qué piden los principios §7,
                              las palabras §8 y las restricciones §9
```

La etiqueta va en `decided_by`; en las dos primeras, la línea citada, con su `fichero:línea` —y, si
esa línea es un párrafo largo, las palabras que cuentan—, va en `measured_by`, que es lo que
abre quien revisa para comprobarla. Una `derivada:` con el `measured_by` vacío se trata como un juicio.

Las tres deciden; ninguna bloquea. **Llamar `derivada` a un juicio es el único fallo grave**:
quien revisa decide cuánto mirar por esa palabra. Si no tienes línea, dilo; no busques una que
casi valga.

### Una derivación son tres cosas a la vez

```
   1. CITA        una línea —fichero:línea— que haya escrito una persona

   2. CONTRADICE  escribe primero la alternativa que descartas y comprueba que esa
                  línea la prohíbe, no que la hace menos atractiva. Si solo la hace
                  peor, elegiste: `inclinada:` o `juicio:`

   3. TROPIEZA    el trip_wire nombra cuál de las comprobaciones que ya corren se
                  daría de bruces con ella si fuera falsa: un test de capa, la prueba
                  en vivo, una comparación de /fit-unit, la auditoría. «Si la persona
                  no está de acuerdo» es la pregunta original, hecha tarde
```

### Qué cuenta como escrito por una persona

- `ORIGINAL.md` —o el documento que nombra, en el commit que nombra—, salvo lo que el propio
  documento marque como propuesta, inferido, supuesto o pregunta abierta. Si lo que encabeza un
  texto —su línea «Añadido por …», o la cabecera del documento— dice que lo escribió una
  herramienta y la persona no lo revisó, sus líneas inclinan, no prohíben.
- `PRODUCT.md`, si una persona lo aprobó —`status: approved` en su cabecera—: aprobarlo hace
  suyo lo que había al aprobar, también lo que redactó una herramienta o escribieron las
  decisiones hasta la de `approved_through`. Lo que le cambie una decisión posterior, no. Sin
  aprobar, sus líneas inclinan.
- Un fichero de `comun/`, `compartido/` o `unidades/` cuyo `redactado_por` nombra a una
  persona —salvo las reglas que escribió en él una decisión: abajo—. Si nombra a `/blueprint` u
  otra herramienta, lo que dice no se cita: se cita la línea de `ORIGINAL.md` de la que sale.
  Ese campo solo lo cambia una persona. Y los criterios de una unidad, aunque ese campo nombre a
  una persona, solo cuentan si citan su línea de `ORIGINAL.md` o una entrada de una persona:
  los demás los escribió un contrato (`criterios.md`).
- Una entrada de `DECISIONS.md` cuyo `decided_by` es una persona: lo que decidió ella, con sus
  palabras en el cuerpo. Lo que la entrada no le atribuye, no.
- Para el cómo valen además los hechos de este proyecto —`stack.md`, `obra/patrones/`, el código de una unidad
  firmada, una restricción del almacén—: ahí lo que te desmiente no depende de la decisión. Para
  la intención, no.

De quién es una línea lo dice la cabecera de su fichero, no el ID que la nombra: un `ERR-4` o un
`INV-3` son de quien redactó el suyo —salvo lo que escribió en él una decisión (abajo); un
criterio, además, como dice arriba—, y aprobar `PRODUCT.md` no hace suyo ningún otro fichero.
Para la intención, en un blueprint que redactó `/blueprint`, eso deja casi siempre tres
fuentes: `ORIGINAL.md`, `PRODUCT.md` aprobado y una entrada a nombre de una persona.

Si el original y un fichero se contradicen, gana el fichero si lo escribió o lo aprobó una
persona: es lo que revisó, y el original lo que dijo antes de pensarlo. Si lo redactó una
herramienta y nadie lo aprobó, gana el original.

### Ninguna decisión tuya es fuente de otra

Tuya es toda decisión de la obra —`derivada:`, `inclinada:` o `juicio:`—, la tomara la skill
que la tomara. Ni la entrada ni las reglas que escribió en su `written_to` se citan para
derivar. Tampoco las de una `derivada`, que por parecer la más sólida es por donde arranca la
cadena: lo decidido el martes sería la regla vecina del jueves, y a los tres saltos una
`derivada` descansaría sobre un juicio tuyo —treinta decisiones razonables, un producto
coherente y equivocado—. Así, toda derivación queda a un paso de una frase humana.

Una regla que escribió una decisión no se distingue a la vista, ni aunque su fichero lo
redactara una persona: antes de citarla, busca su ID y el de su fichero en los `written_to` de
`DECISIONS.md`, y si una entrada de la obra los nombra, mira en su fila y en su cuerpo si lo que
vas a citar lo escribió ella. Solo lo hace citable que una persona lo apruebe después:
`PRODUCT.md`, hasta su `approved_through`.

### Con qué criterio

Elige lo que le dé más calidad al producto: lo que el usuario entendería sin explicación, lo que
no le pierde el trabajo hecho, lo que no contradice lo que ya hacen las unidades firmadas. La
pregunta no es «¿qué me deja seguir?», sino «¿qué haría aquí quien escribió `PRODUCT.md`?».
«Es el patrón más común» no es un apoyo: es una costumbre ajena.

---

## 2. Lo irreversible

Dinero, datos personales, borrado, seguridad, algo visible fuera del producto, y el framework,
el almacén y la cadena de verificación que fija `/init-build`: cambiarlos después cuesta lo
construido encima. No para la unidad: decides, construyes y sigues. Pero la entrada va siempre
a `DECISIONS.md` con `irreversible: true`, aunque no saliera de la unidad, y es lo que una
persona mira antes de que la oleada suba: `/build-loop` las enseña las primeras y espera su
visto bueno —en modo autónomo (§8), no espera: suben, y salen las primeras en el resumen—. Qué
pasa con un «no» lo dice `/build-loop` §6. Las de `/init-build` las enseña él al cerrar, antes
de que exista una unidad: ahí un «no» no cuesta código.

## 3. El cómo, cuando escapa de la unidad

El blueprint dice el qué y tiene prohibido hablar de tablas, endpoints o frameworks. El cómo lo
decides tú, y las opciones salen de mirar este proyecto: qué hay construido, qué eligieron las
unidades firmadas, a qué obliga el almacén.

```
   ¿cambiarlo mañana obligaría a tocar otra unidad?

   sí  →  escapa: a DECISIONS.md, con la alternativa que descartas, lo que cuesta, y su
          trip_wire. La primera unidad que lo resuelve lo decide para todas las de
          detrás: va donde se ve y se puede revertir, no a un result.txt que se archiva
   no  →  una línea `decisión:` en su result.txt. Es reversible ahí dentro
```

**El qué de lo que escapa va donde lo lee toda unidad**: una línea en «Patrones» de
`obra/stack.md`, con el ID de su decisión —ese fichero se carga en cada sesión—; si solo vale al
tocar una parte del producto, en el fichero de su zona, `obra/patrones/<zona>.md`, que «Patrones»
nombra en «Por zona» (`skills/build-unit/trampas.md` §El tamaño); o, si es la
forma de algo del armazón, en el `ARM-n` de `comun/armazon.md` que toque. Ese sitio
va en su `written_to` —`stack.md/Patrones`, también si es de una zona, o el `ARM-n`—. Así, lo ya
decidido está escrito en un fichero que la siguiente unidad lee, y no depende de que encuentre la entrada en el registro.
Lo que está en «Patrones» se sigue; apartarse es otra decisión, que sustituye a la de la línea
(`supersedes`) y reescribe la línea.

Escapan: la forma del contrato de algo compartido · dónde vive el estado · la forma del dato
que otras van a extender · una dependencia nueva · un patrón que se va a repetir —cómo se
manejan los errores, cómo se pagina, cómo se autoriza— · y en cliente, que se olvida: cómo se
gestiona el estado, cómo se enruta, qué es una página y qué un componente, cómo se piden los
datos · el reloj del producto, en su línea de «Patrones» · un fichero de registro nuevo, al
que otras van a añadir sus líneas: su línea va bajo «Ficheros de registro». Lo que no está en
la lista y contesta «sí» a la pregunta, escapa igual. No escapan los nombres de fichero ni la
estructura interna.

## 4. Dónde aterriza

Escríbela dos veces, antes de seguir: el qué en su fichero, el porqué donde toque. Lo decide
dónde cae el qué.

- De producto, y lo hereda otra unidad: el qué sustituye el hueco en su fichero —la unidad, el
  de `compartido/`, el de `comun/`, o `PRODUCT.md` si es de alcance o de un `BR-*`—, y el
  porqué va a `DECISIONS.md`, con su fila en el índice. Si el qué no aterriza en su fichero, la
  próxima unidad que lo cite lo encontrará hueco y lo decidirá otra vez, quizá distinto. En su
  `written_to`, los ID de lo que reescribió; `PRODUCT.md`, por su `BR-n` o como `PRODUCT.md §<n>`:
  por ahí sabe quien lee qué líneas suyas cambiaron después de aprobarse (§6).
- De producto, no sale de esta unidad —un texto, un orden, un estado de esta pantalla— y no es
  irreversible: el qué en su fichero de unidad, y una línea `decisión:` en su `result.txt`, qué
  y por qué, sin etiqueta ni `trip_wire`: nadie lo hereda. Un texto de pantalla no sube a
  `compartido/` ni a `comun/` salvo que una regla fije ese literal.
- Si esa unidad no está en curso —el contrato de una oleada (`/build-loop` §2), `/init-build`,
  `/new-unit`—, no le escribas línea `decisión:`: crearía su `evidence/<ID>/` y la unidad
  pasaría por «a medias» (`estado.md` §2). Esa intención va solo a su fichero de unidad; si es
  un `juicio:` del contrato, también a `DECISIONS.md` (`criterios.md` §2).
- De cómo: como dice el punto 3. Si es una orden o una elección de stack, también a «Stack» u
  «Órdenes canónicas» de `stack.md`.

La entrada de `DECISIONS.md` lleva su YAML entero, cada campo en una línea. Debajo, si es
corriente, solo «Por qué», en una línea: por qué ésta y no su `rejected_alternative` —y, si es
un cómo, lo que cuesta (§3)—, que es lo que sin la entrada se pierde: el qué ya está en su fila
y en los ficheros de su `written_to`. Si su `written_to` nombra `PRODUCT.md` o un `BR-*`, esa
línea dice además qué frase cambió: por ella sabe quien revisa una `derivada` si la línea de
`PRODUCT.md` que cita la cambió una decisión posterior a su `approved_through` (§1). Llevan
además «Decisión», «Qué sustituye» y «Consecuencia», como en su molde, las que otras skills
leen por su cuerpo: las de `irreversible: true`, las `derivada:`, las que decidió una persona
—sus palabras van ahí—, las de `reopens:` no vacío y las que corrigen un hecho (§5). Las que
registran una pasada y no deciden —`trigger: /reslice`, `/audit-product AUDIT-…`,
`/design-ref cierre …`— conservan también su cuerpo, y llevan en `written_to` los ID de las
reglas que nombra su cuerpo, o las unidades de su `reopens:` o de su `lote:`; nunca `[]`. Un
`BR-*` o `PRODUCT.md` va ahí solo si la pasada cambió su frase; nombrado sin cambiarlo se queda
en el cuerpo: en `written_to` se lee como una línea cambiada después de aprobarse (§6).

Si lo que reescribes lo citan otras unidades —busca el ID de la regla en `blueprint/unidades/`—,
retírales la prueba según `${CLAUDE_PLUGIN_ROOT}/skills/build-unit/retirar-prueba.md` §A quién
se le retira, nómbralas en el `reopens:` de la entrada y dilo en el resumen: nunca en silencio.
No las reconstruyes tú: vuelven por su `/build-unit`.

Si lo que reescribes es la forma de un dato compartido y no solo un comportamiento, dilo aparte
aunque la búsqueda no encuentre más citas: puede alcanzar a quien lo consume sin citarlo.
Busca en el código quién lo lee.

---

## 5. Hecho o intención

Cuando resulta que lo que estaba mal era la regla y no el código, una pregunta lo decide:

```
   ¿puedes señalar lo que lo hace cierto?

   sí →  es un hecho: arréglalo ahora, en su fichero, y sigue
         «la lista va ordenada y la tabla no tiene columna de orden»
         «cita DOM-factura, que no existe»  ·  «dice "el usuario" y hay dos roles»

   no →  es intención: se decide con la escala de arriba
         «¿debería poder devolverse a medias?»
         «¿qué ve el usuario si el pago se queda colgado?»
```

Un hecho deja su rastro en `DECISIONS.md`: qué frase cambió, por qué, en qué unidad se vio, y
en `measured_by` lo que lo hace cierto. Si esa regla la citan otras unidades con evidencia, se
les retira la prueba como dice el punto 4.

Con código ya funcionando, la tentación es lo que cierra la unidad hoy: decide lo que habrías
decidido antes de tener nada que defender.

## 6. Cómo se lee `DECISIONS.md`

Lo que una decisión deja como verdad ya está escrito en los ficheros de su `written_to`, que se
leen: lo de producto en `PRODUCT.md`, `comun/` o el fichero que lo cita, y lo de cómo en
«Patrones» o su `ARM-n` (§3). Del registro, una unidad solo necesita el porqué de lo que la toca,
y leerlo entero haría que cada unidad costara más cuanto más grande es el producto. Quien
construye, escribe o revisa una unidad lee, con el cuerpo entero de cada entrada que salga:

```
   lo que la nombra       Grep -E '\b(<su ID>|<cada ID de regla que cita>)\b' en el fichero.
                          Con el límite de palabra: SCR-01 no es SCR-012, ni INV-1 es INV-10
   lo que no aterrizó     las entradas con `written_to: []`: su verdad solo existe ahí
   lo que ya no es de     las posteriores a la `approved_through` de PRODUCT.md cuyo
   la persona             `written_to` nombra PRODUCT.md o un BR-*: esas líneas no las aprobó
                          nadie, y no se citan para derivar (§1)
```

El índice entero —con `Read` y su `limit`, en tandas de 150 filas desde el principio del fichero:
con cientos de decisiones, el fichero de una vez no cabe— lo leen quienes miran el conjunto: el
contrato de cada oleada —la única comprobación previa de choque con una decisión general—,
`/audit-blueprint`, `/audit-product`, `/design-ref`, `/status` y el resumen de `/build-loop`. Quien
lo lee y escribe repara por donde pasa:

- Un cuerpo sin fila: escríbele la fila ahí mismo. Es un hecho y cuesta una línea.
- Una fila que trae el porqué y el relato: déjala en su qué. El porqué ya lo guarda el cuerpo
  —en una entrada corriente, su línea «Por qué»—, y un índice de filas largas deja de caber.

Una decisión general cuyo qué no está en su sitio —sin `written_to`, o con un sitio que no lo
dice— no la alcanza la búsqueda de una unidad: la barre `/audit-product`, que recorre el fichero
entero con estas mismas reglas.

## 7. Lo que sí para

Lo que bloquea una unidad lo dice `/build-unit` §Cuando se bloquea; una pregunta de producto
nunca está en esa lista.

## 8. Modo autónomo

Es el modo por defecto: salvo que `obra/stack.md` diga `Modo: con pausas`, ninguna skill para a
preguntar —también sin línea `Modo:`, como en un repo de antes de que existiera, y diga lo que
diga su `CLAUDE.md`—: donde le haría una pregunta a la persona o le pediría su visto bueno,
eliges tú la opción que le recomendarías —con el criterio del §1, «¿qué haría aquí quien
escribió `PRODUCT.md`?»— y sigues. Una pregunta de intención que la skill prohíbe recomendar
—las de `/design-ref` §2— se contesta igual, desde lo escrito y lo que hacen productos reales
para ese usuario, y se dice así. Con `Modo: con pausas`, se pregunta como dice cada skill. Esa
línea la cambia solo una persona, a mano: la obra no la escribe ni la cambia, tampoco
`/init-build` al rellenar `stack.md`.

Lo que eliges en su lugar es tuyo, y no puede parecer de la persona:

```
   de producto    a DECISIONS.md, con el `trigger` que le pondría su skill —otras lo
                  leen— y `decided_by: "juicio: modo autónomo — <la pregunta>; <por
                  qué>"` —o `inclinada: modo autónomo — …`, con su `measured_by`, si una
                  línea inclina—, la opción que descartas, su trip_wire y su written_to. Nunca
                  a su nombre, tampoco donde la skill diga «a su nombre» o «decided_by
                  la persona»; y nunca fuente de una `derivada` (§1)
   de proceder    cuántas unidades entran, repaso o entera, con qué herramienta: no es
                  del producto, no tiene dónde aterrizar y no va a DECISIONS.md. Va al
                  cierre de la skill, o a su result.txt, como elegido sin preguntar
   la aprobación  no se finge: ni `status: approved`, `approved_by`, `approved_through`
                  o `last_reviewed` en PRODUCT.md, ni «aprobado por» en un commit o en
                  un result.txt, ni «la persona aprobó» en un diseño. Se sigue con
                  PRODUCT.md sin aprobar —sus líneas inclinan—. Lo que sube sin que
                  nadie lo viera no se vuelve a enseñar (`estado.md` §5): queda en el
                  resumen.md de su oleada
   la respuesta   no va a ORIGINAL.md como suya. Si va ahí, marcada `supuesto (modo
                  autónomo)`, que no cuenta como escrito por una persona (§1)
   el resumen     cada cierre —el de la skill, `resumen.md` de la oleada, bajo su línea
                  `unidades:`— abre con «Elegido sin preguntar»: cada pregunta y lo
                  elegido; lo de producto, con su entrada, y lo irreversible, lo primero.
                  En una oleada, solo de lo que va a subir (`estado.md` §5). Todas, de
                  siempre, con
                  Grep -n -E 'decided_by: "?juicio: modo autónomo' blueprint/DECISIONS.md
```

Un «no» que llega después, con lo rechazado ya subido, es una decisión más de la persona: una
entrada a su nombre con `supersedes`, el qué reescrito en su fichero y, en su `reopens:`, las
unidades que la tomaron (§4). `/reslice` les retira la prueba y vuelven por su `/build-unit`:
se rehace, no se revierte, y nada lo busca solo: lo dice ella. Su commit, `blueprint: <DEC
nueva> — decisión de <quien>`: nunca con «sustituye a» en el mensaje, que es la marca de un
rechazo a medias de `/build-loop` §5, y ése sí revierte.

No es una pregunta que se elija, y sigue igual en este modo:

- lo que solo puede dar una persona —una credencial, una cuenta, un pago, aceptar unas
  condiciones, un dato real que no se inventa—: no tiene opción recomendada. Se apunta en «Lo
  que hay que pedir fuera» de `obra/stack-infra.md`, la unidad que lo necesita se bloquea
  (`/build-unit` §Cuando se bloquea) y la oleada sigue con las demás;
- lo que solo sabe ella, antes de que haya nada desde lo que decidir: la descripción del producto
  sin documento (`/blueprint`), si habrá pantallas (`/arranque`), una petición vacía (`/new-unit`),
  o si una pasada a medias la está escribiendo otra sesión (`/new-unit`, `/design-ref`). Se
  pregunta. Y quién escribió un documento de partida no se elige: sin saberlo, es «una herramienta,
  sin revisar», y sus líneas inclinan;
- las barreras: la suite o el CI en rojo, las lecturas antes de `git push`, lo que rechaza
  `deny`, el hook, el candado de `AHORA.md` —también el de una sesión que murió: se dice y se
  para, no se elige retomarla ni soltarla—, y lo que `apoyo/sincronia.sh` encuentra en un repo
  que sincroniza Google Drive (`estado.md` §6): no se elige commitearlo, retomarlo ni borrarlo.
  Paran igual: no se elige saltarlas;
- una unidad bloqueada no se desbloquea eligiendo (`build-unit/bloquear.md` §Retomar): la
  decisión que la retoma es de una persona, y sin ella sigue fuera del frente;
- un rediseño de pantallas ya firmadas que nadie pidió: `/design-ref` en este modo solo abre lo que
  nombra su `$ARGUMENTS` o, si no nombra nada, las `ui` sin firmar y sin `design_ref` que nadie dejó así en
  `sin_design_ref:` (`/design-ref` §2);
- lo que la obra no escribe —`.claude/settings.json`, el `redactado_por` de un fichero, esta
  línea de `stack.md`—: sigue diciéndose para que lo aplique la persona.
