---
id: AGT-<arnes>
uses: [INT-<proveedor>]     # la frontera de IA, el DOM-* que guarda ejecuciones, trazas y casos, y el INT-* y el PIPE-* que nombra el principal
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

<!-- Para quien rellena; no se copia. Índice: NUCLEO, patrones, acceso al modelo y guardas · CATALOGO, y cómo se
documenta una herramienta · Los agentes, uno a uno, y el principal · SUBAGENTES, y dónde vive lo que un agente lee ·
EVAL, el bucle de evaluación · Cómo se prueba · Antes de darlo por bueno. Sin principal ni bloques, «Los agentes,
uno a uno» no va; sin juez, casi todo EVAL tampoco. -->

# AGT-<arnes> — con qué se construye todo motor que llama a un modelo

> Solo existe si algún `ENG-*` es `agent_graph`, hay algún `BLQ-*` o hay un principal. Aquí, lo común a esos motores; lo que cada uno
> decide y su equipo —patrón, alias, herramientas, límites, verificador—, en su `ENG-*`, una
> vez; el de los agentes de un `BLQ-*` y el del principal, en su fila de aquí; los sistemas que alcanza,
> en su `INT-*`. Donde dice «motor» vale también para un `BLQ-*` y para el principal: la
> alternativa de un `BLQ-*` es su `si_no_acaba`; la del principal, su `si_no_puede`.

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
nucleo_de_agentes: "<stack.md, si ORIGINAL.md u obra/stack.md nombran uno ya hecho | sin fijar: lo resuelve /init-build>"   # solo si hay un principal. Una versión nueva es una unidad más, con sus pruebas
acceso_al_modelo:
  frontera: "<la pasarela o el proveedor — la línea «IA» de stack.md — la fija /init-build>"
  por: alias                        # cambiar de modelo es configuración, no un despliegue
  quien_paga: "<la dueña del producto | cada usuario, con lo suyo | el producto>"   # y si el proveedor lo permite, con su página
  credencial: "<el nombre de la variable; nunca el valor>"
  tope_por_periodo: "<CANTIDAD_Y_PERIODO, y de quién: por usuario, por obra, en total | lo pone <rol> en <SCR-n>; sin él, nada empieza>"   # cuentan también los turnos del principal y la compuerta: dónde se apunta cada gasto
  tope_por_dia: "<CANTIDAD>"              # se borra si basta el del periodo
  limite_por_visitante: "<CANTIDAD_Y_PERIODO>"   # se borra si no escribe nadie sin cuenta
  aviso_en: "<a qué parte del tope se avisa, y a quién>"          # éste y los dos de abajo se borran si no hay tope en dinero
  tarifa: "<el precio de cada alias: dónde vive, en qué moneda, quién lo actualiza, cuándo se miró y a los cuántos días avisa>"
  reserva: "<el coste máximo que se aparta antes de cada llamada>"
  al_agotarse: "<qué se dice, a quién y qué queda guardado>"
  al_cambiar_de_cuenta: "<qué sigue, qué se para y quién lo sabe>"   # se borra si no puede cambiar
  capacidades_comprobadas: ["llamada a herramientas", "salida estructurada", "ventana de contexto", "<lectura de imágenes, si entran fotos>", "<herramienta de servidor, si la hay>"]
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
  - { que: "<herramienta, subagente o instrucción por defecto — la fija /init-build>", patrones: [bucle_de_agente], decision: "<mantener | cerrar — la fija /init-build>", como: "<el mecanismo documentado — la fija /init-build>", doc_ref: "<URL oficial — la fija /init-build>" }
espera_humana: "<estado_del_artefacto | interrupcion>"
estados_de_ejecucion: "<el DOM-* con: en curso, hecha, alternativa (cortada por un límite, con su motivo), fallida>"
```

**El patrón lo decide una pregunta: ¿se conoce el camino de antemano?**

| Patrón | Cuándo | Herramientas ligadas al modelo | Subagentes |
|---|---|---|---|
| `llamada_unica` | El código prepara la entrada y valida la salida de una llamada | ninguna, salvo la del esquema de salida si lo usa | ninguno |
| `grafo_fijo` | El camino se conoce; hay pasos de código con estado entre llamadas | lo mismo: a las integraciones se llama desde nodos de código | ninguno |
| `bucle_de_agente` | El camino no se conoce; el modelo elige la siguiente herramienta | las `herramientas` del motor, del CATALOGO | los de SUBAGENTES, cada uno con su lista |

Se elige el más barato que funcione: un bucle, solo porque el camino no se puede escribir. Con un chat
o encargos hay principal aunque el camino sea casi fijo: entonces es pequeño y barato, con pocas
herramientas y pocos pasos.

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

| Herramienta | Cuándo sí · cuándo no · cuándo se niega | Origen | `doc_ref` | Efecto | Qué sale → a dónde | Destinos | Pasa por las guardas | Cuenta en el presupuesto | `INT-*` |
|---|---|---|---|---|---|---|---|---|---|
| `<nombre>` | `<…>` | `propia` | — | `<leer · medir · artefacto · escribir>` | `<QUÉ → DÓNDE>` | `<hosts · ninguno>` | sí | sí | `<INT-… · —>` |
| `<nombre>` | `<…>` | `proveedor` | `<URL oficial — la fija /init-build>` | leer | `<la consulta → el proveedor>` | en el proveedor | `<CÓMO, o el riesgo aceptado en DEC-nnn>` | `<CÓMO>` | `<INT-…>` |

- `doc_ref` cita la página oficial que demuestra que la herramienta existe en la versión que
  fija `stack.md` y cómo se enciende: la URL, no la versión. Toda herramienta cuyo origen no es
  `propia` lo lleva.
- Elegir entre una hecha y una propia es una decisión. La búsqueda web es el caso típico:
  framework, proveedor, paquete o propia son cuatro caminos distintos para el dato y para las
  guardas tras el mismo verbo.
- **Efecto** es lo que puede cambiar: `leer` y `medir`, nada; `artefacto` crea algo en un
  estado revisable; `escribir` cambia estado de producto, y el motor que la lista debe el
  `PERM-*` y la transición del `DOM-*` que lo permiten.

**Cómo se documenta una propia.** El modelo decide con lo que lee de ella:

- **Descripción**, de tres frases o más, lo importante primero, para alguien que acaba de llegar: qué
  hace, cuándo usarla, cuándo no y cuál entonces, cuándo se niega, qué cambia, y si contesta enseguida o
  el final llega en un aviso. Dentro del tope de su framework: lo que pasa se corta sin avisar.
- **Cada parámetro**, descrito en su esquema, con un nombre que no se confunda y un ejemplo si tiene forma
  propia. Lo opcional, declarado opcional.
- **Lo que el framework deje declarar** —solo lee, destruye, sale fuera, repetirla no cambia nada—, escrito
  siempre: sin ponerlo vale su valor por defecto. No protege: quien corta es la guarda.
- **Un «no» vuelve marcado como error**, con qué falló y qué probar; nunca un texto que parezca que fue bien.
- **La respuesta**, un informe corto con lo que sirve para decidir, nunca un documento entero: lo grande, por
  páginas o al espacio de trabajo del agente.
- **Pocas y distintas**: dos que van siempre juntas son una; dos que piden cosas distintas, no.

Con Claude, además: https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools; y con su
SDK de agentes, https://code.claude.com/docs/en/agent-sdk/custom-tools.

**Las del núcleo**, para el principal, con el nombre que les dé el que se use: `estado`; `decir` a un
agente; `parar` a un agente, un encargo en cola o una pregunta; `seguir`; `relevo`, cambiar de
conversación; `leer_charla`; `colocar`, dónde quedó cada mensaje; `apuntar` lo pedido; `pedir_aprobacion`;
y `proponer_accion` hacia fuera. La que este producto no use no se liga. **Encargar no es una del núcleo**:
cada `BLQ-*` trae la suya, con sus parámetros, y va en esta tabla.

## Los agentes, uno a uno

Solo si hay un principal (`comun/agentes.md`). Lo que no sale en su fila no lo tiene (`AGE-8`).

| Agente | Para qué | Con quién habla | Patrón | Alias | Herramientas del CATALOGO | Instrucciones y versión de su ficha | Su conversación: cuándo empieza otra |
|---|---|---|---|---|---|---|---|
| **Principal** | `<dirige y habla con la persona>` | La persona, y todos los demás | `<patrón>` | `<ALIAS>` | `[<las del núcleo que use, y la de encargar cada BLQ-*>]` | `PROMPT-n`, `1.0.0` | `<al cerrar un encargo · al llenarse>` |
| `<quien hace un BLQ-*>` | `<…>` | El principal | `<patrón>` | `<ALIAS>` | `[<…>]` | `PROMPT-n`, `1.0.0` | `<una por encargo>` |
| `<quien revisa>` | `<…>` | Nadie: devuelve su revisión | `<patrón>` | `<ALIAS>` | `[<leer, sin escribir>]` | `PROMPT-n`, `1.0.0` | De cero cada vez |

La ficha de un agente es su fila y su `PROMPT-n`; su versión, la de la tabla, sube cuando cambia
cualquiera de los dos.

**Si una ficha cambia con un encargo a medias**, acaba con la suya mientras el núcleo siga abierto; si se
cierra y se abre, sigue con la de ahora. Retirar una herramienta por peligrosa lo hace quien opera, y
para a quien la usa.

**Si quien hace discute un fallo de quien revisa**, es una vez y con lo que lo desmiente. Lo juzga otro,
de cero y con la ficha de quien revisa, que ni hizo ni revisó. Si sigue abierto, el principal decide otra
manera, otra regla o apartarlo; no lo da por cerrado.

**Cuando una conversación se cambia o se llena:** lo hablado ya está guardado en su `DOM-conversacion`, y
la nueva recibe `<el estado, lo último que dijo la persona y dónde quedó cada cosa>`. Nada vive solo en
una conversación.

**El principal**, además:

```yaml
que_le_abre_un_turno: ["<la persona escribe>", "<un encargo acaba o se para>", "<una hora, un botón o un suceso de fuera: el PIPE-*, el INT-* o la unidad que lo trae, y en qué conversación entra>"]
decide_solo: "<qué>"
pregunta_a_la_persona: "<qué>"
redacta: "<sí | no: manda enviar lo aprobado>"      # no, si nada puede salir sin revisar
hacia_fuera: "<lo que manda él sin un bloque, también contestar a un cliente: por qué INT-* o canal, quién lo aprueba, PERM-n, y sus límites>"   # se borra si no hay nada
limites: { max_pasos: <N>, presupuesto: "<CANTIDAD_Y_UNIDAD>" }      # por turno: haz la cuenta del caso normal, cuántas llamadas pide, y que quepa
si_no_puede: "<sin modelo, fuera de plazo o agotados sus límites, el camino seguro: qué hace el código, qué se ve y dónde, fuera de la charla —sin chat, como AGE-1—; sin cuota, además, al_agotarse>"
evaluacion: "<como la de un BLQ-* | no aplica, porque…>"
```

**Lo que el principal no puede olvidar lo comprueba el código**: cada hallazgo de una entrega se guarda, y
nada avanza con uno sin cerrar.

**Qué dice cada `PROMPT-n`**, también los de un `ENG-*`: una frase por regla, no el texto.

- **PROMPT-1** (`<agente o motor>`): `<qué hace siempre>` · `<qué no hace nunca>` · `<qué hace ante la duda>`

## SUBAGENTES — y dónde vive lo que un agente lee

**Los agentes de un bloque no van aquí**: quien hace y quien revisa son conversaciones aparte, que
abre el código por orden del principal, y las declara su `BLQ-*` (`comun/agentes.md`). Aquí, los
ayudantes que un agente lanza dentro de la suya.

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
| Instrucciones de papel | `PROMPT-*`, con su versión, en `<RUTA — la fija /init-build>` | Personas | Volviendo a pasar el conjunto de referencia |
| Procedimientos | `<RUTA — la fija /init-build; se cargan cuando hacen falta>` | Personas, con revisión | Como una instrucción |
| Memoria entre ejecuciones | `<ninguna · solo lectura, revisada · buzón de propuestas>` | `<QUIÉN>` | `<cómo se promueve una propuesta>` |

Un agente nunca reescribe sus procedimientos ni su memoria sin revisión: lo que aprende es una
propuesta. Ni datos de empresa, ni personales, ni secretos en una instrucción o un
procedimiento: el dato de la ejecución entra como primer mensaje del usuario.

**Las instrucciones y los procedimientos, sin crecer.** Un tema por fichero; arriba, para qué es y cuándo se
lee, y lo que no se puede olvidar; cada cosa en un sitio, y en los demás su ruta. **Los mide el código**, en
la suite: que cada uno cabe en su tope, `<caracteres>`, que alguien lo nombra y que lo que nombra existe; y
si el producto deja cambiarlos en marcha, avisa al principal. **Los ordena** `<quién>`, y **lo valida otro
que no los ordenó**: que ninguna regla cambie de sentido. Sin principal, basta con medirlos en la suite.

`<Solo si el producto usa Claude Code o su SDK; si no, se borra. Se contrasta otra vez al subir de versión:>`

- Una skill: la cabecera en la primera línea, con `description` y lo importante primero —con `when_to_use`,
  1.536 caracteres—; `SKILL.md`, de menos de 500 líneas; lo de detalle, en ficheros que ella nombra, a un
  salto, con índice los de más de 100. Tras compactar vuelven los primeros 5.000 tokens de cada una, y
  25.000 entre todas (https://code.claude.com/docs/en/skills y
  https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices).
- `CLAUDE.md`: menos de 200 líneas; sus `@`, a cuatro saltos como mucho; una regla con `paths:` carga solo al
  tocar esos ficheros (https://code.claude.com/docs/en/memory).
- Un agente de `.claude/agents/`: `name` y `description` (https://code.claude.com/docs/en/sub-agents).

## EVAL — el bucle de evaluación

**Lo que los agentes producen con tráfico real lo lee un juez de otro fabricante, una persona
confirma o corrige ese veredicto, y cada caso confirmado pasa a ser una prueba que ningún
cambio puede romper sin que se note.** Un conjunto escrito antes de lanzar mide lo que alguien
imaginó; el tráfico trae lo demás.

Aplica, motor a motor (`evaluacion.en_vivo` de su `ENG-*`), siempre que la salida sea un
juicio que su verificador no puede decidir: extrae, busca, clasifica, resume, responde.

**Vale sin juez de otro fabricante** si una persona lee todo lo que sale; o se aplaza hasta `<fecha o
número de ejecuciones>`. Es una decisión `irreversible: true`, y va en el `en_vivo.sin_juez` de su
`ENG-*` o su `BLQ-*`. A ése nadie le pide lo que es del juez; y si ningún motor ni bloque usa juez, se
borran `juez`, `en_vivo` y `salud_del_juez` de aquí abajo.
Quedan los casos, el veredicto de una persona y la compuerta, que entonces solo mide lo que decide el
código; aplazada, los casos de partida y su umbral.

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
  donde: "<dónde cambia de verdad cada cosa: el trabajo de CI, la configuración de la pasarela, la publicación de una instrucción — la fija /init-build>"   # no solo al desplegar: un agente cambia sin despliegue
  orden: stack.md                   # <COMMAND_EVAL_GATE> vive allí, una vez
  compara_con: "<codigo | juez_con_referencia>"     # código siempre que la salida se pueda comparar por código
  corridas_de_confirmacion: <N>     # un caso que falla se repite antes de contar
  falla_cuando: "no se llega al umbral; o un caso promovido falla con la candidata en todas sus corridas de confirmación, pasara antes o no y dentro del umbral o no; o falla un caso de `no_puede_fallar`; o el proveedor del juez coincide con uno que juzga"   # lo que confirmó o corrigió una persona tiene que pasar; el que el motor no puede pasar sale por `retirar`, con su motivo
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
- **Lo que nadie aprueba se confirma en una pantalla de revisión**, con los casos de partida que escribió
  un agente: es una unidad `kind: ui` (dónde va en el orden: `cortar.md`), y una sola sirve
  a todos los motores: los construidos después la llevan en su `after`. **La unidad que cierra
  el bucle debe su prueba**: la pantalla de revisión o, sin ella, la unidad donde la persona aprueba, por
  los motores construidos antes que ella; cada motor posterior, por sí mismo.

## Cómo se prueba

La evidencia de cada motor con modelo es la de su `ENG-*` («Cómo se prueba»), con su perímetro
—las herramientas de verdad ligadas al modelo, del agente y de cada subagente, leídas del
agente en ejecución— y, en la unidad que cierra el bucle, su `eval_loop`. **Una herramienta de
más es un defecto aunque todo pase**: así llega por herencia una que escribe. Lo que este arnés
obliga a provocar —el perímetro, cada límite, el contenido con una instrucción dentro, un
destino sin declarar, el bucle de punta a punta desde la pantalla de revisión y la salud del
juez— lo deriva de este fichero la batería del plugin (`apoyo/bateria.md`).

## Antes de darlo por bueno

- Está dicho quién paga el modelo, con qué tope y qué pasa al agotarse.
- Si hay un principal: su fila y la de cada agente, con sus herramientas en el CATALOGO; sus límites por
  turno, qué le abre uno, quién aprueba lo que manda fuera y qué se hace si no puede. Cada `PROMPT-n` nombrado dice sus reglas.
- Cada herramienta propia dice cuándo sí, cuándo no y cuándo se niega.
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
  `si_no_puede_juzgar`; `caduca_a` y `salud_del_juez` dicen qué pasa. O vale sin juez, con su decisión y hasta cuándo.
- Al conjunto solo entran casos confirmados o corregidos por una persona, con su referencia, y
  los de partida de cada motor (`ENG-*`, `evaluacion.de_partida`), provisionales y los primeros
  de la cola de revisión; nunca los del juez. Un caso sale solo por `retirar` o por la regla de
  conservación.
- El tráfico hacia el juez tiene su `INT-*` y su decisión `irreversible: true`; quien revisa
  tiene su `PERM-*` y sus veredictos quedan auditados.
- La compuerta nombra su `compara_con`, sus corridas de confirmación y **dónde** corre.
- La pantalla de revisión existe como unidad, si algo se confirma en ella.
