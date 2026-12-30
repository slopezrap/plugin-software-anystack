# /build-unit — construir, capa a capa (paso 3)

Lo abre el paso 3, y vale igual para el código que escribe un arreglo del paso 8. Es lo que cada
capa tiene que llevar para que la revisión no lo devuelva y la siguiente unidad pueda apoyarse
en ella.

**Índice**, en este orden: módulos y su tamaño · lo compartido, restricciones y secretos · estados de
pantalla, datos falsos y tokens · lo que genera dato · listas sobre lenguaje libre · la suite sin modelo ·
bloque de agentes · conjunto de referencia · el reloj · el esqueleto y las reglas de cada zona.

- **Cada capa, en su propio módulo**: el dominio, separado de los adaptadores y nunca dentro
  del manejador de la API ni del componente. Antes de abrir cada capa, vuelve a buscar qué
  existe ya, ahora por lo que hace y no por el nombre que le darías tú.
- **Módulos cortos y acíclicos**: evita ficheros monolíticos de 1.000–2.000 líneas o funciones de
  cientos de líneas; cuando un motor, una transformación, un repositorio o una pantalla crece,
  repártelo en submódulos cohesivos (~150–350 líneas) con dependencias en un solo sentido y su
  propio fichero de tests por capa o submódulo —así se lee, se revisa, se arregla y se reutiliza
  sin tocar todo a la vez—. Lo que se parte es lo que mezcla responsabilidades, no lo largo: lo
  declarativo —un esquema de tablas, un catálogo de textos, una hoja de muestras— no se parte por
  su tamaño. Al rehacer una unidad, parte así sus propios ficheros que lo pidan; los de otras
  unidades los parte la higiene, sin cambiar lo que hacen. Donde la visibilidad es del fichero o
  del módulo —en Dart, por ejemplo, `_algo` es privado de su biblioteca—, corta por donde no haya
  que hacer público lo interno solo para partir: bibliotecas o módulos pequeños, con lo interno
  en la parte privada del paquete (en Dart, `lib/src/`), no ficheros `part`, que su equipo no
  recomienda salvo para código generado (dart.dev, «Creating packages»). Si no hay ese corte, no
  partas: una API pública de más es otra forma de mezclar.
- Lo compartido que reutilices no lo vuelves a probar ni lo sustituyes por una simulación: lo
  tuyo es la costura —lees el campo que declara como salida, su modo de fallo aparece entre tus
  estados, y el `BD == API == pantalla` de ese campo—.
- Las restricciones y los índices que la regla del dato exige, no solo la columna; la entrada
  validada en cada frontera; ni un secreto en el código; registros que ayuden a verificar, nunca
  con un dato privado. Y piensa en donde va a vivir: el permiso, la variable o el rol que allí
  existen o faltan.
- Cada estado de `ui_states` existe en el código y tiene su test, que lo nombra si ningún
  criterio lo cubre. Si hay un componente compartido para esos estados, úsalo para todos, no
  para alguno; si te apartas, dilo en el fichero de la unidad, con su porqué.
- Nada de datos falsos, respuestas de demostración ni rutas que solo funcionan con
  simulaciones: el dato sale del almacén por su API real.
- Colores, tipografía y espaciado, de la fuente de tokens que nombra `ARM-6`. Lo que el diseño
  no contrata —cómo se mueve y cómo responde— lo rellenan las skills de diseño que el stack deja
  encendidas; estructura, estados y controles siguen saliendo del `design_ref`.
- Lo que genere dato —migración, semilla, relleno— se puede correr dos veces sin duplicar: si
  la sesión muere a mitad, la siguiente lo vuelve a correr. Una migración que cambia una tabla
  con datos trae su vuelta atrás, o una decisión que diga por qué no.
- Una lista o expresión a mano que decide sobre lenguaje libre, con arnés de agentes en el
  producto, es candidata a motor: escríbela como pide su fichero, y anótala en `DECISIONS.md`
  con el `trip_wire` «la lista vuelve a crecer».
- **La suite no llama a un modelo**: los tests prueban en seco lo que decide el código, y lo
  que solo el modelo hace cierto lo prueba la evaluación de su motor
  (`.claude/rules/engines-pipelines.md`).
- **Un bloque de agentes (`BLQ-*`)** se escribe sobre el núcleo que dice su `AGT-*`, sin tocarlo: sus agentes,
  como dice su fila de `AGT-*`, sus instrucciones y su verificador, con la prueba en seco de lo que rechaza el código. Quien revisa va
  en la misma unidad que quien hace.
- **El conjunto de referencia de un motor con modelo, o de un bloque, no lo escribes tú**: te examinarías a ti
  mismo. Si su `de_partida` dice `persona`, son los casos que trae; si no los trae, o dice
  `agente`, antes de escribir el motor lanza un agente `general-purpose` con este encargo y
  nada más:

  > Lee entero `blueprint/compartido/<ENG-… o BLQ-…>.md` —o la sección «Lo propio» de
  > `blueprint/unidades/<ID>-….md`—, lo que nombre su `uses`, `blueprint/PRODUCT.md` y
  > `blueprint/ORIGINAL.md`. No abras código, ni instrucciones de ningún agente, ni
  > `evidence/`. Escribe el conjunto de partida de ese motor o bloque: por cada regla, cada criterio de
  > su rúbrica, su resultado por defecto y cada borde que declara, al menos un caso —la
  > entrada, la salida de referencia con la forma de su `esquema_de_salida`, y la línea escrita
  > de la que sale esa referencia, con su `fichero:línea`—. Si la respuesta correcta de un
  > caso no se sigue de una línea escrita, no lo escribas: ponlo al final, bajo «sin
  > referencia», con lo que habría que preguntarle a una persona. Tu respuesta final es el
  > conjunto, y nada más.

  Guarda su respuesta tal cual en `evidence/<ID>/conjunto-de-partida.md` y pásala al
  `conjunto_de_referencia` sin cambiar una entrada ni una referencia, cada caso marcado
  `provisional`. Ni entonces ni al arreglar tocas un caso: si crees que uno está mal, es un
  hecho o una intención, y va por `decidir.md` §5, a la vista. Lo «sin referencia», a
  `pendiente:`. Una persona los confirma o corrige en la pantalla de revisión, cuando exista, o con sus primeras
  aprobaciones, si `de_partida` lo dice.
  Si `evidence/<ID>/conjunto-de-partida.md` ya existe, no lo relances. En una reconstrucción el
  conjunto no se rehace: copia ese fichero de `history/<ID>/<la fecha más reciente>/` a la
  carpeta nueva; si cambió una regla del motor, el mismo encargo solo para ella, y su respuesta
  se añade debajo y al conjunto, provisional.
- **El reloj del producto**, si `obra/stack.md` dice que su orden «la construye la primera unidad
  que decide con la hora» y un criterio de ésta decide con la hora del servidor o de la app —un
  plazo, una caducidad, una cuota, un horario, la espera de un reintento; no una marca de hora ni
  una línea de registro—: lo construyes ahora. Lo que decide con la hora la lee de él y espera con
  él —un núcleo puro la recibe por parámetro—; su orden corre aparte, como dice su comentario en
  `stack.md`; y un test con la configuración de producción prueba que allí no arranca movido. Y los
  tests, con el mismo reloj: una fecha escrita a mano junto a la hora de verdad pasa hoy y falla
  dentro de un mes, cuando nadie la mira. La orden la pones ya en «Órdenes canónicas»
  —`validate-runtime` la lee de ahí en el paso 5—, y se commitea con la unidad, en el paso 10.
- Si el proyecto no existe, esta unidad crea el esqueleto, solo lo que ella necesita, en las
  carpetas que fijó `/init-build`.
- Si al escribir tests, un motor o un flujo sus reglas —`.claude/rules/testing.md`,
  `engines-pipelines.md`— no se cargaron solas, ábrelas con `Read` y deja `pendiente:` con el
  glob que no casa. **Esta skill no escribe en `.claude/`**: es la configuración de la
  persona; lo que aprende va a `obra/`.

**Al cerrar la última capa, antes del paso 4**, mira dónde se cita cada criterio, con su fichero
—sin salida, en ningún sitio—:

```
   git grep --untracked -o -w -E '<ID> AC[0-9]+((,| y) AC[0-9]+)*' \
            -- ':^blueprint' ':^evidence' ':^history'
```

Es una ayuda para leer, no un veredicto: solo dice que la cita existe, y si el test afirma el
criterio lo juzga `review-unit`. Léelos juntos ahora, el criterio entero al lado de su test: cada
entrada, cada número, cada caso y cada «si…» que nombra lleva su aserción. Uno probado a medias es
de lo que más bloquea. Por cada criterio vivo —no uno «anulado»; en una reconstrucción, también los
que no se rehacen— sin cita en un test —un comentario en el código o una orden de `obra/` no
cuentan—: si ya lo prueba un test —lo cite de otra forma o no—, añade `<ID> AC<n>` a su título, sin
test nuevo; si solo puede probarlo una orden de `obra/` o la corrida del paso 4, su línea `correr:`
lo dirá —`AC<n>: <orden> → exit=<código> (<log>)`—, y lo juzga `review-unit`; si no, escribe ahora
su test, que lo cite como pide `SKILL.md` §3, y míralo en rojo una vez (`.claude/rules/testing.md`).
