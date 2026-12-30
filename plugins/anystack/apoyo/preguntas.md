# Las preguntas que contesta un blueprint completo

> Veinte apartados de preguntas; bajo cada título, en «Va a», el fichero y la sección donde
> va su respuesta. Las usan `/blueprint`, para preguntar lo que el documento no contesta y
> repartir lo que contesta, y `/audit-blueprint` (2f), para comprobar que cada una tiene su
> respuesta. Lo que su «Va a» manda a `/init-build` es técnico y no va al blueprint. Se le
> pueden dar también a otra herramienta para que redacte el documento de partida: lo que salga
> se baja con `/blueprint <ruta>`.

**Índice:** 1 producto · 2 arquitectura · 3 dominio · 4 aplicación · 5 lógica central · 6 recorridos ·
7 permisos · 8 estados · 9 errores · 10 integraciones · 11 datos · 12 motores · 13 agentes · 14 pipelines ·
15 interfaz · 16 shell · 17 casos de uso · 18 plan · 19 stack · 20 checklist.

## Para quien responda

Responde con ejemplos concretos. Cuando hables de datos, usa valores ficticios pero realistas.
Cuando hables de reglas, incluye un caso permitido y uno que debe rechazarse. Cuando haya varios
roles, explica las diferencias entre ellos.

Puedes responder por apartados, adjuntar un documento existente o describir el producto
libremente primero. Después se completan las preguntas que falten. Lo que se trae se guarda sin
editar en `blueprint/ORIGINAL.md`: sirve de contexto, pero las decisiones acaban repartidas en
los ficheros del blueprint.

## 1. Producto y alcance

> Va a: `PRODUCT.md`, de §1 a §13.

Explica el producto como se lo explicarías a la persona que lo va a usar:

- ¿Cómo se llama —si aún no tiene nombre, dilo— y qué problema concreto resuelve?
- ¿Quién lo usa? Para cada tipo de usuario, ¿qué objetivo persigue, qué sabe hacer hoy y qué limitaciones tiene?
- ¿Qué resultado observable debe obtener cada usuario al usarlo?
- ¿Qué hace que sea preferible a hacerlo manualmente o con una alternativa existente?
- ¿Qué capacidades deben estar sí o sí en la primera versión?
- ¿Qué queda expresamente fuera de la primera versión, aunque parezca útil?
- ¿Qué reglas de negocio no se pueden romper? Para cada una, describe por qué existe, cuándo se aplica, un ejemplo válido, uno inválido y cómo una persona comprobaría que se cumple.
- ¿Qué tono debe tener el producto? ¿Qué expresiones o formas de hablar deben evitarse? ¿Hay textos, avisos o términos que deban usarse siempre?
- ¿Qué restricciones legales, sectoriales, de privacidad, seguridad o accesibilidad existen? De cada norma, dónde se puede leer; la que nadie ha contrastado, dicha así.
- ¿Cómo se medirá que la primera versión ha tenido éxito?
- ¿Qué supuestos se están haciendo y cuáles son las dudas todavía abiertas?

## 2. Arquitectura y decisiones transversales

> Va a: lo de producto, a `PRODUCT.md`: los objetivos de calidad con su orden (§10), las restricciones (§9) y los riesgos de producto (§12). El aislamiento entre clientes, a `comun/reglas.md`, como un `CORE-n`. Lo difícil de revertir, a `DECISIONS.md`. Lo técnico no va al blueprint: se queda en `ORIGINAL.md` y lo baja `/init-build` a `obra/stack-infra.md` —lo que queda dentro y fuera del sistema, estrategia, bloques y escenarios, a «Arquitectura»; entornos, a «Despliegue y entornos»; operación, copias y riesgos técnicos, a «Operación»; registros, métricas, nivel de servicio y coste, a «Observabilidad, compromisos y presupuesto»—.

Describe el diseño técnico en términos de responsabilidades y consecuencias, no como una lista de tecnologías. Esta parte cumple la función de `arc42`: una forma estructurada de explicar la arquitectura, sus límites, decisiones, riesgos y cómo opera el sistema.

- ¿Cuáles son los objetivos de calidad más importantes: privacidad, disponibilidad, rapidez, trazabilidad, coste, facilidad de operación u otros? Ordénalos si entran en conflicto.
- ¿Qué restricciones son innegociables: tecnología impuesta, presupuesto, región, regulación, conexión intermitente, dispositivos, plazos o equipo disponible?
- ¿Qué queda dentro del sistema y qué sistemas, proveedores o equipos están fuera?
- ¿Cuál es la estrategia principal: aplicación web, móvil, API, procesos en segundo plano, eventos, automatizaciones o una combinación? ¿Por qué?
- ¿Cuáles son los grandes bloques del producto y qué responsabilidad tiene cada uno? Por ejemplo: interfaz, API, autenticación, lógica de negocio, almacenamiento, trabajos en segundo plano, observabilidad o integraciones.
- Describe los escenarios que más importan en ejecución: una operación normal, un fallo de proveedor, un pico de carga, una actualización de datos y una recuperación tras un error.
- ¿Dónde se ejecutará durante el piloto y cuál es el destino de producción? ¿Qué entornos habrá y cómo se promueven los cambios?
- ¿Cómo se separan clientes, organizaciones o cuentas? ¿Qué datos nunca pueden mezclarse?
- ¿Quién operará el sistema, cómo se harán copias de seguridad y cómo se probará una restauración?
- ¿Qué se registrará en logs, qué métricas y alertas habrá, qué nivel de servicio se espera y qué coste o volumen se considera aceptable?
- ¿Qué decisiones técnicas son difíciles de revertir? Para cada una, indica alternativas consideradas, la opción elegida, el motivo y su consecuencia.
- ¿Qué riesgos técnicos, operativos, de datos o de producto son relevantes? Indica impacto, probabilidad, mitigación y señal que avisaría de que el riesgo se ha materializado.

## 3. Conceptos y reglas de dominio

> Va a: `compartido/DOM-<entidad>.md` —o la sección «Lo propio» de su unidad—; las palabras prohibidas, a `PRODUCT.md` §8.

La lógica de dominio define el vocabulario y las reglas del negocio. No depende de la interfaz ni del framework: debe seguir siendo cierta aunque mañana cambie la tecnología o no exista pantalla.

- ¿Cuáles son los conceptos, entidades y términos del negocio? Define cada uno en lenguaje sencillo.
- ¿Qué nombres alternativos son ambiguos o no deben usarse?
- ¿Qué atributos tiene cada concepto, qué significan y cuáles son obligatorios?
- ¿Cómo se relacionan entre sí los conceptos? ¿Quién posee cada elemento?
- ¿Qué condiciones deben ser siempre verdaderas? Incluye contraejemplos que el sistema debe impedir.
- ¿Qué reglas afectan a fechas, zonas horarias, importes, unidades, redondeos, límites, cantidades o caducidades?

## 4. Lógica de aplicación

> Va a: cada acción, a su unidad: «Cómo ocurre», con su tabla «Lo que valida al entrar», y «Qué puede fallar»; cada consulta, a la tabla «Consultas que se van a hacer» del «Dato» de su `DOM-*`, o a su `DATA-*`.

La lógica de aplicación describe qué hace internamente el sistema para cumplir una acción o una operación. Separa los comandos que cambian algo de las consultas que solo leen información. No define el aspecto visual.

Para cada acción o consulta relevante, explica:

- Quién la inicia y qué evento la dispara.
- Qué datos recibe, cuáles son obligatorios y cómo se validan.
- Qué debe comprobar antes de actuar, incluidos permisos y estado actual.
- Qué pasos realiza en orden.
- Qué datos guarda, modifica o consulta; qué respuesta, evento, registro o aviso produce.
- Si debe ejecutarse como una única operación atómica.
- Si repetir la misma petición debe ser seguro o puede crear duplicados; si debe ser segura, qué identifica una repetición.
- Qué errores puede producir y cómo se recupera de cada uno.
- Qué debe quedar observable en datos, logs, API o interfaz.
- En las consultas, qué filtros, orden, paginación, visibilidad y política de caché necesita.

## 5. Lógica central especializada

> Va a: `comun/reglas.md`, un `CORE-n` por regla; un cálculo con un solo sitio, a su `ENG-*`.

La lógica central describe decisiones, cálculos o mecanismos especializados que no deben quedar dispersos por pantallas o acciones. Puede abarcar reglas globales de identidad, aislamiento, auditoría, tiempo, idempotencia, trazabilidad y consistencia.

- ¿Qué decisiones o cálculos importantes deben tener un único lugar de implementación?
- ¿Cuáles aplican a todo el producto, no solo a una pantalla?
- ¿Cómo se identifica al usuario autenticado y cómo se demuestra que nadie puede suplantar a otro usuario?
- Si existen organizaciones o clientes, ¿cómo se aísla cada uno en lecturas y escrituras?
- ¿Cuál es la fuente de hora y zona horaria para cada fecha de negocio?
- ¿Qué acciones críticas necesitan auditoría? Indica actor, recurso, acción, resultado y fecha que deben quedar registrados.
- ¿Qué operaciones repetibles necesitan una clave de idempotencia?
- ¿Qué debe registrarse para investigar un fallo sin exponer secretos ni datos privados?

## 6. Recorridos completos

> Va a: `compartido/JOUR-<recorrido>.md`.

Un recorrido representa la experiencia de principio a fin de una persona o de un actor del sistema. Conecta pantallas, acciones, cambios de estado, permisos, datos y errores.

Para cada recorrido importante, indica:

- Quién lo realiza, desde dónde empieza y qué quiere conseguir.
- Qué datos, permisos o contexto ya deben existir.
- Cada paso, con la pantalla o canal, acción, resultado esperado y datos que cambian o se muestran.
- Ramas alternativas: cancelación, datos vacíos, permiso denegado, error, pérdida de red, conflicto o abandono.
- Cómo termina con éxito y qué resultado queda persistido o visible.
- Qué debe pasar si se abandona a mitad de camino.
- Cómo se recorrerá y comprobará de extremo a extremo con datos reales.

## 7. Permisos y aislamiento

> Va a: `comun/acceso.md`.

La lógica de permisos define quién puede hacer qué, sobre qué recurso y bajo qué condición. Los permisos se aplican en el sistema, no solo ocultando botones.

- Lista los roles o tipos de actor.
- Para cada recurso importante, indica quién puede crear, leer, modificar, eliminar o ejecutar acciones.
- ¿Qué condición debe cumplirse para permitir una acción? Por ejemplo, propiedad, pertenencia a una organización, estado del recurso o aprobación previa.
- ¿Cuándo debe denegarse? Incluye casos de acceso a datos de otra persona u organización.
- ¿Qué ve la persona cuando se le deniega una acción y qué respuesta recibe la integración o API?
- ¿Qué intentos o acciones requieren registro de auditoría?
- Define, como mínimo, un caso permitido y otro denegado por cada permiso crítico.
- ¿Hay alguien sin cuenta que tenga algo suyo, como una conversación o un carrito? ¿Qué lo identifica, cuánto dura y qué pasa en otro dispositivo?

## 8. Estados, transiciones y concurrencia

> Va a: el «Ciclo de vida» del `DOM-*` de la entidad.

La lógica de estado describe los estados de entidades o procesos de la aplicación. No describe el ciclo de vida interno del orquestador.

- ¿Qué entidades o procesos cambian de estado?
- Para cada uno, ¿cuál es el estado inicial, cuáles son los estados finales y qué significa exactamente cada estado?
- ¿Qué eventos, actores o sistemas pueden moverlo de un estado a otro?
- ¿Qué condiciones deben cumplirse y qué efectos produce cada transición?
- ¿Qué transiciones deben prohibirse y qué error debe devolverse?
- ¿Qué estados se guardan y cuáles se muestran al usuario?
- Si dos personas o procesos modifican lo mismo a la vez, ¿qué debe pasar?
- ¿Cómo se comporta el sistema si el cliente está sin conexión, llega tarde o tiene información desactualizada?

## 9. Errores, recuperación y comunicación

> Va a: la forma común y los tipos, a `comun/errores.md`; cada error concreto, a «Qué puede fallar» de su unidad, como `ERR-n`.

La lógica de errores cubre fallos previsibles y su recuperación, tanto visibles como técnicos.

Para cada error relevante, describe:

- Qué condición lo provoca.
- Si es de validación, permiso, ausencia de datos, conflicto, red, servidor o integración externa.
- El mensaje claro que debe ver la persona, sin jerga ni trazas técnicas.
- Qué puede hacer para recuperarse: corregir, reintentar, volver, solicitar acceso o esperar.
- Qué respuesta estructurada debe recibir un cliente técnico o una API.
- Qué se registra, con qué severidad y sin qué datos sensibles.
- Si se conserva o revierte cualquier cambio parcial.
- Qué nunca debe ocurrir: perder datos introducidos, reintentar infinitamente, mostrar secretos o dejar información incoherente.

## 10. Integraciones y proveedores externos

> Va a: `compartido/INT-<sistema>.md`.

Describe cada sistema externo: APIs, webhooks, colas, correo, pagos, almacenamiento, analítica, mapas, modelos de IA u otros proveedores.

- ¿Qué sistema es, para qué se usa y en qué dirección fluye la información? Si aún no se sabe cuál, dilo, con lo que necesitas de él y quién puede contestarlo.
- ¿Qué la activa y qué datos entran y salen? Incluye campos necesarios, tipos lógicos y reglas.
- ¿Cómo se autentica? Nombra solo variables de entorno o mecanismos, nunca secretos reales.
- ¿Qué límite de tiempo se acepta y cómo se reintenta?
- ¿Cómo se evita procesar dos veces el mismo webhook, envío o petición?
- ¿Qué ocurre ante caída, respuesta inválida, demora, cuota agotada o resultado incompleto? ¿Hay modo degradado o alternativa?
- ¿Qué se persiste y qué se audita?
- ¿Qué logs, métricas e identificadores de correlación permiten diagnosticarlo?
- ¿Cómo se verificará: entorno sandbox, llamada real autorizada, contrato, logs o prueba alternativa justificada?

## 11. Datos, fuente de verdad y privacidad

> Va a: la sección «Dato» del `DOM-*`; una vista que cruza entidades, a su `DATA-*`; el camino de cada valor hasta la pantalla, a su `VU-n` en el «Contrato de valor único» del `DOM-*` y a «Lo que se ve» de la unidad que lo pinta.

Esta sección es esencial. Declara qué dato es canónico, cómo se genera y cómo llega a cada interfaz. La fuente de verdad nunca puede ser una constante local del cliente.

- ¿Cuál es el almacén canónico de cada dato: base de datos, documentos, eventos, estado persistido, ledger, sistema externo o archivos?
- Para cada entidad o conjunto de datos, ¿quién es propietario, cómo se crea, qué campos cambian, cuáles no y qué validaciones o restricciones tiene?
- ¿Qué consultas necesita el producto? Indica filtros, orden, paginación, permisos y el volumen esperado.
- ¿Qué índices, restricciones de unicidad o relaciones son necesarios para esas consultas y reglas?
- Para cada valor importante que se muestra, indica de dónde sale en el almacén, cómo llega por API, servicio o modelo de lectura y dónde se ve en web o móvil. Debe ser posible comprobar que es el mismo valor para el mismo contexto de usuario, organización y permiso.
- ¿Cómo se generan datos reales para desarrollo y verificación: migración, semilla, trabajo, escritura por API, acción de usuario, reproducción de eventos o transición de estado?
- ¿Qué escenarios reales deben poder crearse: vacío, éxito, error, permiso denegado, conflicto y datos antiguos o desactualizados?
- ¿Hay datos personales, sensibles o regulados? Indica retención, borrado, exportación, cifrado, acceso y auditoría. Si son de salud, de menores o de otra categoría especial, di cuáles, cómo se pide el consentimiento, qué pasa si se retira y qué proveedores los reciben.
- ¿Hay cachés, proyecciones o modelos de lectura? ¿Cómo se invalidan o reconstruyen?

## 12. Motores de reglas, cálculo o agentes

> Va a: `compartido/ENG-<motor>.md`.

Un motor es un módulo que toma datos y produce una decisión, cálculo o resultado especializado. Debe tener un único propósito y los demás componentes lo consumen mediante su contrato; no se duplica la misma regla en varias pantallas.

Para cada motor, responde:

- ¿Qué decisión, cálculo o tarea resuelve exactamente?
- ¿Qué queda dentro de su responsabilidad y qué queda fuera: persistencia, orquestación de acciones, permisos globales o integración externa?
- ¿Quién lo consume y qué entrada recibe? ¿Qué salida produce y dónde queda disponible?
- ¿El resultado es determinista? Si se repite con la misma entrada, ¿debe obtenerse exactamente el mismo resultado?
- Si aplica reglas, ¿cuáles son, en qué orden se evalúan, cómo se resuelven conflictos y cuál es el resultado cuando ninguna coincide?
- Si calcula valores, ¿qué fórmula, ventana temporal, agregación, unidad, precisión y regla de redondeo usa? Incluye un ejemplo trabajado con entradas y resultado esperado.
- Si usa IA o un grafo de agentes, ¿sigue un camino conocido de antemano —una sola llamada o unos pasos fijos— o elige él la siguiente herramienta? ¿Qué nodos y herramientas tiene, dónde persiste su estado, cuándo se detiene y con qué límite de pasos, llamadas y coste, cómo se versionan instrucciones, qué forma cerrada tiene su salida y qué comprobación en código la acepta o rechaza sin llamar a un modelo, cómo se evalúa con un conjunto de casos y cuál es su alternativa segura si falla?
- ¿Cómo evoluciona una regla o versión sin corromper resultados anteriores: recalcular, hacer backfill, fijar resultados o ejecutar una migración?
- ¿Qué traza de decisión, logs, valor persistido o evaluación permite demostrar que funciona?

## 13. Agentes: el arnés de todo lo que llama a un modelo

> Va a: `compartido/AGT-<arnes>.md`; el framework de agentes y su versión, y el núcleo ya hecho si lo hay, a «Stack» de `obra/stack.md`, que fija `/init-build`.

Si algún motor usa IA, esta capa dice lo que comparten todos: cómo se construye, se equipa, se controla y se mide cualquier agente, para que el quinto se haga igual que el primero y no con su propio bucle, su propia forma de fallar y sus propios puntos ciegos. Lo que decide cada motor está en la sección anterior; aquí va lo común. El framework de agentes, el núcleo ya hecho si lo hay, y sus versiones exactas no van al blueprint. Si ni un motor ni ningún otro trabajo usa IA, dilo y explica por qué: la capa se declara como no aplicable, en una línea de lo que queda fuera de la v1.

Responde:

- ¿Cómo se llega al modelo: por qué pasarela o proveedor, y con qué alias lo pide cada motor? Ningún motor nombra un modelo concreto.
- ¿Por qué controles pasa toda llamada al modelo y todo lo que devuelve una herramienta? Qué datos pueden salir y hacia qué proveedor, qué presupuesto y cuántos pasos o llamadas como máximo por ejecución, cómo se impide que un texto leído de fuera se tome como una instrucción, y qué error o alternativa da cada control cuando rechaza.
- ¿Qué herramientas puede usar cada agente? Para cada una: qué hace, cuándo no debe usarse, si solo lee o puede cambiar algo, qué datos salen y hacia dónde, y a qué destinos puede llegar. Y de dónde sale: si ya la trae el framework de agentes, si la ofrece el proveedor del modelo en su lado —una búsqueda web, por ejemplo—, si viene en un paquete o un servidor MCP, o si hay que escribirla. No des por hecho que una viene incluida: compruébalo en la documentación oficial de la versión que se vaya a usar. Y si la ejecuta el proveedor, su resultado no pasa por tus controles: di cómo se controla o qué riesgo se acepta.
- ¿Qué trae el framework por su cuenta sin que nadie lo pida —herramientas de ficheros que escriben o borran, un subagente que hereda todas las herramientas, ejecutar comandos— y qué se queda y qué se cierra?
- ¿Qué tienen que decir las instrucciones de cada agente? Una frase por regla, no el texto: qué hace siempre, qué no hace nunca y qué hace ante la duda.
- ¿Hay subagentes? Para cada uno, ¿por qué existe —el trabajo no cabe en el contexto del principal, necesita otras herramientas u otro modelo— y qué herramientas tiene, aunque sean ninguna?
- Cuando el agente termina, ¿una persona revisa lo que produjo como borrador o propuesta, o el agente se detiene a esperar a que alguien responda?
- ¿Dónde vive lo que el agente necesita saber —procedimientos, conocimiento aprendido— y quién puede cambiarlo? ¿Puede el agente proponer cambios a su propio conocimiento, y quién los aprueba?
- Si un agente procesa un documento, busca, clasifica, resume o responde, ¿cómo se mide si acertó con el tráfico real, y no solo antes de lanzarlo? ¿Qué modelo de **otro fabricante** revisa lo que produce, con qué criterios y sobre qué parte de las ejecuciones? ¿Quién confirma o corrige ese juicio, desde qué pantalla, y qué ve de los datos reales? ¿Dónde se guardan los casos confirmados, y en qué momentos se vuelven a pasar para que un cambio de instrucciones, de modelo o de framework no rompa ninguno sin que se note? ¿Pueden salir esos datos reales hacia ese segundo proveedor, cuánto puede costar ese juez, y qué pasa con esos casos cuando hay que borrar datos personales? Si un juez es demasiado para este producto, ¿lee una persona todo lo que sale, o se aplaza, y hasta qué fecha o cuántas ejecuciones? ¿Qué no puede fallar ni una sola vez? ¿Quién trae los primeros casos y, si llevan fotos o documentos, quién los da?

### Si los agentes trabajan para una persona

> Va a: las reglas, a `comun/agentes.md`; cada trabajo, a `compartido/BLQ-<bloque>.md`; los ficheros de lo que producen, a `compartido/EST-<obra>.md`; el principal y cada agente, a su fila de `compartido/AGT-<arnes>.md`, con quién paga, los topes, qué abre un turno, qué decide el principal, cómo contesta y qué se hace sin él; la charla, los encargos y cuánto se guardan, a `DOM-conversacion` y `DOM-encargo`; quién puede leer, tomar o aprobar, a `comun/acceso.md`; las pantallas, a su unidad.

Hay un agente principal, que lleva el chat y decide, y trabajos que encarga a otros: uno hace, el código comprueba y otro revisa. Si hay un chat o encargos, siempre hay principal; si el camino es casi fijo, es uno pequeño y barato. Si no hay agentes, o solo se llama a un modelo para una decisión suelta, dilo en una línea: esta parte no aplica.

- ¿Con quién habla la persona? ¿Hay un principal por persona, por cliente, por proyecto o por conversación, y quién no puede ver la charla de quién? Si en una misma conversación escriben varias personas, ¿quién manda cuando piden lo contrario? ¿Puede alguien del equipo tomarla y contestar en vez del principal, y cuándo se le recuerda que la tiene?
- ¿Qué pone en marcha al principal sin que nadie le escriba: una hora, un botón de una pantalla, un correo que llega, un pago? ¿En qué conversación entra? Si no hay chat, ¿en qué pantalla pregunta y avisa?
- ¿Qué trabajos encarga el principal? Para cada uno: quién lo hace, qué entrega y con qué forma, qué puede comprobar el código sin un modelo, quién lo revisa y contra qué, y cuántas veces se corrige antes de que decida el principal. Y si quien lo hace no puede, porque falta un dato o no está claro, ¿qué entrega y a quién va?
- ¿Es una fábrica, es decir, los agentes dejan en cada encargo una obra en ficheros? Entonces, ¿cómo se llama esa obra y qué carpetas y ficheros tiene, con los nombres de su oficio? No es la estructura con la que se construye este producto: es la de lo que él produce.
- De cada fichero de esa obra: para qué es, quién lo escribe —uno solo—, quién lo lee, qué forma puede comprobar el código, quién lo revisa y cuánto puede crecer. ¿Cuál manda si dos no dicen lo mismo? Cuando uno crece demasiado, ¿quién lo ordena, quién valida que no cambió nada y qué no se puede perder?
- ¿Dónde vive cada obra, quién la ve, cómo se vuelve a una versión anterior y qué se conserva al borrarla?
- ¿Qué ficheros mira quien revisa, y contra qué los compara?
- ¿Hay algún trabajo sin revisor? ¿Cómo se sabe entonces que está bien?
- ¿Qué decide el principal solo y qué tiene que preguntar a la persona? ¿Contesta con sus palabras, o nada puede salir sin revisar?
- ¿Qué sale fuera o no se puede deshacer: cobrar, borrar, escribir a alguien de fuera? ¿Qué persona lo aprueba: cada vez, o con un permiso de antes, y con qué límites? ¿Dónde se da y se retira ese permiso? ¿Sale algo ya aprobado a una hora fija? Cuando una persona tiene que aprobar, ¿cuánto se la espera y qué pasa si no contesta?
- ¿Qué se ve de lo que está pasando: quién trabaja, en qué paso, desde cuándo, qué espera y qué falta?
- ¿Qué pasa si se corta, se agota la cuota o la persona escribe con un trabajo a medias? ¿Quién paga el modelo —la dueña, cada usuario o el producto—, con qué clave, con qué tope y qué pasa al agotarse o al cambiar de cuenta? ¿Hace falta además un tope por día, uno para quien escribe sin cuenta o un aviso antes de llegar? ¿Quién pone ese tope, y desde dónde?
- Sin cuota, sin modelo, fuera de plazo o agotados sus límites, el principal no puede decidir: ¿qué hace entonces el código, y dónde se avisa, fuera de la charla?
- ¿Cuántas personas y cuántos encargos hay a la vez? ¿Qué encargo necesita que acabe otro? Si alguien cambia de idea a mitad, ¿qué se para, qué vale de lo hecho y qué se rehace?
- ¿Quién le escribe: gente de confianza o cualquiera? ¿Qué no debe poder hacer ni leer ningún agente, se lo pida quien se lo pida?
- ¿Cuánto tiempo se guarda la charla, quién puede leerla y qué se borra si lo piden?
- ¿Qué pantallas hacen falta: el chat, los encargos con su estado, la obra, aprobar o pedir cambios, lo que espera a una persona, tomar y devolver la conversación, dar y retirar un permiso, parar, el gasto? ¿También en el móvil?

## 14. Pipelines y procesos que alimentan los datos

> Va a: `compartido/PIPE-<flujo>.md`.

Un pipeline es el camino ejecutable que lleva datos reales desde un origen hasta el almacén canónico, un motor, una proyección o una pantalla. Describe cómo y cuándo se mueven los datos, no el esquema que almacenan.

Para cada pipeline o proceso automático, indica:

- Qué lo activa: horario concreto, evento, acción de usuario, API, trabajo manual o reproducción.
- De qué origen toma datos, qué transformaciones realiza y a qué recurso o almacén escribe.
- Qué datos o motores alimenta y qué pantallas dependen de su resultado.
- Qué orden garantiza, qué garantía de entrega tiene y cuál es la clave que evita duplicados.
- Si admite reproceso o backfill: procedimiento, rango, seguridad de repetición y cómo se comprueba el resultado.
- Política de reintentos, intentos máximos y destino de elementos fallidos.
- Cuánto puede tardar un dato en ser visible, cómo se mide el retraso y qué debe mostrar o hacer la interfaz si está obsoleto.
- Volumen esperado, tamaño de lote, concurrencia y qué se rompería con diez veces más carga.
- Qué hacer primero cuando falla, se retrasa o deja una escritura parcial.
- Dónde queda el log de ejecución, qué métricas registra y qué comando o consulta real prueba que se ejecutó y escribió su resultado.
- Cómo se ejecutará una prueba real sin fixtures, mocks, stubs ni valores inventados.

## 15. Interfaz, experiencia y diseño visual

> Va a: cada pantalla, a su unidad: «Estados de pantalla» y «Lo que se ve»; cómo se comprobará, a «Cómo se comprueba», bajo la marca del contrato y con su línea, si el original lo dice —si no, lo escribe el contrato de su oleada (`apoyo/criterios.md`)—; lo común —tokens, responsive, accesibilidad—, a `comun/armazon.md`; el diseño de referencia lo fija `/design-ref`.

La lógica de interfaz define el comportamiento visible. No debe esconder reglas de negocio, permisos ni cálculos: los muestra y consume sus resultados.

Para cada pantalla o superficie visible, describe:

- Nombre, objetivo, usuario principal, plataforma y ruta o enlace profundo.
- Desde qué lugar se entra, con qué datos previos y cuál debe ser el estado inicial.
- Qué ve y qué puede hacer el usuario; qué se guarda o cambia y a dónde navega después.
- Estados de carga, sin datos, error, permiso denegado, éxito, datos obsoletos y acciones deshabilitadas cuando correspondan.
- Textos visibles, acciones disponibles, confirmaciones y recuperación de errores.
- Datos reales que muestra y su origen.
- Diseño de referencia, tokens visuales, reglas de responsive y componentes existentes que debe reutilizar.
- Reglas de accesibilidad: teclado, lector de pantalla, etiquetas, contraste, foco y tamaño de objetivos táctiles.
- Diferencias necesarias entre web, Android e iOS.
- Cómo se comprobará con una interacción real, capturas de los estados importantes y logs limpios.

## 16. Shell compartido, navegación y contratos comunes

> Va a: `comun/armazon.md`.

El shell es el contrato común para que todas las pantallas encajen entre sí. Describe una vez lo que se comparte y no permitas que cada pantalla lo reinvente.

- ¿Qué estructura global tienen las pantallas: cabecera, navegación, pie, barra de pestañas, contexto de sesión y zonas de contenido?
- ¿Cómo cambia esa estructura entre web y móvil?
- ¿Qué opciones de navegación existen, en qué orden y para qué roles o permisos se muestran?
- ¿Cuál es el punto de entrada de cada pantalla y cuál es el camino de vuelta?
- ¿Qué componentes reutilizables hay: botones, formularios, tablas, estados vacíos, errores, diálogos, avisos, navegación? Indica estados que deben soportar y dónde vivirán cuando se implementen.
- ¿Cuál es la convención única para rutas y enlaces profundos? Define plural/singular, nombres, parámetros y excepciones.
- ¿Qué convenciones comparten las APIs internas: versión, autenticación, formato de respuesta, errores, paginación y filtros?
- ¿Dónde están los tokens de color, tipografía, espaciado, radio y elevación? Las pantallas deben reutilizarlos, no inventar valores aislados.

## 17. Casos de uso y criterios de aceptación

> Va a: la unidad: «Qué consigue el actor», «Cómo ocurre» con sus variantes, «Quién puede» y «Qué puede fallar»; los criterios de aceptación que trae el original, a «Criterios», bajo la marca del contrato y cada uno con su línea. Los demás los deriva de todo eso el contrato de su oleada (`apoyo/criterios.md`).

Un caso de uso expresa un objetivo atómico de una persona o sistema. Puede abarcar una o varias pantallas, pero debe terminar en un resultado claro.

Para cada caso de uso, especifica:

- Quién lo realiza, qué quiere conseguir y qué beneficio obtiene.
- Qué lo dispara y qué condiciones deben existir antes de empezar.
- Flujo principal paso a paso.
- Flujos alternativos y excepciones.
- Qué datos recibe, qué persiste y qué resultado consulta.
- Qué permisos necesita y qué estados puede modificar.
- Qué criterio observable demuestra que terminó bien.
- Criterios de aceptación redactados de forma comprobable: "Cuando ocurra X, el sistema debe hacer Y"; "Si ocurre X, debe mostrar o devolver Y"; "En el contexto X, debe respetar Y".

## 18. Plan de construcción y evidencia

> Va a: `unidades/`, un fichero por unidad cortada como manda `apoyo/cortar.md`: su cabecera (`after`, `uses`, `platforms`, `route`) y «Qué usa y por qué»; los criterios que trae el original y lo que pide comprobar, a «Criterios» y «Cómo se comprueba», bajo la marca del contrato y con su línea. El resto de esas dos secciones lo escribe el contrato de su oleada (`apoyo/criterios.md`).

Define las unidades que se construirán y el orden en que deben estar disponibles. Una unidad puede ser una pantalla, un esquema de datos, autenticación, un shell, una integración, un motor o un pipeline común.

Para cada unidad, indica:

- Qué entrega y por qué aporta valor o habilita otras unidades.
- Qué debe existir antes de empezar y de qué otras unidades depende.
- Qué documentos, reglas, datos, permisos, estados, errores, integraciones, motores o pipelines le aplican.
- Qué plataformas afecta y cuál es su ruta si es visible.
- Qué criterios de aceptación debe cumplir.
- Qué pruebas reales se ejecutarán: pruebas automáticas, migraciones, API, trabajos, consultas al almacén, navegador, emulador o simulador.
- Qué evidencia debe quedar: salida de pruebas, logs, consultas, respuesta de API, capturas, grabaciones o trazas de decisión.
- Qué datos reales se necesitan antes de verificarla y cómo se crearán de forma repetible.

Incluye como cimientos separados, cuando apliquen, el esquema inicial, autenticación, shell compartido y cualquier motor o pipeline que vaya a ser usado por más de una unidad o que tenga reglas o garantías propias que se puedan comprobar aparte (dos reglas o más con su precedencia, un cálculo por ventanas o con más de una transformación, un grafo de agente, o reintentos); y, si hay un principal que encarga trabajo a otros agentes, el núcleo que lo hace posible: uno si ya existe hecho, o dos si hay que escribirlo —los controles y el gasto, la conversación, el estado y las caídas; y el ciclo de los trabajos, con sus esperas y su revisión—; detrás, la pantalla del chat —o, sin chat, la de los encargos— y el primer trabajo con su revisor. No crees cimientos especulativos: si algo solo lo usa una pantalla y no tiene criterios propios, puede construirse dentro de esa pantalla.

## 19. Stack, comandos y operación local

> Va a: no va al blueprint. Se queda en `ORIGINAL.md` y lo baja `/init-build` a `obra/stack.md` —stack y direcciones, a «Stack»; órdenes, a «Órdenes canónicas»; registros, a «Dónde leer los registros»— y a `obra/stack-infra.md` —las variables de configuración, a «Credenciales y secretos»—.

Para poder construir y verificar sin adivinar, aporta:

- Runtime, backend, frontend, móvil, almacén canónico, migraciones, pruebas y herramienta de verificación visual.
- Direcciones locales de web, API y otros servicios.
- Comandos reales para instalar dependencias, preparar el entorno, arrancar, aplicar migraciones, cargar datos verificables, ejecutar lint, pruebas, build y smoke test.
- Dónde se consultan los logs de navegador, servidor, worker, base de datos, móvil y proveedores.
- Qué variables de configuración existen, para qué sirven, valor seguro por defecto, dónde se definen y cómo se validan. Nunca incluyas secretos.

## 20. Checklist antes de dar el blueprint por completo

- [ ] El problema, usuarios, alcance y fuera de alcance son comprensibles sin leer código.
- [ ] Cada regla importante tiene ejemplos permitidos y prohibidos.
- [ ] Cada dato visible tiene un origen canónico y una ruta hasta la interfaz.
- [ ] Existen datos reales y reproducibles para comprobar vacío, éxito, error y permisos.
- [ ] Los permisos cubren tanto permitir como denegar.
- [ ] Los estados tienen transiciones permitidas y prohibidas.
- [ ] Los errores indican mensaje, recuperación, respuesta técnica y registro.
- [ ] Las integraciones declaran fallo, timeout, reintento, idempotencia y observabilidad.
- [ ] Los cálculos, reglas y uso de IA tienen un contrato, trazabilidad y evidencia apropiada.
- [ ] Si los agentes trabajan para una persona, está dicho quién es el principal, cada trabajo con quien lo hace, lo que comprueba el código y quien lo revisa sin haberlo hecho, qué estado se ve y qué persona aprueba lo que sale fuera.
- [ ] Si es una fábrica, está la estructura de ficheros de lo que produce, con los nombres de su oficio y un solo dueño por fichero.
- [ ] Si hay agentes, comparten un arnés: alias en vez de modelo, controles por los que pasa toda llamada, y cada herramienta con su origen comprobado en la documentación. Y lo que juzgan —un documento, una búsqueda, una clasificación, una respuesta— se mide con tráfico real: un modelo de otro fabricante lo revisa, una persona confirma o corrige, y lo confirmado pasa a ser un caso de prueba; o, sin juez, una persona lo lee todo, o se aplaza hasta una fecha o un número de ejecuciones, con su decisión.
- [ ] Los pipelines tienen activación, fuente, destino, idempotencia, reproceso, frescura, escala y runbook.
- [ ] Cada pantalla declara estados, accesibilidad, responsive, datos reales y navegación.
- [ ] El shell, las rutas, los componentes compartidos y las APIs internas están definidos una vez.
- [ ] Cada unidad de construcción tiene dependencias, criterios observables y una forma de verificarse con evidencia real.
- [ ] Las decisiones nuevas posteriores quedan registradas con qué se decidió, por qué, quién lo decidió y dónde se escribió.
- [ ] Todo lo que no está decidido queda como pregunta abierta, no como una suposición del modelo.

> Aquí, ese último punto se lee así: lo que solo puede contestar la persona se le pregunta; lo
> demás se decide con `apoyo/decidir.md`, con su apoyo dicho y su entrada en `DECISIONS.md`. Una
> pregunta abierta no llega a una unidad, y una suposición callada tampoco.
>
> Y antes de construir, «criterios observables y una forma de verificarse» se lee en lo que
> declara la unidad —«Cómo ocurre» y sus variantes, sus errores, sus estados, «Hace cierta» y
> «Mide»—: sus criterios y «Cómo se comprueba» los escribe el contrato de su oleada.
