---
name: audit-product
description: Mira el conjunto, no una unidad — que el dato que se ve sea el que hay y el mismo en todas las pantallas, que los recorridos se puedan empezar, seguir y terminar, que lo compartido se comparta de verdad y que motores y flujos estén terminados. Tras cada oleada, con sus ID; o `repaso` sobre lo que una pasada anterior reabrió.
disable-model-invocation: true
argument-hint: "[repaso] [IDs, un JOUR-*, o nada = todo lo firmado]"
allowed-tools: Read, Grep, Glob, Bash(git *)
---

# /audit-product

`$ARGUMENTS` acota: unos ID, un recorrido, o nada —y nada es todo lo firmado—. Con `repaso`
delante, la pasada es la corta: «El repaso», al final.

**Esto no mira una unidad: mira lo que solo existe entre unidades.** Cada una se firmó mirando
la suya y las firmadas antes que ella.

```
   ¿el dato que se ve es el que hay?        y el mismo en todas las pantallas que lo enseñan
   ¿los recorridos tienen lógica?           se puede empezar, seguir y terminar lo que prometen
   ¿lo compartido se comparte de verdad?    usado entero, no solo declarado
   ¿motores y flujos están terminados?      todas sus propiedades, no el camino más fino
   ¿qué sobra, y qué falta?                 lo declarado que nadie usa, y lo que nadie declaró
```

Lo que sobra en el código —duplicado, muerto, abstraído de más— lo mira `/higiene` al cerrar
cada oleada; aquí no se repite: se lee lo que dejó.

**Corre una vez.** Cuando termine lo que encuentre, no se relanza: si un hallazgo obliga a
reconstruir una unidad, esa unidad vuelve por su `/build-unit`. Tiene dos alcances: la
**entera** toca cuando una oleada construyó unidades nuevas; el **repaso** es para las que una
pasada anterior reabrió y ya se firmaron otra vez, y comprueba que aquello quedó cerrado, sin
mirarlas de cero.

**No produce ningún documento, pero escribe según avanza**: abre
`evidence/AUDIT-<AAAA-MM-DD>/result.txt` al empezar —con sufijo `-b` si ya existe— y deja ahí
los dos flujos una vez aprobados, los valores anotados, qué recorridos llevas y los intentos.
El contexto se compacta a mitad y sin avisar. Por eso, si la carpeta `evidence/AUDIT-*` más
reciente no está en ningún commit —`git log --oneline -- <carpeta>` no da nada— y su
`result.txt` ya tiene los flujos aprobados, es una pasada que se cortó: se retoma en ella, y lo
aprobado y los recorridos ya hechos no se vuelven a pedir ni a andar.

Abre con `Read` cuando toque: `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md`,
`${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md`, `${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md`,
`${CLAUDE_PLUGIN_ROOT}/skills/build-unit/retirar-prueba.md` y
`${CLAUDE_PLUGIN_ROOT}/skills/build-unit/prueba-en-vivo.md`.

---

## 1. Mirar: ¿hay conjunto que mirar?

- **El candado.** Con un `AHORA.md` —una unidad en curso o una oleada abierta—, para. Auditar
  un producto que cambia debajo mide otra cosa.
- **¿Quedan unidades sin firmar o bloqueadas?** Nómbralas. Sin ID en `$ARGUMENTS`, pregunta si
  se audita lo firmado o se espera: **tú no recortas el alcance nunca**. Con ID, no se pregunta.
- **¿Lo que te piden está pendiente de repaso** (`estado.md` §5)? A ésos les toca el repaso. Si
  no lo pidieron con esa palabra, dilo y pregunta —repaso, o entera otra vez—, sabiendo lo que
  cuesta: una pasada entera sobre lo que otra acaba de reabrir no converge. Si el alcance mezcla
  reconstruidas y nuevas, son dos pasadas.
- **Hacen falta al menos dos unidades firmadas que compartan algo** —un dato, un recorrido, un
  fichero de `compartido/`, una fundación—. Si no, dilo y para.
- **Con ID, el alcance son ésos y las firmadas con las que comparten algo.** Esas vecinas entran
  como el otro lado de la costura, no se miran de cero.

## 2. Los dos flujos: se montan, no se escriben

**Primero los hechos**, enteros de `blueprint/` y de `evidence/`, con búsquedas:

```
   1. las unidades     su cabecera: id · kind · route · order · after · uses · ui_states
                       → el grafo y el mapa de rutas
   2. los punteros     lo que se cita y no existe · lo que existe y no cita nadie. Y el
                       índice de DECISIONS.md, puesto al día como dice decidir.md §6: es
                       la única pasada que lo recorre entero
   3. el valor único   cada dato —su VU— y qué unidades lo pintan, en «Lo que se ve»
                       → el mismo origen pintado por dos unidades es donde se compara
   4. motores y flujos cada ENG-* y PIPE-*, quién los usa, y si eso está construido. Y qué
                       propiedad declarada lleva un número o una orden y cuál lleva prosa:
                       reintentos, cómo provocar un fallo, frescura, volumen, límites
                       → lo que lleva prosa nadie lo midió: es lo que hay que provocar
   5. los recorridos   cada JOUR-*: sus pantallas, sus pasos, sus ramas, cómo termina
                       → un paso a una pantalla que no existe · una pantalla a la que no
                         llega ningún recorrido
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
   LA DIFERENCIA        ahí están los hallazgos, y ninguno de los dos lados se ha inventado
```

**Y los aprueba la persona.** Enséñale los dos y su diferencia, y pregunta: *vale* · *falta
esto* · *para*. **No sigas sin esa respuesta**: todo lo demás se juzga contra este flujo, y es
el único momento en que puede entrar lo que nadie declaró, que no está en ninguno de los dos.
Ella añade y corrige; tú no quitas nada de lo que diga. No se guarda como fichero propio: queda
en `result.txt`, como evidencia de lo que se aprobó.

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

**Y lo que no está y debería**: la lista de «lo que falta siempre» de
`${CLAUDE_PLUGIN_ROOT}/apoyo/cortar.md` —la sesión entera, los caminos infelices, el borrado,
cómo te enteras de que algo se rompió—. Que falte es un hecho; qué debería hacer se decide
desde la finalidad, casi siempre `juicio:`. Si es producto nuevo con criterios propios, es una
unidad nueva: el paso 9 dice cómo se escribe.

## 4. Los hechos antes que las opiniones

Con las órdenes de `obra/stack.md`, cada una con su salida a `evidence/AUDIT-<fecha>/`:

- **la suite entera**: es la regresión sobre lo firmado; el lint y el build;
- **el smoke contra lo desplegado**, si lo hay: lo que funciona en local y no donde vive quien
  lo consume sale aquí;
- **lo que dejó la última `/higiene`**, leído del `evidence/HIGIENE-*/result.txt` más reciente:
  lo que no tocó porque cambiaba la evidencia de una unidad firmada entra en el triaje de esta
  pasada. Si no hay ninguna posterior a la última firma del alcance —unidades hechas a mano,
  una higiene que paró en rojo—, dilo: lo que sobra en el código queda sin mirar hasta que
  corra `/anystack:higiene`;
- si es web y está `impeccable`, su detector sobre todas las pantallas, como dice
  `prueba-en-vivo.md` §3; si no puede entrar tras una sesión, dilo. **La misma regla saltando en
  varias** es un componente compartido, y se arregla una vez en él. Lo que marque como gusto no
  entra al triaje: el diseño está aprobado, y su dueño es `/design-ref`.

El código de salida es el hecho. Una orden sin resolver en `stack.md` se saca del proyecto y se
escribe allí; si no sale, para y di cuál falta.

## 5. Lo que sobra entre el blueprint y el árbol

Lo que un instrumento no ve, porque no sabe qué se declaró:

```
   rutas        las del blueprint que ningún código sirve · las del código que nadie declara
   componentes  el inventario de ARM-3, contra quién lo importa de verdad
   maquetas     los ficheros de design/screens/ que ningún design_ref cita
   almacén      los recursos declarados que ninguna consulta lee
   módulos      los motores y flujos sin ningún consumidor construido ni planeado: ninguna
                unidad sin construir los nombra en su `uses`
   trampas      las de stack.md que ya no pueden pasar: su línea sale de donde mordía y
                su relato se queda en stack-infra.md, marcado «retirada <fecha>: lo
                cierra <la orden o el hecho>» —no porque alguien opine que ya no pasa—
```

Lo huérfano **se borra, no se rodea**: parece autoridad y no obliga a nada. Un estado
declarado sin test es distinto: no sobra, es que nadie lo construyó.

## 6. Lo compartido: declarado, usado, y usado entero

Qué es compartido de verdad: lo que usa más de una unidad en su `uses`; las fundaciones y
`comun/armazon.md`, y quién las importa en el código; y, por cada módulo compartido, qué parte
de él usa cada consumidor. Y mirando el código:

- ¿alguien se hizo la suya teniéndola delante?
- ¿el mismo cálculo o el mismo formato en dos sitios, con distinta precisión?
- ¿dos consumidores le piden contratos incompatibles al mismo módulo?
- ¿algo que ya usan tres unidades sigue viviendo dentro de una?
- ¿alguna pantalla se pinta fuera del marco o se salta la convención de rutas? Fuera del marco
  no hereda su navegación, y ahí un recorrido se queda sin salida.
- ¿y los guiones de preparación y captura? Cada unidad copia el de la anterior.

Apartarse a propósito y escribirlo es una decisión; si está en `DECISIONS.md`, no es un hallazgo.

## 7. Lo que pide juicio sobre mucho código

Tres preguntas. **Con cinco unidades o más en el alcance, repártelas en lectores** —agentes
`Explore`, uno por pregunta, en un mismo mensaje—; con menos, las lees tú. Cada hallazgo vuelve
con su `fichero:línea`, y compruebas el puntero antes de usarlo. Los lectores no aprueban, no
deciden y no arreglan.

- **¿Cuadra con el blueprint?** Por cada `BR-*` y cada regla que alguien cita: dónde es cierta
  en lo construido, y qué la prueba. Una regla que ninguna unidad hace verdadera es alcance
  declarado y no construido. Y al revés: comportamiento que ninguna regla pide.
- **¿Cuadra el flujo?** Cada recorrido, seguido en el código: cada paso, cada rama con su
  salida, cada error que cita, y lo que se conserva si se deja a medias.
- **¿Están terminados los motores y los flujos?** No si el módulo existe: si cada propiedad que
  declara está implementada o solo escrita. De un motor: precedencia, resultado por defecto,
  determinismo, versión, explicación, qué hace al fallar; y si llama a un modelo, que toda
  llamada pase por el arnés, que lo ligado sea lo declarado y que el bucle de evaluación gire
  entero —cada alias reapuntado desde la firma sigue en otro fabricante que el juez, el conjunto
  de referencia solo perdió casos por su retirada, cada sitio de su `donde` corre de verdad la
  compuerta, y la cola de revisión no lleva parada más de su `caduca_a`—. De un flujo:
  idempotencia, orden, reproceso, lotes, frescura, reintentos y cola muerta. Y si el producto
  llama a un modelo, **las listas y expresiones hechas a mano que deciden sobre lenguaje libre**
  y han ido creciendo fallo a fallo: salen como candidatas a un motor, con el caso que lo
  enseñó. Aquí no se cambian: es un motor nuevo y entra por `/new-unit`.

## 8. Los recorridos, en vivo

Sin runtime no hay veredicto.

- **Deja listo el objetivo y arranca** como dice `prueba-en-vivo.md` §1 —un arranque por
  plataforma, enganchable—. Mientras `validate-runtime` conduce, no edites lo que ese runtime
  sirve (§4).
- **Anota tú los valores antes**: el almacén y la API de cada dato del cruce 3.
- **`anystack:validate-runtime` por recorrido y plataforma**, con el recorrido entero —el
  actor, de dónde parte, los pasos, las ramas, cómo termina y qué se conserva si lo deja a
  medias—, que guarde en
  `evidence/AUDIT-<fecha>/` y no en la carpeta de ninguna unidad, y:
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
  composición: el redondeo que se aplica dos veces, la zona horaria que se convierte y se
  vuelve a convertir.
- **La batería declarada, entera**, cruzada antes con lo ya provocado: lo que alguna unidad
  cita se probó en su unidad. Lo que no cita ninguna no lo ha provocado nadie nunca.
- Lo que no arranque queda sin auditar, y se dice.

## 9. Lo que salga es trabajo, no un informe

**El corte no es «grande o pequeño»: es si alguien ya afirmó algo sobre eso.** Aquí no hay
unidad en curso: todo lo que encuentres vive en el código de una unidad firmada, y tocarlo
deja su evidencia probando un código que ya no existe.

```
   ¿lo que vas a tocar cambia lo que la evidencia de alguna unidad AFIRMA?

   no →  ARRÉGLALO AHORA: lo huérfano y lo que nadie observa. Con el test de la capa
         tocada y los tests de quien lo importe
   sí →  NO LO TOQUES. Se le retira la prueba, con retirar-prueba.md, y vuelve por su
         /build-unit: es el único sitio donde vuelve a probarse en vivo y a firmarse
   te para                    a result.txt, en una línea `parado:` con su razón y la unidad,
                              y al resumen. Decide una persona
   producto nuevo con         una unidad nueva: abajo
   criterios propios
```

En la duda, se retira (`retirar-prueba.md`).

- **Una unidad nueva** se escribe con los pasos 4 y 5 de `/new-unit`, abierta con `Read`; del
  paso 6, solo las entradas de `DECISIONS.md`, con `unidad:` y `trigger: /audit-product
  AUDIT-<fecha>`. El commit y el `/reslice` son los del paso 10 de esta pasada. Si se ve, dilo en
  el resumen: pasa por `/design-ref` antes de construirse.
- **Toda prueba retirada deja su entrada en `DECISIONS.md`**, una por pasada: `trigger:
  /audit-product AUDIT-<fecha>`, su `reopens:` con los ID, y en el cuerpo, por cada unidad,
  **cada hallazgo que la reabre, con su `fichero:línea`**. Esa lista es lo que la unidad cierra
  al reconstruirse y lo único que mide después un repaso.
- **Si lo que falló era la regla**: `decidir.md` §5. Si esa decisión cambia lo que afirma una
  evidencia, no toques su código: retírale la prueba.
- Tres intentos contra el mismo fallo, apuntados en `result.txt` según se gastan.

## 10. Cerrar

- **`evidence/AUDIT-<fecha>/`**: las salidas, las capturas y los registros de cada recorrido,
  las consultas con sus valores —abiertos y comprobados contra lo que afirman—, y un
  `result.txt` con **los ID del alcance escritos** —los que se pidieron mirar, no las vecinas
  que entraron como el otro lado de una costura: por ahí sabe `/status` qué unidades pasaron ya
  por una pasada de conjunto—, lo comparado, lo arreglado, lo retirado, y lo que quedó parado
  esperando a una persona, con su razón: una promesa declarada que no hay con qué provocar
  también va ahí.
- **Un commit**, `AUDIT-<fecha> — <qué>`, con lo tuyo, ruta a ruta.
- **Si tocó `blueprint/` o retiró alguna prueba, invoca `/reslice`** con la herramienta
  `Skill`: obedece el `reopens:` y apaga la señal.
- **Cuéntaselo a la persona**: los dos flujos y su diferencia, lo que cuadra, lo arreglado, lo
  que vuelve a `/build-unit` y por qué, y lo que espera una decisión suya.
- **Para.** Ninguna unidad se reconstruye desde aquí: lo siguiente es `/anystack:build-loop`,
  y después `/anystack:audit-product repaso <IDs>`.

---

## El repaso

`/audit-product repaso <IDs>`. Sin ID detrás, son las que la pasada más reciente reabrió y ya
se han firmado otra vez. Un ID que ninguna pasada reabrió no tiene nada que repasar: dilo, y
pregunta si esa parte se quiere entera. Y la puerta de las dos unidades no aplica: aquí no se
compara, se comprueba. **No es una pasada entera más pequeña: es otra pregunta.** La entera
pregunta *¿qué está mal en el conjunto?*; el repaso, *¿quedó cerrado lo que la pasada anterior
encontró, y cerrarlo rompió algo?* La primera no tiene fondo; la segunda es una lista cerrada,
y por eso termina.

**La lista está escrita**: la entrada de `DECISIONS.md` de aquella pasada, que enumera qué
reabrió cada unidad; su `result.txt`; y la línea `reconstrucción:` de cada unidad. Si varias
pasadas reabrieron la misma, la de la más reciente. **Cópiala a tu `result.txt` al empezar y
marca cada punto según lo compruebas.**

```
    1 Mirar        como la entera: sin AHORA.md. Cada ID tiene que haberse firmado otra
                   vez; la que no, se nombra y queda fuera
  2-3 Flujos       no se montan ni se aprueban otra vez
    4 Hechos       entero: es la regresión de lo que las reconstrucciones tocaron
  5-6 Sobra y      solo sobre lo que cambió desde el commit de aquella pasada
      compartido
    7 Lectura      no se reparte. Cada punto de la lista, en su fichero:línea: cerrado, o no
    8 En vivo      los recorridos y las pantallas donde aquella pasada encontró algo, con
                   los valores anotados otra vez
    9 Trabajo      lo que no quedó cerrado reabre su unidad. Lo nuevo que veas de paso: lo
                   que no cambia ninguna evidencia se arregla; si es de la lista cerrada de
                   bloqueos de /build-unit, reabre también; lo demás, una línea en
                   result.txt. En la duda sobre algo nuevo, se anota: aquí la duda no retira
   10 Cerrar       igual, y el result.txt dice que fue un repaso, y de qué pasada
```

**El mismo punto sin cerrar en dos repasos seguidos bloquea esa unidad**: dos reconstrucciones
no lo han cerrado, y una tercera no lo va a cerrar sola. Retírale la prueba como a las demás y,
en la carpeta `evidence/<ID>/` nueva, escribe un `result.txt` con dos líneas —`reconstrucción:
firma <commit> — AUDIT-<fecha>: <el punto>` y `bloqueada: <fecha> — dos reconstrucciones no
cerraron <el punto> — stash: ninguno`—, commiteadas con la pasada. Así el mapa la ve bloqueada
y no entra en la siguiente oleada hasta que la mire una persona. Y si queda sin cerrar una parte
grande de la lista, dilo aparte: entonces lo que falla es el método, y es materia de `/retro`.
