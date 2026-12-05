# La batería declarada

La leen las skills que provocan algo, cada una con su alcance: `/build-unit` al probar,
`/fit-unit`, `/design-ref` y `/audit-product`. El agente `validate-runtime` la recibe ya
derivada.

La batería no se escribe: se deriva. Ya está en el blueprint, en el idioma del producto. Cada
error dice cuándo ocurre —que es cómo se provoca— y qué no puede pasar; cada entidad lista sus
transiciones prohibidas con su error; cada permiso dice quién no puede.

## Las tres reglas que la mantienen honesta

```
   1. SOLO LO DECLARADO   si no está escrito, no está en la batería. Un borde que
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
   Cuándo ocurre     → cómo lo provocas. Es el guion, no una pista
   Qué se ve         → qué tiene que ver el usuario
   Qué responde      → el código, la línea del registro, y si persiste algo o nada
   Qué no pasa       → lo que no puede ocurrir: enseñar una traza, vaciar el
                       formulario, reintentar sin fin. Se comprueba mirando
```

Las tres primeras se ven al provocarlo. La cuarta es la que nadie mira y suele ser la que duele.

**Una entidad (`DOM-*`): sus transiciones prohibidas son casos negativos con la aserción dentro.**

- Cada `TP-n` lleva su tipo de error: intenta la transición y comprueba que se rechaza con un
  error de ese tipo, y con el `ERR-n` que la unidad declara para ella, no con otro y no en
  silencio.
- «A la vez y a destiempo»: dos acciones sobre lo mismo a la vez, y el cliente atrasado o sin
  conexión. Están declaradas con su regla; ejercítalas.
- Una transición prohibida que el código permite es un defecto aunque todo lo demás funcione.

**Un permiso (`PERM-n`): quién no puede.**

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
  final. Y que la clave la impone el esquema —una restricción única real—.
- Paginación: con más de dos veces el tamaño de lote —tres lotes como mínimo; la corrida puede
  bajar el tamaño para que sean pocos registros—. Con la semilla mínima todo cabe en un lote, y
  el corte entre dos, que es donde se pierde o se repite un registro, no se ejercita nunca.
- Orden, reproceso y relleno, si están declarados.
- Reintentos y cola muerta, siempre que la política no sea `ninguna`: con su
  `como_provocar_un_fallo`, un fallo que se recupera y otro que no, y lo que agota los intentos
  aterriza en el almacén, no en la configuración. Sin esa línea no se salta: la unidad se
  bloquea. Y el fallo, dentro de un lote sano: un registro roto entre buenos —los buenos se
  guardan, el roto reintenta y acaba en la cola muerta—. Un lote que falla entero no distingue
  «aísla el registro» de «tira el lote».
- Frescura y volumen: contra el número declarado. Si lo declarado es prosa, no hay batería: hay
  un número sin fijar. Fíjalo desde la finalidad, con su `trip_wire`, antes de dar nada por
  medido; si no hay con qué, «sin medir» es una respuesta honesta y un número inventado no.

**Un motor (`ENG-*`)**: precedencia y conflictos, el resultado por defecto, sus casos de borde,
sus invariantes, y qué hace al fallar. Si promete determinismo, la misma entrada dos veces da lo
mismo; si promete explicar su decisión, la traza nombra la regla que ganó. Si declara un conjunto de referencia con umbral, córrelo:
su prueba no es que una llamada salga bien, es la evaluación en el umbral o por encima.

**El arnés (`AGT-*`), sobre todo motor con modelo** — sale de sus guardas, de lo que cierra del
framework de agentes y de los destinos de su catálogo:

- El perímetro: las herramientas ligadas al modelo en el agente en ejecución —el principal y
  cada subagente—, comparadas con lo declarado. Declarado es: las `herramientas` del motor, lo
  que el arnés mantiene del framework para su patrón, y la del esquema de salida si su salida
  estructurada pasa por una; cada subagente, con su lista, no la del padre. Una de más es un
  defecto.
- El límite: baja los pasos, las llamadas o el presupuesto de esa ejecución. Tiene que acabar
  en la alternativa del motor, con su motivo, no en una excepción.
- El contenido es dato, si la guarda está declarada: una entrada real con una instrucción
  dentro. El artefacto no cambia y no se alcanza ningún destino fuera de la lista.
- El destino: pídele a una herramienta uno que el catálogo no lista; se niega.
- El bucle de evaluación, en la unidad que lo cierra: el veredicto del juez queda guardado y
  los dos proveedores se leen de la traza, y son distintos; una persona corrige un caso con una
  referencia que la versión actual suspende, y el caso entra al conjunto con esa etiqueta; la
  compuerta se pone en rojo nombrando ese caso; después se retira por su estado. Y la salud del
  juez: con su `se_reabre_en` bajado a cero en ese entorno, una corrección basta para que todo
  lo juzgado vaya a una persona.

**Los estados de pantalla** ya los cubre la prueba en vivo de cada unidad contra su diseño. No
se repiten aquí, salvo que ese diseño haya cambiado: entonces son de `/design-ref`.

## Cómo se ejecuta

- En el runtime que ya esté vivo. A `validate-runtime` se le pasa el asidero, no la orden de
  arranque: un segundo arranque reconstruye la app entera.
- Provocando de verdad. Un error que se «comprueba» leyendo el código que lo contempla no se ha
  comprobado.
- Y lo que el error deja detrás cuenta: la consola, el registro del servidor y el almacén.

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
                            entero, en la unidad que lo trae; y el bucle de
                            evaluación, en la unidad que lo cierra. Es el momento
                            más barato: aún no está firmada

   /fit-unit                los de la costura: qué pasa al andar el tramo cuando la
                            pantalla anterior deja el dato vacío, a medias o
                            caducado, y la transición prohibida que cruza dos pantallas

   /design-ref              en lo rediseñado, los estados y errores visibles que un
                            rediseño puede haber perdido

   /audit-product           la batería entera, y sobre todo lo que no cita ninguna
                            unidad: declarado por una persona y jamás provocado. En
                            su repaso, solo lo que nombre la pasada anterior
```
