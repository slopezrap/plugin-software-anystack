# DECISIONS.md — lo que se decidió por el camino

> Las decisiones —de producto, o de cómo— que hereda otra unidad o que son irreversibles,
> tomadas al escribir el blueprint o al construir. La que no sale de su unidad y no es
> irreversible va a su `evidence/<ID>/result.txt`, en una línea `decisión:`, si la unidad está
> en curso; si no, solo a su fichero (`decidir.md` §4). Aquí se guarda el
> porqué, que en un chat se pierde al compactar; el qué vive en los ficheros de su `written_to`.
> Cada entrada nueva va al final del fichero, con su fila en el índice.

## Reglas

Las completas, en `apoyo/decidir.md` del plugin. Toda entrada cumple éstas:

- **Solo se añade.** Una decisión commiteada no se edita ni se borra: la revierte otra que la
  nombra en `supersedes`, y la vieja queda como historia.
- **Una decisión, una entrada**, con su sección `## DEC-nnn` y su fila en el índice.
- **`decided_by` dice el apoyo que hubo, no uno mejor.** Una persona, solo si decidió ella; si
  no, `derivada:` —una línea de una persona que prohíbe la alternativa—, `inclinada:` —una que
  solo inclina—, las dos con su `fichero:línea` en `measured_by`, o `juicio:`. Llamar
  `derivada` a un juicio es el error grave: por esa palabra decide quien lee cuánto mirar.
- **Ninguna decisión de la obra es fuente de otra**: ni la entrada —tampoco una `derivada`— ni
  las reglas de su `written_to` se citan para derivar. `PRODUCT.md` aprobado sí cuenta, hasta
  su `approved_through`.
- **Lleva la alternativa que descartó, su `trip_wire` y su porqué.** Sin ellos es una opinión.
- **Lo irreversible** —la lista de `decidir.md` §2— lleva `irreversible: true`: lo mira una
  persona antes de que la oleada suba, o en modo autónomo sale lo primero en su resumen.
- **Su `written_to` no está vacío**: vacío, la decisión no se aplicó.

## Los campos

Los que no se explican solos:

| Campo | Qué dice |
|---|---|
| `trigger` | Qué la forzó: `/init-build` o `/build-unit <ID>` si fue un hueco que decidió la obra, `conversación`, `/blueprint`, `/audit-blueprint`, `contrato de oleada`, `/audit-product AUDIT-<fecha>-<commit>`, `/reslice`, `/higiene`, `/new-unit <ID>`, `/design-ref` o `/design-ref cierre <DEC-ID>`. `/design-ref` a secas marca la entrada de un rediseño, y la otra, su cierre: ese par distingue un rediseño abierto de uno cerrado. |
| `unidad` | El ID de la unidad en la que se tomó. Por él encuentra `review-unit` las decisiones de la unidad que revisa. |
| `measured_by` | En una `derivada` o una `inclinada`, el `fichero:línea` citado: sin él, se trata como un juicio. Si el porqué descansa en algo observado, la orden exacta y su salida, o la ruta que las guarda. En un juicio o una decisión de persona, no va. |
| `trip_wire` | La condición observable que la invalidaría, y cuál de las comprobaciones que ya corren tropezaría con ella. |
| `written_to` | Dónde quedó su qué, por ID: la regla o la unidad que reescribió; `PRODUCT.md`, por su `BR-n` o como `PRODUCT.md §<n>`; un cómo que escapa, `stack.md/Patrones` o su `ARM-n`. Una unidad no lee el registro entero: por esos ID encuentra lo que la toca (`decidir.md` §6). |
| `reopens` | Unidades con evidencia —firmada o no— cuya evidencia ya no prueba lo que dice. Casi siempre porque cambió su contrato; un rediseño las reabre con el contrato intacto, y van aquí igual. `/reslice` obedece esta lista sin volver a comparar. Un cambio en `comun/` la exige escrita: ahí no se deduce sola. La entrada nombra —en su `written_to` o en su cuerpo— la regla que cita cada unidad o el criterio suyo que cambió: sin eso se rehace entera (`skills/build-unit/retirar-prueba.md` §Rehacer, del plugin). |
| `lote` | Solo en una entrada de `/design-ref`: todas las pantallas del rediseño, tengan o no evidencia. Por él se mide si sigue abierto, no por `reopens`, que en un primer diseño sale vacío: ninguna tiene evidencia. |
| `sin_design_ref` | Pantallas `kind: ui` que se quedan sin diseño a propósito. Es lo único que deja entrar en una oleada a una con el `design_ref` vacío. Lo escribe `/design-ref`, o la decisión que pinta un esqueleto andante en una ruta de depuración. |

## Índice

Una fila por decisión, en una línea que se sostenga sola: que conteste la pregunta que la
motivó, no que la etiquete. «Borrado lógico en pedidos y facturas» sirve; «Se adopta borrado
lógico» no dice para qué. El índice lo leen entero el contrato de cada oleada y las pasadas de
conjunto —una unidad busca solo lo que la nombra (`decidir.md` §6)—: con filas largas deja de
caber, y `/status` avisa de las que pasan de 200 caracteres.

| ID | Fecha | Decisión | Sustituye | Escrita en |
|---|---|---|---|---|
| DEC-001 | AAAA-MM-DD | `<UNA_LÍNEA>` | `<DEC-0NN \| —>` | `<IDs>` |

## DEC-001 — `<NOMBRE>`

```yaml
id: DEC-001
date: AAAA-MM-DD
decided_by: "<PERSONA | derivada: LÍNEA DE UNA PERSONA | inclinada: LÍNEA | juicio: RAZÓN>"
                                # en un cómo, la derivada puede citar un HECHO DEL PROYECTO
irreversible: false
trigger: "<uno de los de «Los campos»>"
unidad:                         # si se tomó construyendo una
rejected_alternative: "<lo que no se eligió>"
trip_wire: "<la condición observable, y la comprobación que tropezaría con ella>"
measured_by: "<el fichero:línea citado, o la orden y su salida; ver «Los campos»>"
supersedes: []                  # DEC-* anteriores que ésta revierte
written_to: [<ID>, <ID>]        # los ID cuyos ficheros llevan ahora esta verdad
reopens: []
lote: []                        # solo en una entrada de /design-ref
sin_design_ref: []
```

**Decisión:** `<QUÉ_SE_DECIDIÓ; si es de producto, en lenguaje de producto>`

**Por qué:** `<EL_RAZONAMIENTO: la parte que, sin esta entrada, se pierde. Cuándo va sola bajo el YAML, en una línea: decidir.md §4>`

**Qué sustituye:** `<LO_QUE_ERA_CIERTO_ANTES —una decisión, o lo que decía el original—, o «nada: terreno nuevo»>`

**Consecuencia:** `<QUÉ_HUBO_QUE_CAMBIAR: ficheros editados, unidades que vuelven a probarse>`
