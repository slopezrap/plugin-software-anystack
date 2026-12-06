---
id: AGT-<arnes>
uses: [INT-<proveedor>]     # la frontera de IA, y el DOM-* que guarda ejecuciones, trazas y casos
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# AGT-<arnes> — con qué se construye todo motor que llama a un modelo

> Solo existe si algún `ENG-*` es `agent_graph`. Aquí, lo común a esos motores; lo que cada uno
> decide y su equipo —patrón, alias, herramientas, límites, verificador—, en su `ENG-*`, una
> vez; los sistemas que alcanza, en su `INT-*`.

- **Toda llamada a un modelo pasa por el arnés**, también una sola: entra por la misma cadena
  de guardas y conserva la traza, el presupuesto y la validación de la salida.
- **Un agente produce un artefacto; el código decide si vale**: cada motor nombra un esquema de
  salida cerrado y un verificador que acepta o rechaza sin llamar a un modelo.

**Lo que no es de aquí:** los criterios, el umbral y la alternativa de cada motor (`ENG-*`); el
contrato con un sistema de fuera (`INT-*`); el esquema de ejecuciones y trazas (`DOM-*`); qué
dispara una ejecución (su unidad o un `PIPE-*`).

**Tampoco el framework de agentes**: lo fija `stack.md`, con su versión exacta. Lo que depende
de esa versión —`lo_que_trae_el_framework`, los `doc_ref` y el origen de cada herramienta— lo
fija o confirma `/init-build` con la documentación oficial de esa versión, nunca de memoria: lo
que era por defecto en una versión y opcional en la siguiente es justo lo que la memoria
confunde. Cambiar esa versión es una decisión cuyo `reopens:` lista las unidades con un motor
`bucle_de_agente`.

---

## NUCLEO — patrones, acceso al modelo, guardas

```yaml
framework: stack.md                 # el framework de agentes: nombre y versión exacta viven allí, una vez
acceso_al_modelo:
  frontera: "<la pasarela o el proveedor — la línea «IA» de stack.md>"
  por: alias                        # cambiar de modelo es configuración, no un despliegue
  capacidades_comprobadas: ["llamada a herramientas", "salida estructurada", "ventana de contexto", "<herramienta de servidor, si la hay>"]
guardas:                            # toda llamada pasa por éstas, en este orden; un rechazo responde con al_rechazar
  - { nombre: "<clase_de_dato>",      en: "llamada al modelo | resultado de herramienta", impone: "CORE-n", al_rechazar: "ERR-…" }
  - { nombre: "<traza>",              en: "llamada al modelo", impone: "alias, proveedor y modelo resueltos, entrada y salida", al_rechazar: "ERR-…" }
  - { nombre: "<presupuesto>",        en: "llamada al modelo | a herramienta", impone: "limites.presupuesto", al_rechazar: "la alternativa del motor" }
  - { nombre: "<tope_de_pasos>",      en: "llamada al modelo", impone: "limites.max_pasos, max_llamadas_al_modelo", al_rechazar: "la alternativa del motor" }
  - { nombre: "<destinos>",           en: "llamada a herramienta", impone: "los destinos del CATALOGO", al_rechazar: "ERR-…" }
  - { nombre: "<el_contenido_es_dato>", en: "resultado de herramienta", impone: "lo que viene de fuera nunca se vuelve instrucción", al_rechazar: "ERR-…" }
  - { nombre: "<validacion_de_salida>", en: "llamada al modelo", impone: "esquema cerrado, un reintento acotado", al_rechazar: "la alternativa del motor" }
# la fija /init-build, con la versión fijada y desde lo que la persona quiere cerrar:
# cada cosa, mantenida o cerrada por patrón; nunca ignorada
lo_que_trae_el_framework:
  - { que: "<herramienta, subagente o instrucción por defecto>", patrones: [bucle_de_agente], decision: "<mantener | cerrar>", como: "<el mecanismo documentado>", doc_ref: "<URL oficial>" }
espera_humana: "<estado_del_artefacto | interrupcion>"
estados_de_ejecucion: "<el DOM-* con: en curso, hecha, alternativa (cortada por un límite, con su motivo), fallida>"
```

**El patrón lo decide una pregunta: ¿se conoce el camino de antemano?**

| Patrón | Cuándo | Herramientas ligadas al modelo | Subagentes |
|---|---|---|---|
| `llamada_unica` | El código prepara la entrada y valida la salida de una llamada | ninguna, salvo la del esquema de salida si lo usa | ninguno |
| `grafo_fijo` | El camino se conoce; hay pasos de código con estado entre llamadas | lo mismo: a las integraciones se llama desde nodos de código | ninguno |
| `bucle_de_agente` | El camino no se conoce; el modelo elige la siguiente herramienta | las `herramientas` del motor, del CATALOGO | los de SUBAGENTES, cada uno con su lista |

Se elige el más barato que funcione: un bucle, solo porque el camino no se puede escribir.

- **El constructor sigue al patrón; la cadena de guardas no cambia.** El constructor de bucle
  de un framework suele traer sus añadidos aunque la lista esté vacía; una llamada única o un
  nodo de grafo se construyen con el constructor simple.
- **Lo que trae el framework es una decisión, no un accidente**: herramientas de ficheros que
  escriben y borran, un subagente general que recibe las herramientas del padre, una consola,
  un límite de recursión que no es un criterio de parada, instrucciones propias que piden
  escribir memoria. Algunas no se quitan, solo se restringen: la documentación dice cuáles. Una
  exclusión que el propio framework dice que «no es una frontera de seguridad» no lo es: la
  frontera es una regla de permiso o una guarda.
- **Lo que el arnés supone del modelo se comprueba contra el proveedor**: que cada alias
  resuelve a un modelo con lo que se necesita, contra el catálogo vivo, y falla la
  construcción, no la ejecución. Un framework que deduce las capacidades del nombre del modelo
  no saca nada de un alias y cae en silencio a su opción más pobre: el arnés le da el perfil,
  de ese mismo catálogo.
- **Espera humana**: o la persona actúa sobre el artefacto al terminar —un borrador, un
  estado— o el grafo se interrumpe y espera. Se declara una. La primera no deja hilos dormidos
  que purgar tras un despliegue; la segunda debe su camino de reanudación y su tiempo máximo.

## CATALOGO — toda herramienta que se puede ligar a un modelo

Una herramienta llega a un modelo solo si está en una lista: el motor lista las suyas por
nombre de este catálogo. Antes de escribir una propia se busca de arriba abajo:

| Origen | Quién la ejecuta | Qué implica |
|---|---|---|
| `framework` | El framework de agentes, en tu proceso | Gratis, y a menudo más de lo que quieres: va en `lo_que_trae_el_framework` |
| `proveedor` | El proveedor del modelo, en su lado | Sin código, pero su resultado entra al contexto **sin pasar por tus guardas**: hay que decir cómo se controla y se cuenta. Lo que envía sale hacia el proveedor. Está atada al modelo: cambia el alias y puede desaparecer |
| `paquete` | Un paquete de integración, en tu proceso, contra una API de terceros | Es un sistema de fuera nuevo: debe su `INT-*` |
| `mcp` | Un servidor MCP | Un sistema de fuera, así que un `INT-*`. El servidor decide su lista: se liga una lista por nombre, nunca todo lo que ofrezca |
| `propia` | Tu código | Contrato, una prueba con entrada real y una de inyección antes de que un motor la liste |

| Herramienta | Origen | `doc_ref` | Efecto | Qué sale → a dónde | Destinos | Pasa por las guardas | Cuenta en el presupuesto | `INT-*` |
|---|---|---|---|---|---|---|---|---|
| `<nombre>` | `propia` | — | `<leer · medir · artefacto · escribir>` | `<QUÉ → DÓNDE>` | `<hosts · ninguno>` | sí | sí | `<INT-… · —>` |
| `<nombre>` | `proveedor` | `<URL oficial — la fija /init-build>` | leer | `<la consulta → el proveedor>` | en el proveedor | `<CÓMO, o el riesgo aceptado en DEC-nnn>` | `<CÓMO>` | `<INT-…>` |

- `doc_ref` cita la página oficial que demuestra que la herramienta existe en la versión que
  fija `stack.md` y cómo se enciende: la URL, no la versión. Toda herramienta cuyo origen no es
  `propia` lo lleva.
- Elegir entre una hecha y una propia es una decisión. La búsqueda web es el caso típico:
  framework, proveedor, paquete o propia son cuatro caminos distintos para el dato y para las
  guardas tras el mismo verbo.
- **Efecto** es lo que puede cambiar: `leer` y `medir`, nada; `artefacto` crea algo en un
  estado revisable; `escribir` cambia estado de producto, y el motor que la lista debe el
  `PERM-*` y la transición del `DOM-*` que lo permiten.
- La salida es un informe corto, nunca un documento entero: lo grande va al espacio de trabajo
  del agente. Y su descripción dice cuándo usarla: es lo que lee el modelo para decidir.

## SUBAGENTES — y dónde vive lo que un agente lee

**Un subagente existe por una de tres razones, nunca por un «papel»**: cuarentena de contexto,
un perímetro de herramientas distinto o un modelo distinto. Si ninguna aplica, es un nodo.

| Subagente | Razón | Sus herramientas (escritas, aunque sean ninguna) | Devuelve |
|---|---|---|---|
| `<nombre>` | `<cuarentena · perímetro · modelo>` | `[<nombres del CATALOGO>]` | `<un resultado corto y tipado>` |

- Las herramientas de un subagente se escriben siempre, aunque sean ninguna: quien no declara
  ninguna suele heredar las del padre y no sus guardas. El arnés añade las guardas comunes a
  cada subagente.
- Las llamadas de un hijo cuentan contra la ejecución del padre: un presupuesto, no uno por agente.
- Profundidad máxima: `<1 | 2>`. Un subagente que envuelve un motor entero se construye sin los
  subagentes de ese motor, o la profundidad sube uno.

| Clase | Dónde vive | Quién lo escribe | Cómo cambia |
|---|---|---|---|
| Instrucciones de papel | `PROMPT-*`, con su versión, en `<RUTA>` | Personas | Volviendo a pasar el conjunto de referencia |
| Procedimientos | `<RUTA — se cargan cuando hacen falta>` | Personas, con revisión | Como una instrucción |
| Memoria entre ejecuciones | `<ninguna · solo lectura, revisada · buzón de propuestas>` | `<QUIÉN>` | `<cómo se promueve una propuesta>` |

Un agente nunca reescribe sus procedimientos ni su memoria sin revisión: lo que aprende es una
propuesta. Ni datos de empresa, ni personales, ni secretos en una instrucción o un
procedimiento: el dato de la ejecución entra como primer mensaje del usuario.

## EVAL — el bucle de evaluación

**Lo que los agentes producen con tráfico real lo lee un juez de otro fabricante, una persona
confirma o corrige ese veredicto, y cada caso confirmado pasa a ser una prueba que ningún
cambio puede romper sin que se note.** Un conjunto escrito antes de lanzar mide lo que alguien
imaginó; el tráfico trae lo demás.

Aplica, motor a motor (`evaluacion.en_vivo` de su `ENG-*`), siempre que la salida sea un
juicio que su verificador no puede decidir: extrae, busca, clasifica, resume, responde.

```yaml
juez:
  alias_de_modelo: "<ALIAS_DEL_JUEZ>"
  independencia: "el proveedor del juez es distinto del que resolvió cada ejecución juzgada"
  rubrica: "los criterios del motor que juzga, con su versión"
  esquema_de_salida: "<por criterio: pasa o no, y el tramo de la entrada que lo sostiene>"
  limites: { presupuesto: "<CANTIDAD_Y_UNIDAD_POR_PERIODO>" }    # suyo: nunca contra la ejecución que juzga
  si_no_puede_juzgar: "el caso va a una persona, sin juzgar"     # la guarda de clase de dato lo rechaza, el proveedor cae o se acaba el presupuesto
  en_el_camino_caliente: false      # encamina casos; nunca bloquea ni reescribe el artefacto. Lo que bloquea en línea es una guarda
en_vivo:
  origen: "ejecuciones reales, leídas de la traza del NUCLEO"
  el_dato_sale_hacia: "<el proveedor del juez — por la guarda de clase de dato, con su INT-*>"   # un encargado nuevo: su decisión, irreversible: true
revision_humana:
  quien: "<PERM-n — el rol que puede ver entradas y salidas reales>"
  cola: "los casos de partida aún provisionales de cada motor, los primeros; todo lo que el juez suspende, más la parte de lo que aprueba que fija cada motor"   # lo aprobado también, para medir al juez
  veredicto: "<confirmar | corregir>"   # los dos dejan la referencia con la que compara la compuerta
  estados: "<el DOM-*: provisional → confirmado o corregido; juzgado → cerrado | pendiente de revisión → confirmado o corregido → promovido → retirado; un promovido vuelve a pendiente de revisión si cambia la rúbrica que lo etiquetó>"
  caduca_a: "<DURACIÓN → qué error o aviso>"     # una cola que nadie trabaja para el círculo sin ruido
  auditada_por: "<CORE-n>"          # quien revisa ve entradas reales: cada veredicto deja rastro
promocion:
  hacia: "el conjunto de referencia del motor"
  etiqueta_de: persona              # el veredicto y la referencia de la persona, nunca los del juez: sus errores serían la verdad de las pruebas
  el_caso_conserva: [version_de_rubrica, version_de_instrucciones, modelo_resuelto]   # un cambio de rúbrica no anula las etiquetas: devuelve a revisión los criterios que cambiaron
  retirar: "una transición de estado, con motivo, permiso y auditoría — nunca un borrado"
  borrar: "la regla de conservación del DOM-* con datos personales, que manda sobre «solo se añade»; el conjunto deja constancia"
compuerta:
  corre_cuando_cambia: [version_de_instrucciones, resolucion_de_alias, version_del_framework, lo_que_trae_el_framework, herramientas, subagentes, procedimientos, memoria, version_de_rubrica]
  donde: "<dónde cambia de verdad cada cosa: el trabajo de CI, la configuración de la pasarela, la publicación de una instrucción>"   # no solo al desplegar: un agente cambia sin despliegue
  orden: stack.md                   # <COMMAND_EVAL_GATE> vive allí, una vez
  compara_con: "<codigo | juez_con_referencia>"     # código siempre que la salida se pueda comparar por código
  corridas_de_confirmacion: <N>     # un caso que falla se repite antes de contar
  falla_cuando: "no se llega al umbral; o un caso promovido falla con la candidata en todas sus corridas de confirmación, pasara antes o no y dentro del umbral o no; o el proveedor del juez coincide con uno que juzga"   # lo que confirmó o corrigió una persona tiene que pasar; el que el motor no puede pasar sale por `retirar`, con su motivo
salud_del_juez:
  se_reabre_en: "<tasa de correcciones humanas por versión de rúbrica — un número>"
  efecto: "por encima, todo lo juzgado va a una persona hasta que la tasa baje"
```

- **Primero el verificador; el juez, solo para lo que el código no puede decidir.** Y al revés:
  una lista o expresión escrita a mano que decide sobre lenguaje libre —se delata porque crece
  fallo a fallo— es código haciendo, peor, el trabajo de un modelo, y candidata a un motor
  `llamada_unica`: etiquetas cerradas como esquema de salida, verificador en código y **la
  lista como alternativa**, y como suelo si la entrada es hostil, porque el texto puede traer
  una instrucción al clasificador. Su conjunto de referencia sale de lo que la lista ya tiene
  —cada término, excepción y test, un caso—; se miden los dos sobre los mismos casos, se cambia
  solo si gana el modelo y lo que pierde va a `DECISIONS.md`.
- **Se queda en código** lo que tiene especificación —un correo, una fecha, un identificador—,
  un vocabulario cerrado, el verificador de una salida y una frontera de seguridad, que un
  modelo puede reforzar pero no sustituir. Y lo que una línea del producto aparta del modelo:
  un texto que no puede llegar a un tercero, una decisión determinista para auditoría, un
  camino caliente que no puede esperar. Un producto sin modelo no es candidato: añadir un
  proveedor por una comprobación es una decisión de producto.
- **De otro fabricante, y comprobado**: un juez del mismo proveedor comparte los puntos ciegos
  de lo que juzga. Se comprueba al construir, en la compuerta y caso a caso leyendo la traza; el
  caso en que coinciden no se juzga: va a una persona.
- **Donde corre la compuerta lee casos reales**: le alcanzan la guarda de clase de dato, el
  permiso y la auditoría de quien revisa.
- **Con `espera_humana: estado_del_artefacto`, esa revisión es ésta**: aceptar es confirmar y
  editar es corregir, con lo editado como referencia. Ni segunda cola ni segunda pantalla; el
  juez ordena esa cola, sus suspensos primero.
- **Su pantalla de revisión es una unidad** `kind: ui` (dónde va en el orden: `cortar.md`), y
  una sola sirve a todos los motores: los construidos después la llevan en su `after`. **La
  unidad que cierra el bucle debe su prueba**: la pantalla de revisión, por los motores
  construidos antes que ella; cada motor posterior, por sí mismo.

## Cómo se prueba

La evidencia de cada motor con modelo es la de su `ENG-*` («Cómo se prueba»), con su perímetro
—las herramientas de verdad ligadas al modelo, del agente y de cada subagente, leídas del
agente en ejecución— y, en la unidad que cierra el bucle, su `eval_loop`. **Una herramienta de
más es un defecto aunque todo pase**: así llega por herencia una que escribe. Lo que este arnés
obliga a provocar —el perímetro, cada límite, el contenido con una instrucción dentro, un
destino sin declarar, el bucle de punta a punta desde la pantalla de revisión y la salud del
juez— lo deriva de este fichero la batería del plugin (`apoyo/bateria.md`).

## Antes de darlo por bueno

- Ninguna llamada a un modelo fuera del arnés; ningún nombre de modelo fuera de la configuración de alias.
- Lo que trae el framework de agentes y el `doc_ref` de toda herramienta que no es `propia`:
  marcados «la fija /init-build» hasta que se fije la versión; después, rellenos, y cada cosa del
  framework mantenida o cerrada por patrón, con su mecanismo.
- Cada guarda tiene su `al_rechazar`; cada límite que un motor declara lo impone una guarda.
- Cada herramienta de un motor está en el CATALOGO; las de `paquete` o `mcp`, con su `INT-*`;
  las de `proveedor` dicen cómo se controlan y se cuentan, o el riesgo aceptado.
- Cada subagente declara sus herramientas, aunque sean ninguna.
- `espera_humana` declarada, con sus estados.
- El juez resuelve a otro proveedor que todo lo que juzga, tiene sus límites y su
  `si_no_puede_juzgar`; `caduca_a` y `salud_del_juez` dicen qué pasa.
- Al conjunto solo entran casos confirmados o corregidos por una persona, con su referencia, y
  los de partida de cada motor (`ENG-*`, `evaluacion.de_partida`), provisionales y los primeros
  de la cola de revisión; nunca los del juez. Un caso sale solo por `retirar` o por la regla de
  conservación.
- El tráfico hacia el juez tiene su `INT-*` y su decisión `irreversible: true`; quien revisa
  tiene su `PERM-*` y sus veredictos quedan auditados.
- La compuerta nombra su `compara_con`, sus corridas de confirmación y **dónde** corre.
- La pantalla de revisión existe como unidad.
