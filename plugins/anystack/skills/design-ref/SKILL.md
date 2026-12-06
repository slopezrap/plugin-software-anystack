	---
name: design-ref
description: Diseña o rediseña pantallas — propone el diseño, lo hace aprobar a una persona pantalla a pantalla, lo materializa en design/screens/, lo cablea como design_ref y retira la prueba de lo que cambió. Úsala antes de construir pantallas, cuando algo del producto hecho no gusta, y para la pasada de cierre de un rediseño.
disable-model-invocation: true
argument-hint: "[qué quieres rediseñar, o los IDs]"
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(mkdir *)
---

# /design-ref

`$ARGUMENTS` es lo que se quiere diseñar o rediseñar: una frase, unos IDs, o nada.

**El contrato visual es de la persona, y esta skill es su única dueña.** `design_ref` dice contra
qué se juzga una pantalla: `/build-unit` lo abre al escribirla y `review-unit` compara las
capturas con él. Cambiarlo a mano deja evidencia que probaba otro diseño, y nadie se entera.

El mismo camino vale al empezar el producto —no habrá nada que retirar— y con todo construido.
El paso 0 es el corto, cuando `/new-unit` la sigue para que una pantalla nueva encaje en el
diseño que ya hay.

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

Abre con `Read` cuando toque: `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md` en el paso 1 —qué está
firmado, el candado y el rediseño abierto—, y en el paso 9 `${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md`
y `${CLAUDE_PLUGIN_ROOT}/skills/build-unit/retirar-prueba.md`.

**Con cinco pantallas o más en el lote, reparte la lectura**: leídas enteras te ahogan el
contexto justo antes de aprobar y materializar. En dos sitios y solo en ésos: antes de proponer
—un lector `Explore` por pantalla, y otro que barra `DECISIONS.md` y `comun/armazon.md` buscando
lo que un rediseño desharía sin enterarse— y en la relectura «por pantalla» del paso 6. Cada
hallazgo vuelve con su `fichero:línea`, y compruebas el puntero antes de usarlo. Los lectores
leen: no aprueban, no deciden, no escriben. Con menos de cinco, léelas tú.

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
   4 · 5 · 6  como siempre, con las maquetas de las hermanas y del armazón delante
   paso 7     el design_ref va a la cabecera de la unidad nueva. Una entrada en DECISIONS.md
              con lo aprobado y `trigger: /new-unit <ID>`; su `reopens:`, solo las pantallas
              ya hechas cuya maqueta cambió y /new-unit no reabrió. Sin `lote:` ni cierre,
              y ni commit ni /reslice: los hace /new-unit, en un solo commit con su blueprint
```

Si la persona no aprueba ninguna propuesta, el `design_ref` se queda vacío **y se escribe**, en
esa entrada, `sin_design_ref: [<ID>]`: es lo único que deja a esa pantalla entrar en una oleada.
Sin ese campo se la tomaría por una que aún no pasó por aquí, y esperaría para siempre.

Después, vuelve a «El commit» del paso 6 de `/new-unit`.

## 1. Mirar

**¿Hay un rediseño abierto?** Cómo se reconoce, y que se mide por su `lote:`, lo dice
`estado.md` §5:

```
   con unidades de su lote sin      di cuáles faltan y para. Las pantallas de $ARGUMENTS
   firmar después de esa decisión   esperan a que cierre: un rediseño nuevo pasaría a ser
                                    «el último», y éste se quedaría sin su pasada de cierre
   todas firmadas después, y sin    toca el paso 9. Si $ARGUMENTS nombra pantallas,
   su entrada de cierre             ciérralo primero, y para: ésas son otra llamada
   cerrado, o no hay ninguno        empieza uno nuevo, con las pantallas de $ARGUMENTS si
                                    las nombra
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

Si hay pantallas construidas, ábrelas en el runtime, no en la maqueta: lo que la app hace,
contra lo que la maqueta promete, es la mitad del diagnóstico. Si son web y está
`impeccable`, pásales su detector, una corrida por ancho declarado, como dice
`${CLAUDE_PLUGIN_ROOT}/skills/build-unit/prueba-en-vivo.md` §3. Lo que marque va al paso 2 como
diagnóstico, nunca como propuesta.

## 2. Preguntar, antes de nada

Aquí sí se pregunta la intención: qué le disgusta a una persona de usar su producto no está
escrito en ninguna parte, y adivinarlo son pantallas reconstruidas sin motivo. **De una en una,
con su explicación en el chat antes, y nunca con una opción recomendada**: el diseño es
intención, y recomendarla es inventarla.

- **¿Qué quieres arreglar?** No «hazlo bonito»: qué falla hoy —se pierde el usuario, no se ve
  la acción principal, hay tres formas de hacer lo mismo—.
- **¿Qué no puede cambiar?** No en abierto: lleva candidatos. Barre antes `DECISIONS.md` y
  `comun/armazon.md` buscando lo que un rediseño desharía sin enterarse —«una cuenta limitada
  no ve la barra, ni en gris»—, y que los confirme. Lo que añada encima es lo que solo ella
  sabe: un control que parece decorativo y es un requisito legal, un orden ya aprendido.
- **¿Hay una identidad que respetar, y contra qué nivel se mide?** La referencia de oficio ni
  se pregunta en abierto ni se sortea: búscala. Los productos reales mejor diseñados para el
  mismo tipo de usuario y de tarea, abiertos antes de proponerlos, cada uno con su enlace y una
  línea de qué se tomaría de él. La persona elige una, varias o ninguna, o escribe su marca. Lo
  elegido es la vara: su nivel, no su marca.
- **¿Qué pantallas?** El paso 3 calcula la lista; la persona la corrige.

Escribe lo contestado ya en `DECISIONS.md`, a su nombre, con `trigger: conversación
(/design-ref, antes de diseñar)` —no `/design-ref` a secas: ése marca la entrada del paso 7, y
se leería como un rediseño abierto—. Antes de seguir, comprueba que las respuestas no se
contradicen: contrato, alcance y estados se pueden contestar de forma incompatible sin que se
note.

## 3. El alcance se calcula, y lo confirma la persona

`Grep` sobre `blueprint/unidades/`: las `kind: ui`, las que tienen en su `after` una fundación
que entra en el lote, y las que apuntan al mismo fichero de `design/` o comparten su hoja o sus
tokens. **Enséñale la lista.** Ella la amplía o la recorta; tú no la recortas nunca: una
pantalla que se escape se queda firmada sobre evidencia que ya no prueba nada.

**Y pon el precio de cada alcance, porque el precio es la decisión:**

```
   firmada, o a medias con evidencia   pierde su prueba: rehacer su capa de pantalla, su
                                       prueba en vivo y su firma
   sin empezar                         gratis: nunca hubo evidencia que retirar
   bloqueada                           gratis, y se dice: leerá el diseño nuevo al retomarse
```

**Mira los recorridos que cruzan el lote.** Si se rediseñan la primera y la tercera, la
segunda cambia aunque no se toque: su entrada y su salida ya no son las mismas. Trae las
vecinas, y si la persona las deja fuera, que quede dicho. Y la pregunta que solo se hace bien
aquí: ¿hay algún paso de un recorrido que ninguna unidad cubre? No lo arregles: va a la persona.

## 4. Pedir el diseño

**Una sola vez, con todo el lote**, con lo primero que tenga esta sesión: la skill `/design` de
Claude Code; un lienzo de diseño con la herramienta de artefactos; `impeccable`; y si no hay
nada de eso, maquetas HTML que escribes tú y la persona abre. Dale, por pantalla:

- su `design_ref` actual, **sus `ui_states` declarados** y sus controles obligatorios: sin eso
  propondrá algo bonito que se come un estado;
- en qué marco vive: casi todas dentro del de `ARM-1`, y algunas inmersivas sin él;
- los recorridos: de dónde se llega, a dónde se sale, y qué lleva el usuario al entrar. Una
  pantalla diseñada aislada sale preciosa y sin salida;
- lo que el detector marcó como fallo, y la referencia que la persona eligió, con lo que se
  toma de ella: es la vara de oficio, no un molde.

**Si diseña `impeccable`**, antes escribe con la persona, en palabras que se puedan citar, el
mundo —qué se toma de la referencia— y la primera pantalla —qué ve y qué hace quien entra—, y
que ella lo confirme: con un hueco en cualquiera de las dos, `impeccable` elige la dirección al
azar.

**Lo abre la persona**: elige, ajusta y dice cuál vale para cada pantalla.

## 5. Aprobar, pantalla a pantalla

**«Me gusta en general» no es una aprobación.** Por cada pantalla, la misma vara que usará
`review-unit`:

```
   cambia color, tipografía, espaciado, posición, un texto
   que ningún criterio cita                                  →  es DISEÑO. Adelante

   se pierde o se funde un estado declarado, desaparece un
   control obligatorio, un criterio deja de cumplirse        →  es PRODUCTO. Fuera del lote

   desaparece la puerta por la que un recorrido entra o sale →  es PRODUCTO. Fuera del lote
```

Lo que es producto no se cuela como rediseño: se decide en el fichero de la unidad, con su
criterio.

## 6. Materializar, y releer

**Cada pantalla del lote acaba como un HTML en `design/screens/`**, autónomo: que se abra solo
en un navegador. Una maqueta que no se abre sola no sirve de contrato.
Mira primero qué te han dado y en qué formato; si no es autónomo, llévalo a HTML plano tú. Los
tokens y las hojas compartidas se materializan una vez, no por pantalla.

**Nada de lo que había se pierde: antes de escribir encima, archívalo.**

```
   el design_ref apuntaba a un HTML de design/   se copia a history/design-<fecha>/, y el
                                                 nuevo va en su sitio
   apuntaba a prosa del blueprint o una imagen   se copia tal cual a history/design-<fecha>/.
                                                 La sección no se borra del blueprint: es una
                                                 regla; lo que cambia es que el design_ref
                                                 deja de apuntarla
   ficheros de design/ que no cita nadie         a history/design-<fecha>/. Nunca se borran
```

**Si el `design_ref` cambia de destino, dilo**: es un cambio de contrato aunque diga lo mismo,
y va en la entrada del paso 7.

Antes de dar una pantalla por materializada, **sus `ui_states` siguen ahí, uno a uno.** Si
falta uno, para: no se retira la prueba de nadie sobre una promesa sin comprobar. Y si hay
detector, pásaselo a cada maqueta con la orden de `prueba-en-vivo.md` §3, nombradas una a una
—sobre una carpeta sale vacío y en silencio—, con la salida a fichero; si no pudo escanear, no es limpio:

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
                  dibujados, sus controles, y el contrato coincide con sus criterios
   cruzada        ¿resuelven las referencias? Cada fichero de design/ lo cita alguien, los
                  recorridos siguen cruzando lo que decían
   de conjunto    ¿lo que acabo de escribir contradice algo escrito antes?
```

Y se cierra ahí, sin repetirlas hasta que salgan limpias: lo que quede lo cazan los tests y la
prueba en vivo de cada unidad.

## 7. Anotar y retirar la prueba

- **Una entrada en `DECISIONS.md` para todo el rediseño**, con `trigger: /design-ref`,
  `decided_by` la persona, qué cambió y por qué, **todas las pantallas del rediseño en
  `lote:`** —tengan o no evidencia— y, de ellas, las firmadas o a medias con evidencia **en
  `reopens:`**, como en la tabla del paso 3: es el único campo que lee `/reslice`. Las que la persona dejó sin contrato a propósito, en
  `sin_design_ref:`.
- **El campo `design_ref` de cada unidad del lote**, y nada más de su fichero: si hubo que
  tocarle un criterio o un estado, algo del lote era producto y no debía estar aquí.
- **Commit** `design-ref: <qué>` con `design/`, `history/design-<fecha>/`, `DECISIONS.md` y
  esas cabeceras, ruta a ruta. Este commit enciende la señal de blueprint sin reconciliar, a
  propósito: si la sesión muere aquí, esa señal es lo que hace que alguien lo reconcilie.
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
faltan y nada más. Quedan cosas que una revisión por unidad no puede ver:

- **Lo que se quedó huérfano.** Componentes, estilos, iconos y utilidades del diseño viejo.
  Por cada cosa que el diseño anterior usaba, ¿la sigue citando alguien? Lo que no, se borra,
  no se rodea.
- **Lo que divergió entre ellas.** Compáralas entre sí, no contra la maqueta: el mismo estado
  pintado de dos formas, el mismo dato con dos formatos, dos versiones del mismo control.
- **Una vuelta como una persona**, con `anystack:validate-runtime`, por un camino que cruce
  varias de las rediseñadas —entrar, hacer algo que escriba, salir—, con el objetivo listo
  antes. Es lo que solo se ve enlazando.
- **La batería declarada, con su alcance de `/design-ref`**: los errores visibles —su mensaje,
  su salida y sobre todo lo que no puede pasar— y los estados declarados de cada pantalla
  tocada. Provocados, no mirados en la maqueta. **Mientras quede uno, no se escribe la entrada
  de cierre**: un estado que se pierde es producto.

Lo que salga es una tarea: pequeño y claro, se arregla ahora, con su test y la suite; si cambia
lo que afirma la evidencia de una unidad, se le retira la prueba y vuelve por su `/build-unit`;
si pide criterios propios, es `/new-unit`. Toda la evidencia de la pasada, también la de
`validate-runtime`, va a `evidence/DESIGN-<DEC-ID>/`, no a la carpeta de ninguna unidad.

**Al terminar, su entrada de cierre** en `DECISIONS.md`, con `trigger: /design-ref cierre
<DEC-ID>`: qué se miró, qué salió, y que el rediseño queda cerrado. Es la única señal de que el
lote terminó; si la pasada retiró alguna prueba, la lleva en su `reopens:`. Commit `design-ref:
cierre <DEC-ID>`, ruta a ruta, con lo arreglado, `evidence/DESIGN-<DEC-ID>/`, lo movido a
`history/` y la entrada; y después `anystack:reslice` con la herramienta `Skill`: ese commit enciende la
señal, y es quien la apaga.

**Corre una vez.** Una pasada de cierre que se relanza a sí misma no termina nunca.
