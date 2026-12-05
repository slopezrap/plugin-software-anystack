---
id: ENG-<motor>
kind: "<rules_engine | compute_engine | agent_graph>"
uses: [DOM-<entidad>]     # también otro ENG-* o PIPE-* que reutilice, y AGT-<arnes> si llama a un modelo
redactado_por: "<PERSONA | /blueprint AAAA-MM-DD>"
---

# ENG-<motor> — `<NOMBRE>`

> Un motor es el **único sitio** donde vive una decisión o un cálculo. Quien lo necesita lo
> llama por sus entradas y salidas; nadie lo reimplementa ni mira dentro.
>
> **`kind` es una lista cerrada**, porque de él depende cómo se prueba. Si llama a un modelo es
> un `agent_graph` y debe un conjunto de referencia con su umbral; si no, es determinista y
> debe tres literales observados.
>
> Para rellenar: borra las secciones de los otros dos tipos, y esta línea.

**La decisión o el número que produce:** `<UNA_SOLA_COSA>` · **De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

## Frontera

- **Es suyo:** `<la evaluación de las reglas · la precedencia · el cálculo · el grafo y su estado>`
- **No es suyo:** el esquema y la conservación del dato (`DOM-*`), la orquestación de la acción
  que lo llama (su unidad), las invariantes de todo el sistema (`comun/reglas.md`).

| Entra | De dónde | Contrato |
|---|---|---|
| `<campo>` | `DOM-<entidad>/VU-n` · `INT-<sistema>` | `<tipo lógico, unidad y regla>` |

| Sale | A dónde | Contrato |
|---|---|---|
| `<campo>` | `DOM-<entidad>` · un evento · una vista | `<tipo lógico y unidad>` |

```yaml
version: "1.0.0"
al_cambiar_de_version: "<recalcular | rellenar | fijar lo ya cerrado | volver a pasar el conjunto de referencia>"
traza_de_decision: "<dónde queda qué entró, qué regla ganó y qué salió>"
al_fallar: { error: "<ERR-<tipo> de comun/errores.md>", modo_degradado: "<valor seguro | denegar | bloquear la operación | último valor bueno>" }
```

---

## Si es `rules_engine`

| ID | Regla | Cita | Condición | Resultado | Prioridad |
|---|---|---|---|---|---:|
| R-1 | `<nombre>` | `<BR-n / DOM-x/INV-n>` | `<…>` | `<…>` | 1 |
| R-2 | `<nombre>` | `<…>` | `<…>` | `<…>` | 2 |

- **Orden y conflicto:** `<el orden de evaluación, y qué gana cuando casan dos: la primera · la
  de más prioridad · gana el «no»>`
- **Si no casa ninguna:** `<EL_RESULTADO_EXPLÍCITO>`. No hay caída por defecto sin escribir.
- **Explicación:** cada decisión devuelve qué regla ganó, con qué entradas y qué salió.

| Caso de borde | Entrada | Resultado | Cita |
|---|---|---|---|
| `<el valor frontera>` | `<…>` | `<…>` | `<…>` |
| `<falta una entrada opcional>` | `<…>` | `<…>` | `<…>` |

## Si es `compute_engine`

| ID | Transformación | Entrada | Fórmula | Salida | Unidad y precisión |
|---|---|---|---|---|---|
| T-1 | `<nombre>` | `<…>` | `<…>` | `<…>` | `<…>` |

```yaml
ventana: "<ninguna | 30 días móviles | mes natural | desde el origen>"
agregacion: "<suma | media | media ponderada | último valor | distintos>"
reproceso: "<recalcular es idempotente | solo se añade | reconstrucción entera>"
exactitud:
  representacion: "<decimal(18,2) | enteros en la unidad mínima | coma flotante>"
  redondeo: "<mitad arriba | mitad al par | truncar>"
  cuando_se_redondea: "<por línea | en el agregado>"     # una sola vez, en esa etapa
  moneda: "<código ISO | no aplica>"
invariantes: ["el agregado es la suma de su detalle", "<OTRA>"]
```

Recalcular la misma ventana con las mismas entradas da el mismo valor. Y la exactitud de aquí
coincide con el tipo con que su `DOM-*` lo guarda: un céntimo exacto en el motor y una coma
flotante en el almacén es un descuadre escrito.

```yaml
ejemplo_resuelto:               # se recalcula a mano al probar la unidad
  entradas: [{ id: "<id>", campo: "<valor>" }, { id: "<id>", campo: "<valor>" }]
  valor_del_motor: "<VALOR>"
  valor_guardado: "<VALOR>"     # iguales, literalmente
```

## Si es `agent_graph`

Cómo se construye cualquier motor con modelo —guardas, lo que trae el framework de agentes, el
catálogo de herramientas— está en `AGT-<arnes>` y no se repite aquí. Esto es el equipo de este
motor.

```yaml
patron: "<llamada_unica | grafo_fijo | bucle_de_agente>"   # ¿se conoce el camino de antemano?
alias_de_modelo: ["<ALIAS>"]            # un alias de la frontera de IA, nunca el nombre de un modelo
estado: { "<clave>": "<tipo lógico>" }
punto_de_control:
  donde: "<el recurso que guarda el estado de la ejecución>"   # nunca solo en memoria
  clave_de_hilo: "<la clave de correlación>"
herramientas: []                        # nombres del catálogo de AGT; [] salvo bucle_de_agente. Nunca un INT-*
subagentes: []                          # nombres de AGT, cada uno con su lista; [] salvo bucle_de_agente
instrucciones: [{ id: PROMPT-1, version: "1.0.0" }]
esquema_de_salida: "<el esquema CERRADO>"
verificador: "<el código que acepta o rechaza la salida SIN llamar a un modelo>"
limites: { max_pasos: <N>, max_llamadas_al_modelo: <N>, presupuesto: "<CANTIDAD_Y_UNIDAD>" }
criterio_de_parada: "<qué cuenta como terminado — los topes duros son los límites>"
evaluacion:
  conjunto_de_referencia: "<ruta, o el DOM-* que lo guarda cuando hay evaluación en vivo>"
  criterios: ["<CRITERIO>", "<CRITERIO>"]     # la rúbrica, con su versión
  umbral: 0.9
  en_vivo:                              # AGT/EVAL: tráfico real, juez de otro fabricante, una persona confirma
    juzgado: "<qué parte de las ejecuciones reales lee el juez — un número>"
    revisado: "todo lo que el juez suspende + <qué parte de lo que aprueba — un número>"
    no_aplica_porque: null              # solo si el verificador decide el ACIERTO y no solo la forma: di cómo
alternativa: "<el camino determinista cuando el grafo falla o no llega al umbral>"
```

| ID | Nodo | Papel | Lee del estado | Escribe | Alcanza |
|---|---|---|---|---|---|
| N-1 | `<nombre>` | `<…>` | `<clave>` | `<clave>` | — |
| N-2 | `<nombre>` | `<…>` | `<clave>` | `<clave>` | `INT-<sistema>` (nodo de código) |

| Arista | De | A | Condición |
|---|---|---|---|
| E-1 | N-1 | N-2 | `<condición, o la guarda del bucle>` |

- Toda ejecución se puede retomar desde su punto de control. Una `llamada_unica` no tiene
  estado intermedio: su punto de control es el registro guardado de la llamada —la fila de su
  traza, con la clave de su entrada—, y es lo que lee la evidencia. El resultado de producto
  vive en su `DOM-*`.
- **No es determinista**: nunca se afirma que dos ejecuciones den lo mismo. Su prueba es la
  evaluación en el umbral o por encima, un punto de control leído del almacén y una alternativa
  que se ha ejercitado de verdad.

---

## Cómo se prueba — `evidence/<ID>/result.json`, campo `engine_assertions`

Un fichero de nombre fijo, no un párrafo: quien revisa lo abre y recalcula una igualdad a mano.

**Determinista** — igualdad literal:

```json
{ "engine": "ENG-<motor>", "kind": "rules_engine", "produced_by": "<la orden exacta>",
  "input_value": "<observado>", "engine_value": "<observado>", "stored_value": "<observado>",
  "input_evidence": "<ruta>", "engine_evidence": "<ruta>", "stored_evidence": "<ruta>",
  "same_value": true }
```

**Con modelo** — evaluación, no igualdad:

```json
{ "engine": "ENG-<motor>", "kind": "agent_graph",
  "eval_result": { "golden_set": "<ruta>", "passed": 18, "total": 20, "threshold": 0.9 },
  "checkpoint_value": "<leído del almacén>", "checkpoint_evidence": "<ruta>",
  "fallback_tested": true, "fallback_evidence": "<ruta>",
  "tool_perimeter": { "declared": { "<motor>": ["<herramienta>"] },
                      "bound": { "<motor>": ["<herramienta>"] }, "evidence": "<ruta>" },
  "eval_loop": { "agent_providers": ["<leído de la traza>"], "judge_provider": "<leído de la traza>",
                 "judge_verdict_stored": "<leído del almacén>", "human_verdict": "correct",
                 "promoted_case": "<id>", "promoted_label": "<leída del conjunto>",
                 "gate_failed_cases": ["<copiados de la salida de la compuerta>"],
                 "retired": "<el estado del caso tras retirarlo>", "evidence": "<ruta>" } }
```

- `bound` se lee **del agente en ejecución**, no del código, y no contiene nada fuera de `declared`.
- `eval_loop` lo debe **la unidad que cierra el bucle** (`AGT-<arnes>`, sección EVAL).
- Datos reales por el camino declarado.

## Antes de darlo por bueno

- Frontera con lo suyo y lo que no; entradas y salidas con contrato, y la traza de decisión
  dice dónde queda.
- La forma de su prueba, la que le toca por su `kind`.
- Reglas con cita, precedencia y resultado por defecto, sin ambigüedad.
- Cálculo con representación, redondeo, etapa de redondeo y al menos una invariante.
- Con modelo: `patron`, alias, herramientas del catálogo, `limites` **con números**, esquema de
  salida, verificador, punto de control, conjunto de referencia con umbral y alternativa.
- Con modelo y una salida que es un juicio —extrae, busca, clasifica, resume, responde—:
  `en_vivo` con números, o un `no_aplica_porque` que diga cómo decide el acierto su verificador.
