# /build-unit — evaluar, triaje, arreglar y cierre (pasos 6 a 9)

Lo abre el paso 6 y sirve hasta el 9. La regla que lo ordena todo: se evalúa una vez, y después
solo se cierra lo que salió. Un revisor que mira de cero siempre encuentra algo; si cada arreglo
abriera otra revisión entera, la unidad no terminaría nunca.

---

**Índice:** Evaluar (6): antes de lanzar, qué se lanza, mientras leen · Triaje (7): lo que bloquea, quién pone
la etiqueta, cómo se escribe · Arreglar (8) · Cierre (9).

## Evaluar (paso 6)

### Antes de lanzar

- **Cada `derivada` tuya, antes que el revisor**: la de cada línea `decisión:` de `result.txt` y
  la de cada entrada de `DECISIONS.md` que escribiste en esta unidad y aún no se commiteó —una
  commiteada la mira `review-unit`—. Abre la línea que cita —sin ninguna, es `juicio:`— y la
  cabecera de su fichero, y contesta con `decidir.md` §1: ¿la escribió una persona —o, en un
  cómo, es un hecho del proyecto—?, ¿prohíbe toda la alternativa, no una parte? Si no, di lo que
  es —`inclinada:` con una línea que `decidir.md` §1 deje citar, o `juicio:`—; cambia la
  etiqueta, no lo decidido. Lo que aún no se commiteó se corrige ahí mismo; una línea
  `decisión:` ya commiteada, con una nueva que dice cuál corrige (`result.txt:<n>`).
- **Cada decisión de esta unidad, contra la lista de `decidir.md` §2**: la que esté en ella, ¿lleva su
  `irreversible: true`? Es la marca que más se olvida, y lo que una persona mira antes de subir.
- La última suite, posterior al último cambio de código, está en verde, y la prueba en vivo del
  paso 5, hecha: no se manda a revisar lo que ya se sabe roto. «En verde», aquí y hasta el paso
  10, admite el rojo esperado de `retirar-prueba.md`, apuntado test a test.
- Apunta las rutas de la unidad (`SKILL.md` §Las rutas de la unidad): se las pasas a los dos
  revisores de código.
- El runtime del paso 5 sigue vivo: `/fit-unit` anda su tramo sobre esa misma instancia.
- Si `git branch -r --list origin/main` la devuelve y `git rev-parse --verify -q origin/HEAD` no
  devuelve nada, `git remote set-head origin main`: `git push origin main` no crea
  `origin/HEAD`, y sin él `/security-review` no carga.

### Qué se lanza, en un solo mensaje

1. `anystack:review-unit` — la unidad contra el blueprint. Su encargo es solo el ID: lo demás
lo lee él de disco, y así lo que juzga no es tu versión.

2. `/code-review`, con la herramienta `Skill` y los argumentos `high <ruta> <ruta>…`. Mira el
código como código, sin leer el blueprint, y corre aparte: a ti solo te llega su resultado.

```
   el nivel, siempre escrito   sin él reutiliza el último que tecleó una persona, aunque
                               fuera en otra sesión
   las rutas, siempre          el código está sin commitear y parte es nuevo: sin rutas
                               no tiene qué mirar
   sin --fix                   arreglaría por su cuenta, fuera de los tres intentos y de
                               la regla de no debilitar el test que cazó el fallo
```

Sin rutas —una reconstrucción acotada que no cambió código—, no se lanza: dilo en el triaje con
una línea `hallazgo:`.

3. `/security-review`, en un subagente, si la unidad toca una frontera: un endpoint, un
formulario, una subida de ficheros, una integración, una llamada a un modelo o las herramientas
ligadas a un agente, permisos o sesión, secretos, datos de otro usuario, o una decisión
irreversible de seguridad, dinero o datos personales. No la invoques en tu contexto: su texto
acaba con «tu respuesta final es el informe», y te cortaría el turno. Lanza un agente
`general-purpose` con este encargo y nada más:

> Invoca `/security-review` con la herramienta `Skill` y síguela entera, para revisar **solo
> estos ficheros**, que están sin commitear —algunos son nuevos y no salen en ningún diff, así
> que léelos enteros con `Read`—: `<rutas>`. Contexto: `<en una frase, dónde se monta cada
> uno: qué ruta sirve, quién lo llama>`. Las sub-tareas que pida, en primer plano. Si la skill
> no carga porque `origin/HEAD` no existe —antes de la primera subida, el remoto aún no ha
> recibido nada—, aplica tú su método a esos ficheros: busca en ellos las clases de fallo de
> una revisión de seguridad, puntúa de 1 a 10 la certeza de que cada hallazgo es explotable e
> informa los de 8 o más; y dilo en la primera línea del informe. No edites nada. Tu respuesta
> final es el informe tal cual, y **debajo, lo que viste y descartaste por no llegar a su
> umbral, con su puntuación**.

Pide el contexto y lo descartado porque esa revisión solo informa de lo que puntúa alto: sin
saber dónde se monta un fichero, descarta fallos reales.

Si la unidad no toca ninguna frontera, no la lances, y dilo en el triaje con una línea
`hallazgo:`.

4. `anystack:fit-unit`, con la herramienta `Skill` y el ID, solo mirando: compara el dato de esta
pantalla con el de las firmadas que sacan el mismo valor, anda su tramo del recorrido entrando
por el control, y mira si lo compartido se usó entero. Corre en tu contexto: síguela tú
mientras los otros leen. Aquí no arregla nada: lo que encuentre es un hallazgo más del triaje.

En una reconstrucción acotada (`retirar-prueba.md` §Rehacer), `/fit-unit` se lanza solo si tocó
código compartido —un fichero de producto de sus rutas, no un test ni un fichero de registro al
que solo añade líneas, que también tocó otra unidad o que usa el código de otra—: lo dice su línea
`con costura:`, y mira solo a las firmadas que usan lo que cambió. Si no lo tocó, dilo en el triaje
con una línea `hallazgo:`. Y `/security-review`, solo si lo que cambió toca una frontera.

### Mientras leen

**No toques la unidad**: ni su código, ni sus tests, ni su `evidence/<ID>/` —tampoco su
`result.txt`—, ni su fichero de unidad ni las reglas que cita. Quien revisa un código que
cambia mientras lo lee devuelve hallazgos sobre líneas que ya no existen.

Lo único que escribes es `evidence/<ID>/revisiones/`: en cuanto vuelve cada uno, su respuesta
tal cual en `review-unit.md`, `code-review.md`, `security-review.md` o `fit-unit.md`. Los
revisores no leen esa carpeta, así que guardar lo de uno no cambia lo que lee otro; y lo que ya
volvió no se pierde si el contexto se compacta a mitad.

Espera a todos. Si uno vuelve antes, no empieces a arreglar.

Si la sesión se corta o se compacta aquí, al volver con `fase: evaluar`: el que tiene su
fichero en `revisiones/` —suelto: los de una `antes-<n>/` son de una evaluación anterior
(`bloquear.md` §Retomar)— ya volvió, y no se relanza. Lanza solo los que faltan, con el mismo
encargo: relanzarlos todos sería una segunda evaluación de cero.

Si uno no se puede lanzar —esta versión no lo trae, el subagente vuelve sin informe—, es una
ayuda y no una dependencia: sigue con los demás y, en el triaje, escribe una línea `pendiente:`
que diga cuál y por qué. `review-unit` no es opcional: sin él, la unidad se bloquea.

---

## Triaje (paso 7)

Cada hallazgo de los cuatro, a `result.txt`, en una línea.

### La lista cerrada de lo que bloquea

```
   un criterio sin cumplir, o sin test que lo pruebe —ni orden, si solo ella puede—
   un estado de ui_states que falta, o un control obligatorio del diseño que no está
   la puerta de un recorrido —la entrada o la salida— que falta o va a otro sitio
   el dato que no cuadra o se pierde
   lo que la pantalla afirma y el dato desmiente
   lo que la unidad promete a otra y nadie recoge ni hay unidad planeada que lo haga
   la seguridad, o los datos de otro usuario
   una decisión irreversible sin su marca, o una derivada que es juicio
   un fallo que el código se traga donde el producto declara qué se responde
   la evidencia citada para un criterio, un estado o un valor, que no prueba lo que se afirma de ella
```

Lo que no está en esa lista es una nota: nombres, comentarios, estilo, una duplicación barata,
la redacción, lo que es de gusto.

### Quién pone la etiqueta

- `review-unit` trae la suya —`bloqueo`, con su condición de cierre, o `nota`—. Cópiala sin
  rebajarla: solo cambia de dueño, abajo, un fallo que no escribió esta unidad. Subirla, sí: una
  `nota` que dice que algo no cumple un criterio o una regla que la unidad cita es «un criterio sin
  cumplir», la llame como la llame. Sus líneas
  `pendiente — <qué> — <por qué>` van a `result.txt` con el prefijo `pendiente:` y al resumen;
  no abren vuelta.
- Lo que `/security-review` informa en lo que esta unidad escribió es siempre un bloqueo. Lo
  que descartó por puntuación: si es de una clase grave —inyección, autenticación o permisos,
  secretos, datos de otro usuario—, es un bloqueo igual, y si el contexto que tú tienes lo
  desmiente —el fichero no se monta, la entrada no llega de fuera—, lo discutes (abajo); lo
  demás, nota. Si su informe dice que corrió sin la skill, sus hallazgos van igual, y además
  una línea `pendiente:` que lo diga, y al resumen.
- `/code-review` no trae etiqueta. Pónsela tú con la lista, y solo con ella: un fallo de
  corrección en una ruta de la unidad, con un caso concreto que lo dispara, casi siempre cae en
  «un criterio sin cumplir», «el dato que no cuadra» o «un fallo que el código se traga»; una
  vulnerabilidad en lo que esta unidad escribió es «la seguridad». Y escríbele su condición de
  cierre: el test que fallaría sin el arreglo.
- `/fit-unit`: cada `no encaja` trae su línea de la lista cerrada en «dónde cae»; cópiala
  cotejándola con la lista, y lo compartido a medias es nota. Lo que no pudo comparar —una vecina sin construir, un valor sin firmada que lo saque— no es
  «encaja»: `pendiente:`, y al resumen, como los de `review-unit`. Una pregunta que resultó ser
  producto sin decidir se decide aquí, con `decidir.md`, y deja su línea `decisión:` detrás de
  las `bloqueo:`, donde la mira `cierre` —si dice `derivada`, antes la pregunta de «Cada
  `derivada` tuya»—; si la respuesta cambia lo que la unidad tiene que
  hacer, es «un criterio sin cumplir».
- Un hallazgo en un fichero que esta unidad no tocó, o en líneas que ya estaban en uno que
  tocó —un fallo antiguo de un fichero compartido al que añadió una línea—, no se arregla aquí,
  lo traiga quien lo traiga: nota, con el ID de la unidad dueña si se sabe. Salvo que el cambio
  de esta unidad lo haga alcanzable: entonces es suyo.

### Cómo se escribe

```
   bloqueo: <revisor> — <qué> — <fichero:línea> — cierra cuando: <el hecho observable> — abierto
            y al arreglarlo, al final: — arreglado: <el test que lo cierra, fichero:línea> — antes, en rojo
   hallazgo: <revisor> — <qué> — <fichero:línea> — nota
```

**Quien construye no descarta un bloqueo.** Si crees que es falso, no lo borres ni lo rebajes:
déjalo escrito y añade `— discutido: <lo que lo desmiente, con su fichero:línea o la salida de
una orden>`. Lo juzga `cierre`, que no lo construyó ni lo encontró.

---

## Arreglar (paso 8)

Antes de tocar nada, el cursor: `fase: arreglar` y la `vuelta:` que empieza, que desde ahí
cuenta como gastada.

Cada bloqueo abierto se cierra con un test: primero el que lo reproduce, **corrido y visto en rojo
por lo que dice el bloqueo**; después, el arreglo que lo pone en verde. Anótalo en su línea, `— antes,
en rojo`. Si su `cierra cuando:` nombra varios casos, cada uno lleva su aserción, vista caer. Es lo
primero que mira `cierre`, y lo que más segundas vueltas abre: un arreglo bueno con un test que
pasaría igual sin él.

Si el arreglo llegó antes que el test, o lo que faltaba era solo el test, míralo caer rompiendo un
momento la línea que prueba: a mano, con `Edit`, y otra vez en su sitio. Nunca con git, que el código
de la unidad está sin commitear y apartaría el fichero entero. Y antes, en el cursor, `paso: rota a
propósito <fichero:línea> — decía: <la línea>`: si la sesión muere ahí, es lo único que lo dice, y al
retomar lo primero es reponerla. Una migración ya aplicada no se deshace para esto.

Uno de evidencia se cierra produciendo la que faltaba; uno de papeles, con su marca. Cada uno, con
los tres intentos de `SKILL.md`.

```
   ¿arreglarlo cambia lo que afirma la evidencia de otra unidad?
   no →  arréglalo aquí y corre los tests de la otra unidad
   sí, y la otra lleva ésta en su `after`, directa o indirectamente
      →  arréglalo aquí y retírale la prueba (retirar-prueba.md): se rehace después, sobre lo
         que ésta deja. No la esperes: ella no entra sin tu firma, y ninguna de las dos
         volvería
   sí, y no depende de ésta
      →  no lo arregles aquí: bloquea ésta diciendo qué se rompió y dónde, y retírale la
         prueba a la otra. Arreglar lo que afirma es su propio /build-unit. Así una cascada
         termina siempre en un salto
```

Y en la misma vuelta, antes de pedir el cierre:

1. la suite entera, con la salida a `evidence/<ID>/suite-vuelta-<n>.log`, sin pisar la del
   paso 4; y el lint y el build, que un arreglo también los rompe;
2. la prueba en vivo de lo que cambió en lo que se ve o se guarda: los criterios, los estados y
   lo provocado que ese cambio alcanza, con `anystack:validate-runtime` sobre el runtime recargado con
   el código nuevo. Si solo cambiaron tests, nombres o comentarios, no hace falta;
3. la costura, si se tocó algo compartido: la comparación de `/fit-unit` para ese dato. En una
   reconstrucción acotada, mira antes el código compartido: si lo toca por primera vez, su línea
   `con costura:` (`retirar-prueba.md` §Rehacer) y `/fit-unit` con las firmadas que lo usan.

Sustituye la evidencia que este arreglo deja vieja por la nueva, y di en `result.txt` cuál. La
vuelta acaba en verde, o la unidad se bloquea: no pidas el cierre con la suite en rojo.

- **El arreglo nunca debilita ni borra el test o la aserción que cazó el problema.** Si un
  revisor dijo que un test no comprueba nada, haz que compruebe.
- Si arreglarlo pide rediseñar —otra forma del dato, otro reparto de capas, otra regla—, no
  iteres: bloqueada, con ese punto.
- Cada decisión de producto tomada al arreglar —una regla que resultó estar mal— deja su línea
  `decisión:` en `result.txt`, con su `DEC-nnn` si la hereda otra unidad: es lo único de la
  vuelta que nadie más ha mirado, y así queda a la vista de `cierre`. Si dice `derivada`, antes
  de pedir el cierre hazle la pregunta de «Cada `derivada` tuya», arriba.
- Solo los bloqueos. Lo que toques sin que un bloqueo lo pida no lo ha mirado nadie ni lo va a
  mirar `cierre`.

---

## Cierre (paso 9)

Escribe `fase: cierre` en el cursor y lanza `anystack:cierre` con el ID. Cuando vuelva:

- Guarda su respuesta tal cual en `revisiones/cierre-<n>.md`, con `n` el siguiente al último
  que haya en `revisiones/`.
- Pon su veredicto, tal como lo devuelve, al final de cada línea `bloqueo:`: `cerrado`;
  `cerrado (desmentido)` —un discutido que da por desmentido: cuenta como cerrado, y `/retro`
  cuenta los desmentidos—; `abierto`, que entra en la siguiente vuelta como cualquier otro; o
  `apunte`, que cambias por `cerrado` en cuanto otro cierre dice que ya está puesto.
- **Un `apunte` no es un bloqueo.** Lo que le falta es una etiqueta, una marca, una entrada o una
  línea en `result.txt` o en `DECISIONS.md` —una `derivada` que es juicio, un `irreversible: true`,
  un rojo esperado sin apuntar—, no código, ni un test, ni una regla. Corrígelos ahora, todos a la
  vez; no gastan vuelta y no bloquean la unidad. Si no queda ningún bloqueo abierto, otro
  `anystack:cierre` con el ID y la palabra «apuntes» mira solo ésos, y su respuesta va a
  `revisiones/cierre-<n>-apuntes.md`; si queda alguno abierto y otra vuelta, los mira el cierre de
  esa vuelta. Uno que siga mal en ese segundo cierre cuenta ya como un bloqueo abierto.

Su veredicto no se recurre. Con él, y sin apuntes por corregir:

```
   todos cerrados, y la suite en verde     →  paso 10; o el 6, si en `revisiones/` no hay un
                                              review-unit.md suelto: le toca evaluarse otra vez
   todos cerrados, pero la suite no está   →  cuenta como un bloqueo abierto más, y sigue la
   en verde o un test se debilitó              fila que toque de abajo
   queda alguno abierto, y era la vuelta 1 →  vuelta 2: otra vez 8 y 9, solo con los abiertos,
                                              y con otro `cierre`
   queda alguno abierto tras la vuelta 2,  →  bloqueada, con ésos como razón
   o tras la de una retomada
```

Una retomada que se evaluó otra vez (`bloquear.md` §Retomar), o una que volvió a `leer` a media obra
(`SKILL.md` §El cursor), tiene de nuevo dos vueltas, las dos
siguientes a la última gastada: la primera de ellas cuenta aquí como la 1, y la otra, como la 2.
