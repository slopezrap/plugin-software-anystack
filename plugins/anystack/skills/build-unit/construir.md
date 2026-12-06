# /build-unit — construir, capa a capa (paso 3)

Lo abre el paso 3, y vale igual para el código que escribe un arreglo del paso 8. Es lo que cada
capa tiene que llevar para que la revisión no lo devuelva y la siguiente unidad pueda apoyarse
en ella.

- **Cada capa, en su propio módulo**: el dominio, separado de los adaptadores y nunca dentro
  del manejador de la API ni del componente. Antes de abrir cada capa, vuelve a buscar qué
  existe ya, ahora por lo que hace y no por el nombre que le darías tú.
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
- Si el proyecto no existe, esta unidad crea el esqueleto, solo lo que ella necesita, en las
  carpetas que fijó `/init-build`.
- Si al escribir tests, un motor o un flujo sus reglas —`.claude/rules/testing.md`,
  `engines-pipelines.md`— no se cargaron solas, ábrelas con `Read` y deja `pendiente:` con el
  glob que no casa. **Esta skill no escribe en `.claude/`**: pide permiso a una persona y
  pararía la oleada.
