---
name: audit-product
description: Mira el conjunto, no una unidad — que el dato que se ve sea el que hay y el mismo en todas las pantallas, que los recorridos se puedan empezar, seguir y terminar, que lo compartido se use entero y que motores y flujos estén terminados —, y arregla lo que ninguna evidencia afirma o le retira la prueba a la unidad. Tras cada oleada, con sus ID; o `repaso` sobre lo que una pasada anterior reabrió.
disable-model-invocation: true
argument-hint: "[repaso] [IDs, un JOUR-*, o nada = todo lo firmado]"
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(mkdir *), Bash(grep *)
---

# /audit-product

`$ARGUMENTS` acota: unos ID, un recorrido, o nada —todo lo firmado—. Con `repaso` delante, es
la pasada corta: abre con `Read` `${CLAUDE_PLUGIN_ROOT}/skills/audit-product/repaso.md` y sigue
lo que dice sobre los pasos de abajo.

**Esto mira lo que solo existe entre unidades**: cada una se firmó mirando la suya y las
firmadas antes. Lo que sobra en el código —duplicado, muerto, abstraído de más— lo mira
`/higiene` al cerrar la oleada, y aquí se lee lo que dejó. Con `/design-ref` se pisa a
propósito: lo que su pasada de cierre ya miró se mira otra vez aquí, porque una comprobación que
da por hecho que otra corrió no corre cuando hace falta.

**Corre una vez**: si un hallazgo obliga a reconstruir una unidad, ésta vuelve por su
`/build-unit`, y esta pasada no se relanza.

**Tres cosas que no se saltan, aunque el contexto se compacte:** si arreglar algo cambia lo que afirma
la evidencia de una firmada, no se toca su código: se le retira la prueba y vuelve por su
`/build-unit`; al acabar hay un commit; y si tocó `blueprint/` o retiró una prueba, `anystack:reslice`.

**No produce ningún documento, pero escribe según avanza**: el contexto se compacta a mitad y
sin avisar, y esta pasada no tiene cursor. Al empezar abre
`evidence/AUDIT-<AAAA-MM-DD>-<commit>/result.txt` —el nombre, y su primera línea `alcance:` con
los ID que audita, no las vecinas, como dice `estado.md` §2— y ve dejando ahí los dos
flujos una vez aprobados, los valores anotados, los recorridos hechos, los intentos, y cada
arreglo y cada retirada al hacerlos; tras compactar, o si te relanzan, léelo antes de seguir.
Si hay una carpeta `evidence/AUDIT-*` sin commitear —sale en `git status --porcelain
evidence/`; su commit va al final—, la pasada se cortó y se retoma en ella. Si su `result.txt`
ya tiene los flujos aprobados —o «montados, sin aprobar (modo autónomo)»; en un repaso, la
lista copiada—, lo aprobado y los recorridos
hechos no se vuelven a pedir ni a andar; si no, se empieza de nuevo en esa carpeta.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

Abre con `Read` cuando toque: `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md`,
`${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md`, `${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md`
—y, si existe `blueprint/comun/agentes.md`,
`${CLAUDE_PLUGIN_ROOT}/apoyo/bateria-agentes.md`—,
`${CLAUDE_PLUGIN_ROOT}/skills/build-unit/retirar-prueba.md` y
`${CLAUDE_PLUGIN_ROOT}/skills/build-unit/prueba-en-vivo.md`.

---

## 1. Mirar: ¿hay conjunto que mirar?

- **El candado.** Con un `AHORA.md` —una unidad en curso o una oleada abierta—, para: auditar
  un producto que cambia debajo mide otra cosa.
- **¿Quedan unidades sin firmar o bloqueadas?** Nómbralas y, sin ID en `$ARGUMENTS`, pregunta
  si se audita lo firmado o se espera: **tú no recortas el alcance nunca**; la pantalla que se
  escapa no se compara con ninguna. Con ID, no se pregunta. En modo autónomo —el de por defecto: todo repo cuyo `obra/stack.md` no diga `Modo: con pausas`; `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` §8, ábrelo con `Read`—, tampoco: se audita
  lo firmado, y lo que falta queda nombrado en `result.txt`.
- **¿Está pendiente de repaso lo que te piden** (`estado.md` §5)? Le toca el repaso. Si no lo
  pidieron con esa palabra, dilo y pregunta —repaso, o entera otra vez—, sabiendo que una entera
  sobre lo que otra acaba de reabrir no converge; la respuesta, a `result.txt`. En modo
  autónomo, el repaso, sin preguntar. Si el alcance
  mezcla reconstruidas y nuevas, son dos pasadas.
- **Hacen falta al menos dos unidades firmadas que compartan algo** —un dato, un recorrido, un
  fichero de `compartido/`, una fundación—. Si no, dilo y para.
- **Con ID, el alcance son ésos y las firmadas con las que comparten algo.** Esas vecinas entran
  como el otro lado de la costura: no se miran de cero, ni por ellas se pregunta el repaso.

## 2. Los dos flujos: se montan, no se escriben

**Primero los hechos**, enteros de `blueprint/` y de `evidence/`, con búsquedas:

```
   1. las unidades     su cabecera —id · kind · platforms · route · order · after · uses ·
                       ui_states · design_ref— → el grafo y el mapa de rutas
   2. los punteros     lo citado que no existe · lo que existe y no cita nadie. Y
                       DECISIONS.md, al día como dice decidir.md §6 —solo esta pasada lo
                       recorre entero—, con cada cómo que escapa escrito en «Patrones» de
                       obra/stack.md, en su zona de obra/patrones/ o en su ARM-n, y ese
                       sitio en su written_to —el de una zona, stack.md/Patrones—
                       (decidir.md §3): una unidad solo lee del registro lo que la nombra
   3. el valor único   cada VU y qué unidades lo pintan en «Lo que se ve» → el mismo
                       origen pintado por dos unidades es donde se compara
   4. motores y flujos cada ENG-* y PIPE-*, quién los usa y si eso está construido; y qué
                       propiedad declarada lleva número u orden y cuál prosa —reintentos,
                       cómo provocar un fallo, frescura, volumen, umbral, límites, corridas
                       de confirmación, salud del juez— → lo que lleva prosa nadie lo
                       midió: es lo que hay que provocar
                       Y cada BLQ-*: quién lo encarga, quién lo revisa, y si los dos están
                       construidos; y cada FI-n, quién lo escribe y quién lo lee
   5. los recorridos   cada JOUR-*: pantallas, pasos, ramas, cómo termina → un paso a una
                       pantalla que no existe · una pantalla a la que no llega ninguno ·
                       un final que nada produce
   6. los estados      los ui_states declarados, contra los tests que los nombran
```

**Y ahora móntalos: dos flujos**, con las mismas cinco preguntas —por dónde se entra · qué
lleva a qué · qué enseña cada pantalla y de dónde sale · qué decide y qué tuvo que correr antes
· dónde se acaba—:

```
   EL QUE DEBERÍA SER   de blueprint/: los recorridos con sus ramas, las transiciones de
                        cada entidad, el after de cada unidad, y el dato que cada pantalla
                        promete enseñar
   EL QUE ES            del árbol: las rutas que el código sirve, desde qué pantalla se
                        llega a cada una, qué transición está implementada, qué motor o
                        flujo corre de hecho, y de qué origen sale lo que se pinta
   LA DIFERENCIA        ahí están los hallazgos. Ningún lado se rellena con lo que
                        parecería razonable: sería intención de producto inventada
```

**Y los aprueba la persona**: enséñale los dos y su diferencia, y pregunta *vale* · *falta
esto* · *para*. **No sigas sin esa respuesta**: todo lo demás se juzga contra este flujo, y solo
aquí entra lo que nadie declaró, que no está en ninguno de los dos. Ella añade y corrige; tú no
quitas nada. Queda en `result.txt`, como evidencia de lo aprobado, no como fichero propio. En
modo autónomo no se pregunta ni se aprueba: los dos flujos quedan en `result.txt` como
«montados, sin aprobar (modo autónomo)», con su diferencia, y se sigue contra ellos.

## 3. ¿Tiene lógica?

Con el flujo aprobado delante:

- **¿Se llega?** Una pantalla a la que no lleva ninguna ruta ni ningún paso está construida,
  probada y firmada, y no la ve nadie.
- **¿Se sale?** Un estado sin transición de salida, una pantalla sin vuelta, una rama de error
  que no vuelve al camino. Un callejón sin salida cumple todos sus criterios.
- **¿El dato tiene de dónde, y para quién?** Cada cosa que se enseña, con su origen; cada cosa
  que se escribe, con alguien que la lea.
- **¿El orden es posible?** Un paso que pide un dato que el anterior no deja; un permiso que
  hace imposible un paso; un motor que decide sobre algo que aún no existe.

**Y lo que no está y debería**: «Lo que falta siempre», en `${CLAUDE_PLUGIN_ROOT}/apoyo/cortar.md`,
que dice también dónde se escribe cada «sí». Que falte es un hecho; qué debería hacer se decide
desde la finalidad, casi siempre `juicio:`, y pasa por el corte del paso 9, que dice también
cómo se escribe una unidad nueva.

## 4. Los hechos antes que las opiniones

Con las órdenes de `obra/stack.md`, cada una con su salida a `evidence/AUDIT-<fecha>-<commit>/`:

- **la suite entera**, que es la regresión sobre lo firmado; el lint y el build;
- **el smoke contra lo desplegado**, si lo hay: lo que funciona en local y no donde vive quien
  lo consume sale aquí;
- **lo que dejó la última `/higiene`** —el `result.txt` de una `evidence/OLEADA-*/higiene*/` o
  de una `evidence/HIGIENE-*/`, el que tocó el último commit: `git log -1 --name-only --format=%h
  -- 'evidence/OLEADA-*/higiene*/result.txt' 'evidence/HIGIENE-*/result.txt'`—: lo que no
  tocó por cambiar la evidencia de una unidad firmada entra en el triaje. Si no hay ninguna
  posterior a la última firma del alcance, dilo: lo que sobra en el código queda sin mirar
  hasta que corra `/anystack:higiene`;
- **los fallos que un revisor vio en una unidad que no era la suya**: las líneas `hallazgo: … —
  nota` de los `result.txt` del alcance que dicen que algo falla y nombran a otra dueña. Allí se
  quedaron en nota porque no tocaba arreglarlos; aquí entran en el triaje, y el que sale en dos
  unidades o más, el primero;
- si es web y está `impeccable`, su detector sobre todas las pantallas, como dice
  `prueba-en-vivo.md` §3. **La misma regla saltando en varias** es un componente compartido, y
  se arregla una vez en él. Lo que marque como gusto no entra al triaje: el diseño está
  aprobado, y su dueño es `/design-ref`.

El código de salida es el hecho: un test en rojo es el producto roto, y entra directo al
triaje —salvo un rojo esperado (`retirar-prueba.md`): se nombra con su unidad y no se toca; la
rehace su `/build-unit`—. Una orden sin resolver en `stack.md` se saca del proyecto y se escribe allí; si no sale,
para y di cuál falta.

## 5. Lo que sobra entre el blueprint y el árbol

Lo que un instrumento no ve, porque no sabe qué se declaró:

```
   rutas        las del blueprint que ningún código sirve · las del código que nadie declara
   componentes  el inventario de ARM-3, contra quién lo importa de verdad
   maquetas     los ficheros de design/screens/ que ningún design_ref cita
   almacén      los recursos declarados que ninguna consulta lee
   módulos      los motores y flujos sin consumidor construido ni planeado: ninguna
                unidad sin construir los nombra en su `uses`
   trampas      las de stack.md, ordenes.md y obra/patrones/ que ya no pueden pasar: su
                línea sale de donde mordía y su relato se queda en stack-infra.md, marcado
                «retirada <fecha>: lo cierra <la orden o el hecho>» —no porque alguien opine que ya no pasa—
```

Lo huérfano **se borra, no se rodea**: parece autoridad y no obliga a nada. Un estado declarado
sin test no sobra: nadie lo construyó, y es un defecto para el paso 9.

## 6. Lo compartido: declarado, usado, y usado entero

Qué es compartido de verdad: lo que usa más de una unidad en su `uses`; las fundaciones y
`comun/armazon.md`, y quién las importa en el código; y, por cada módulo compartido, qué le pide
cada consumidor —no si lo importa—, que es lo que caza la costura. Y mirando el código:

- ¿alguien se hizo la suya teniéndola delante?
- ¿el mismo cálculo o el mismo formato en dos sitios, con distinta precisión?
- ¿dos consumidores le piden contratos incompatibles al mismo módulo?
- ¿algo que ya usan tres unidades sigue viviendo dentro de una?
- ¿alguna pantalla se pinta fuera del marco o se salta la convención de rutas? Fuera del marco
  no hereda su navegación, y ahí un recorrido se queda sin salida.
- ¿y los guiones de preparación y captura? Cada unidad copia el de la anterior: míralos como a
  los módulos, con «Cómo se escriben los guiones de preparación y captura» de
  `obra/stack-infra.md`.

Apartarse a propósito y escribirlo es una decisión; si está en `DECISIONS.md`, no es un hallazgo.

## 7. Lo que pide juicio sobre mucho código

Tres preguntas, escritas enteras en `${CLAUDE_PLUGIN_ROOT}/skills/audit-product/juicio.md`:
¿cuadra con el blueprint?, ¿cuadra el flujo?, ¿están terminados los motores y los flujos? **Con
cinco unidades o más en el alcance, repártelas en lectores** —agentes `Explore`, uno por
pregunta y con ella tal cual, en un mismo mensaje—; con menos, o si un lector falla, las
contestas tú. Cada hallazgo vuelve con su `fichero:línea`, y compruebas el puntero antes de
usarlo. Dile a cada lector que lea con `Read`, `Grep` y `Glob` —o, si la sesión no los trae,
`grep -rnE` y `find` en la consola, una orden por llamada—, sin escribir ni cambiar nada. No
aprueban, no deciden y no arreglan.

## 8. Los recorridos, en vivo

Sin runtime no hay veredicto.

- **Deja listo el objetivo y arranca** como dice `prueba-en-vivo.md` §1 —un arranque por
  plataforma, enganchable—. Mientras `anystack:validate-runtime` conduce, no edites lo que ese
  runtime sirve (`prueba-en-vivo.md` §4).
- **Anota tú los valores antes**: el almacén y la API de cada dato del cruce 3.
- **`anystack:validate-runtime` por recorrido y plataforma**, con el recorrido entero —el
  actor, de dónde parte, los pasos, las ramas, cómo termina y qué se conserva si lo deja a
  medias—, que guarde en `evidence/AUDIT-<fecha>-<commit>/` y no en la de ninguna unidad, y:
  - **el valor anotado de cada dato que aparece en más de una pantalla**: el mismo valor, igual
    en todas. Es la comprobación que solo existe aquí;
  - **que el recorrido escriba**: lo que se deja en una pantalla aparece en la siguiente y
    llegó al almacén por su camino declarado;
  - **la segunda identidad**, si algún paso distingue usuarios, y por id.
- **Y cada recorrido otra vez, por quien no sabe el camino**: otro `validate-runtime` con solo
  lo que tendría el actor —su objetivo, su identidad y el punto de entrada; ni los pasos ni las
  rutas—. Donde se pierde o tiene que adivinar es un hallazgo del flujo.
- **Los motores y los flujos, con todos sus consumidores**: se disparan de verdad, y los N
  consumidores enseñan lo mismo. Con reintentos, su fallo provocado. Con número de frescura o
  de volumen, medido.
- **La cadena del dato, de punta a punta**: una entrada real en el origen, seguida eslabón a
  eslabón, anotando el valor a la salida de cada uno. Cada motor probó lo suyo; nadie probó la
  composición: el redondeo aplicado dos veces, la zona horaria convertida y reconvertida.
- **La batería declarada, entera**, cruzada antes con lo ya provocado: lo que alguna unidad
  cita se probó en su unidad; lo que no cita ninguna no lo ha provocado nadie nunca.
- Lo que no arranque queda sin auditar, y se dice.

## 9. Lo que salga es trabajo, no un informe

**El corte no es «grande o pequeño»: es si alguien ya afirmó algo sobre eso.** Aquí no hay
unidad en curso: todo lo que encuentres vive en el código de una unidad firmada, y tocarlo
deja su evidencia probando un código que ya no existe.

```
   ¿lo que vas a tocar cambia lo que la evidencia de alguna unidad afirma?

   no →  arréglalo ahora: lo huérfano y lo que nadie observa. Con el test de la capa
         tocada y los tests de quien lo importe
   sí →  no lo toques. Se le retira la prueba, con retirar-prueba.md, y vuelve por su
         /build-unit: es el único sitio donde vuelve a probarse en vivo y a firmarse
   te para                    a result.txt, en una línea `parado:` con su razón y la unidad,
                              y al resumen. Decide una persona
   producto nuevo con         una unidad nueva: abajo
   criterios propios
```

En la duda, se retira: retirar una afirmación desmentida pide menos autoridad que hacer una
nueva.

- **Una unidad nueva** se escribe con los pasos 4 y 5 de `/new-unit`
  (`${CLAUDE_PLUGIN_ROOT}/skills/new-unit/SKILL.md`, abierta con `Read`), pero con
  `redactado_por: /audit-product <AAAA-MM-DD>`: con el `redactado_por` de `/new-unit`,
  `/build-loop` la tomaría por un `/new-unit` a medias. Del paso 6, solo las entradas de
  `DECISIONS.md`, con `unidad:` y `trigger: /audit-product AUDIT-<fecha>-<commit>`. El commit
  y el `/reslice` son los del paso 10 de esta pasada. Si se ve, dilo en el resumen: pasa por
  `/design-ref` antes de construirse.
- **Toda prueba retirada deja su entrada en `DECISIONS.md`**, una por pasada: `trigger:
  /audit-product AUDIT-<fecha>-<commit>`, su `reopens:` con los ID, y en el cuerpo, por cada
  unidad, **cada hallazgo que la reabre, con su `fichero:línea` y la regla que cita o el
  criterio suyo que incumple**: el hallazgo que no traiga ninguno hace que esa unidad se rehaga
  entera (`retirar-prueba.md` §Rehacer). Esa lista es lo que la unidad cierra al reconstruirse
  y lo único que mide después un repaso. Su `written_to`, el que pide `decidir.md` §4 a una
  entrada de pasada: nunca `[]`.
- **Si lo que falló era la regla**: `decidir.md` §5. Si esa decisión cambia lo que afirma una
  evidencia, no toques su código: retírale la prueba.
- Tres intentos contra el mismo fallo, como en `/build-unit` —un verde que no prueba lo que
  dice gasta intento igual—, apuntados en `result.txt` según se gastan. Al cuarto, te para.

## 10. Cerrar

- **`evidence/AUDIT-<fecha>-<commit>/`**: las salidas, las capturas y los registros de cada
  recorrido, y las consultas con sus valores, abiertos y comprobados contra lo que afirman
  (`prueba-en-vivo.md` §8). Su `result.txt`, debajo de la línea `alcance:` —por ella saben
  `/status` y `estado.md` §5 qué unidades pasaron ya por una pasada de conjunto—, lleva lo
  comparado, lo arreglado, lo retirado, y lo parado esperando a una persona, con su razón: una
  promesa declarada que no hay con qué provocar también va ahí.
- **Un commit**, `AUDIT-<fecha>-<commit> — <qué>` —el nombre de su carpeta—, con lo tuyo, ruta
  a ruta, y la memoria de `validate-runtime` si la escribió.
- **Si tocó `blueprint/` o retiró alguna prueba, invoca `anystack:reslice`** con la
  herramienta `Skill`: obedece el `reopens:` y apaga la señal.
- **Cuéntaselo a la persona**: los dos flujos y su diferencia, lo que cuadra, lo arreglado, lo
  que vuelve a `/build-unit` y por qué, y lo que espera una decisión suya.
- **Para.** Ninguna unidad se reconstruye desde aquí: lo siguiente es `/anystack:build-loop`,
  y después `/anystack:audit-product repaso <IDs>`.
