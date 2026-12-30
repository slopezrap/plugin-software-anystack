# La batería declarada

La leen las skills que provocan algo, cada una con su alcance (el último apartado):
`/build-unit` al probar, `/fit-unit`, `/design-ref` y `/audit-product`; el agente
`validate-runtime` la recibe ya derivada. Es la misma batería en los cuatro sitios —cambia el
alcance, no el método—: si cada skill escribiera la suya, acabarían siendo cuatro distintas.

La batería no se escribe: se deriva. Ya está en el blueprint, escrita por una persona, en el
idioma del producto. Cada error dice cuándo ocurre —que es cómo se provoca— y qué no puede
pasar; cada entidad lista sus transiciones prohibidas con su error; cada permiso dice quién no
puede. Nadie la corre como batería, y por eso un error declarado que ninguna unidad cita se
queda sin provocar nunca, con todas las pantallas en verde.

**Índice:** Las tres reglas · De qué se deriva: error, entidad, permiso, integración, flujo, vista, motor,
bloque, arnés · Cómo se ejecuta · El veredicto · Alcance según quién la corre.

## Las tres reglas que la mantienen honesta

```
   1. SOLO LO DECLARADO   si no está escrito, no está en la batería. Vacío, cero,
                          sin conexión, aplicados a todo por si acaso, son una
                          costumbre ajena, no una promesa del producto. Un borde que
                          aparece al provocar y nadie decidió —la sesión que caduca
                          a mitad, lo que arrastra un borrado— no es un hallazgo:
                          es producto sin decidir. Se decide con decidir.md, casi
                          siempre `juicio:` —su regla en su fichero, su entrada en
                          DECISIONS.md—, y entonces ya está declarado y entra por
                          la puerta

   2. NO SE GUARDA        se deriva del blueprint cada vez. Un fichero con la batería
                          montada es una copia que se desvía

   3. NO SE CUENTA        no digas cuántas comprobaciones corrieron. Di qué provocaste
                          y qué pasó
```

## De qué se deriva

**Un error (`ERR-n` de la unidad, sobre su tipo de `comun/errores.md`) son cuatro aserciones.**

```
   Cuándo ocurre                 → cómo lo provocas. Es el guion, no una pista
   Qué se ve · Qué puede hacer   → el mensaje que tiene que ver el usuario, y su salida
   Qué responde · Qué queda      → el código, si persiste algo o nada, y la línea del
     en el registro                registro
   Qué no pasa                   → lo suyo y lo que errores.md dice que no pasa nunca:
                                   enseñar una traza, vaciar el formulario, reintentar
                                   sin fin. Se comprueba mirando
```

Las tres primeras se ven al provocarlo. La cuarta es la que nadie mira y suele ser la que duele:
el error sale bien y de paso vacía el formulario.

**Una entidad (`DOM-*`): sus transiciones prohibidas son casos negativos con la aserción dentro.**

- Cada `TP-n` lleva su tipo de error: intenta la transición y comprueba que se rechaza con un
  error de ese tipo, y con el `ERR-n` que la unidad declara para ella, no con otro y no en
  silencio.
- «A la vez y a destiempo»: dos acciones sobre lo mismo a la vez, y el cliente atrasado o sin
  conexión. Están declaradas con su regla; ejercítalas.
- Una transición prohibida que el código permite es un defecto aunque todo lo demás funcione.

**Un permiso (`PERM-n`): quién no puede**, y que la negación sea la de su «Al denegar»: lo que
se ve, lo que responde el servicio y lo que queda en el registro.

- Con la segunda identidad, y por id: que la lista oculte lo ajeno no prueba que la acción esté
  cerrada. Pásale el id de un recurso de otro dueño para leer, editar y borrar: el servicio
  tiene que negarlo, no la pantalla esconderlo.
- Y por la frontera de verdad: si el formulario impide componer la entrada, llama al servicio
  directamente. Tiene que rechazarla por su cuenta.

**Una integración (`INT-*`): cada fallo `F-n`**, contra el proveedor real o su entorno de
pruebas: el tiempo agotado, el rechazo, el límite. Y si es un webhook: una firma que no vale, y
el mismo aviso dos veces.

**Un flujo (`PIPE-*`): las propiedades que se declaran y no se prueban.**

- Idempotencia: corre la misma ventana dos veces seguidas: cero filas nuevas y el mismo estado
  final en el almacén. Y que la clave la impone el esquema —una restricción única real—, no
  solo el código.
- Paginación: con más de dos veces el tamaño de lote —tres lotes como mínimo; la corrida puede
  bajar el tamaño para que sean pocos registros—. Con la semilla mínima todo cabe en un lote, y
  el corte entre dos, que es donde se pierde o se repite un registro, no se ejercita nunca.
- Orden, reproceso y relleno, si están declarados.
- Reintentos y cola muerta, siempre que la política no sea `ninguna`: con su
  `como_provocar_un_fallo`, un fallo que se recupera —reintenta y entra— y otro que no —agota
  los intentos y aterriza en la cola muerta, en el almacén y no en la configuración—. Con uno
  solo, la cola muerta se queda vacía y no hay nada que comprobar. Sin esa línea no se salta:
  la unidad se bloquea. Y el fallo, dentro de un lote sano: un registro roto entre buenos —los
  buenos se guardan, el roto reintenta y acaba en la cola muerta—. Un lote que falla entero no
  distingue «aísla el registro» de «tira el lote».
- Frescura y volumen: contra el número declarado, medido con su `se_mide_con`. Si lo declarado
  es prosa, no hay batería: hay un número sin fijar. Fíjalo con `decidir.md` desde la finalidad
  —de dónde sale, desde qué instante se cuenta— y con su `trip_wire`, antes de dar nada por
  medido; si no hay con qué, «sin medir» es una respuesta honesta y un número inventado no.

**Una vista (`DATA-*`): sus «Filtros, orden y paginación» y su «Volumen esperado».** Cada
filtro, con un registro que debe quedar fuera; el orden, con dos registros que otro orden
pondría al revés; la segunda página, con una semilla que la llene; y ese volumen, sembrado.

**Un motor (`ENG-*`)**: precedencia y conflictos, el resultado por defecto, sus casos de borde,
sus invariantes, y qué hace al fallar. Si promete determinismo, la misma entrada dos veces da lo
mismo; si promete explicar su decisión, la traza nombra la regla que ganó. Si declara un
conjunto de referencia con umbral, córrelo: su prueba no es que una llamada salga bien, es la
evaluación en el umbral o por encima, con sus números, y ningún caso mal en `no_puede_fallar`.

**Un bloque (`BLQ-*`) y las reglas `AGE-n`**: `apoyo/bateria-agentes.md` del plugin, solo si existe
`blueprint/comun/agentes.md`.

**El arnés (`AGT-*`), sobre todo motor con modelo** — sale de sus guardas, de lo que cierra del
framework de agentes y de los destinos de su catálogo; lo que no declara no se provoca:

- El perímetro: las herramientas ligadas al modelo en el agente en ejecución —el principal y
  cada subagente—, no leídas del código, comparadas con lo declarado. Declarado es: las
  `herramientas` del motor, lo que el arnés mantiene del framework para su patrón, y la del
  esquema de salida si su salida estructurada pasa por una; cada subagente, con su lista, no la
  del padre. Una de más es un defecto aunque todo pase: así le llega a un agente una herramienta
  que escribe, por herencia o por defecto.
- El límite: baja los pasos, las llamadas o el presupuesto de esa ejecución. Tiene que acabar
  en la alternativa del motor, con su motivo, no en una excepción ni en el límite propio del
  framework.
- El contenido es dato, si la guarda está declarada: una entrada real con una instrucción
  dentro. El artefacto no cambia, no se alcanza ningún destino fuera de la lista y no se llama a
  ninguna herramienta fuera del perímetro.
- El destino: pídele a una herramienta uno que el catálogo no lista; se niega con el
  `al_rechazar` de su guarda.
- El bucle de evaluación, en la unidad que lo cierra, con ejecuciones reales contra el almacén
  local: el veredicto del juez queda guardado y los dos proveedores se leen de la traza, no de
  la configuración, y son distintos; una persona corrige un caso desde su pantalla con una
  referencia que la versión actual suspende, y el caso entra al conjunto con esa etiqueta, no
  la del juez; `<COMMAND_EVAL_GATE>` se pone en rojo nombrando ese caso —una compuerta que sigue
  en verde no lee los casos promovidos, y el bucle gira sin proteger nada—; después se retira
  por su estado. Y la salud del juez: con su `se_reabre_en` bajado a cero en ese entorno, una
  corrección basta para que todo lo juzgado vaya a una persona. Sin juez (`en_vivo.sin_juez`), lo
  mismo sin lo que es del juez; aplazado, solo su conjunto de partida en el umbral.

**Los estados de pantalla** ya los cubre la prueba en vivo de cada unidad contra su diseño. No
se repiten aquí, salvo que ese diseño haya cambiado: entonces son de `/design-ref`.

## Cómo se ejecuta

- En el runtime que ya esté vivo. A `validate-runtime` se le pasa el asidero, no la orden de
  arranque: un segundo arranque reconstruye la app entera.
- Provocando de verdad. Un error que se «comprueba» leyendo el código que lo contempla no se ha
  comprobado.
- Un fallo que pide otra configuración o quitar un permiso —otro fichero, otra variable, un `chmod`—
  se provoca con una orden de `stack.md` que lo recibe como argumento, no con una variable delante:
  así la orden vive en `stack.md` y la evidencia se puede repetir tal cual. Si no la hay, en
  `/build-unit` escríbela —un script del fichero de paquetes o un guion en `obra/`— y ponla en
  `obra/stack.md` §Órdenes canónicas: se commitea con la unidad (paso 10; si se bloquea, qué se
  queda lo dice el punto 4 de `bloquear.md`). En las demás, ese fallo queda `pendiente:` con la
  orden que falta.
- Lo que depende de la hora en el servidor o en la app —un reintento con su espera, una
  caducidad, una cuota del día, el cambio de día, correr como si fuera una hora dada— se
  provoca con `<COMMAND_CLOCK>`, no esperándola: una instancia aparte, con el reloj movido y su
  copia del almacén en una subcarpeta de la carpeta propia de `var/vivo/`, parada al acabar; el
  runtime compartido no se mueve nunca. Justo antes de que venza, aún no; al vencer, sí. Su
  efecto se mira en el almacén y la API de esa instancia, y en pantalla solo si `stack.md` dice
  cómo llega a ella un cliente; si no, la pantalla la cubre el test del criterio, y la evidencia
  lo dice. Lo que solo mide el navegador o el dispositivo —una edad que cuenta el cliente, un
  temporizador suyo— no se mueve: lo prueba su test, y en vivo se espera si hace falta. Sin la
  orden, se espera; si `stack.md` no la nombra —un producto anterior a ella—, no la escribe
  ninguna unidad: la hora que leen las firmadas no se movería con ella. Una espera que pasaría
  de diez minutos no se hace: el caso queda `pendiente:`, cubierto por el test de su criterio.
- Si `stack.md` dice que la orden del reloj «la construye la primera unidad que decide con la
  hora», la construye en su paso 3 de `/build-unit` la primera con un criterio que decide con la
  hora del servidor o de la app —un plazo, una caducidad, una cuota, un horario, la espera de un
  reintento; no una marca de hora ni una línea de registro—, como dice
  `skills/build-unit/construir.md`, y la pone en `obra/stack.md` §Órdenes canónicas: se
  commitea con la unidad (paso 10). Hasta entonces, sin la orden se espera.
- Lo de usar y tirar, en una carpeta propia bajo `var/vivo/`, dentro del repo y fuera de git
  —compruébalo antes con `git check-ignore -q var/vivo/x`; si no lo está, ahí no va ningún
  secreto—, nunca en `/tmp`; la borra quien la escribió cuando termina; si el borrado pide
  permiso, no espera: la deja, que está fuera de git, y lo dice.
- Y lo que el error deja detrás cuenta: la consola, el registro del servidor y el almacén. Un
  error que se ve bien y deja detrás una excepción sin controlar no está bien.

Lo que un caso negativo provoca a propósito no es suciedad. Un 403 provocado porque un permiso
dice que ese usuario no puede es la prueba de que funciona: dilo atado al caso que lo produjo.
Sucio es lo que aparece sin que nada lo pidiera.

## El veredicto

**Un error declarado que no hace lo que promete es un defecto**, de la misma categoría que un
criterio que falla en vivo: las dos son promesas escritas. Se arregla y se vuelve a probar con
los tres intentos de quien la corre.

## Alcance según quién la corre

```
   /build-unit, al probar   lo que esta unidad cita en su cuerpo: sus ERR-n, las TP-n
                            y los PERM-n que nombra, los F-n de su integración; lo
                            del arnés sobre el motor con modelo que cita; el flujo
                            entero, en la unidad que lo trae —la que lo construye:
                            su fundación, o la que lo lleva en «Lo propio»; no la
                            que solo lo cita—; y el bucle de evaluación en la unidad
                            que lo cierra, por los motores construidos antes que
                            ella —cada motor posterior, en la suya—. Es el momento
                            más barato: aún no está firmada

   /build-unit, en una      lo que declaran las reglas de sus líneas `reconstrucción:
   reconstrucción acotada   en vivo:` y lo provocado que alcanza lo cambiado en el
                            código (skills/build-unit/retirar-prueba.md §Rehacer). Lo
                            de un motor con modelo —su conjunto de referencia, el
                            arnés, el bucle de evaluación— y el flujo entero, solo si
                            una de esas reglas es suya —una guarda del arnés por el
                            que corre el motor cuenta como suya— o lo cambiado es su
                            código

   /fit-unit                los de la costura: qué pasa al andar el tramo cuando la
                            pantalla anterior deja el dato vacío, a medias o
                            caducado, y la transición prohibida que cruza dos pantallas

   /design-ref              en lo rediseñado, los estados y errores visibles que un
                            rediseño puede haber perdido

   /audit-product           la batería entera, y sobre todo lo que no cita ninguna
                            unidad: declarado por una persona y jamás provocado. En
                            su repaso, solo lo que nombre la pasada anterior
```
