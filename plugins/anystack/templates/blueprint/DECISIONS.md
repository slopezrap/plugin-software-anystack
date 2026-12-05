# DECISIONS.md — lo que se decidió por el camino

> Cada decisión —de producto, o de cómo que heredan otras unidades— tomada al escribir o al
> construir el blueprint. La que no escapa de su unidad va a su `evidence/<ID>/result.txt`, en
> una línea `decisión:`. Aquí se guarda el porqué; el qué vive en el fichero que nombra
> `written_to`. Las entradas nuevas se añaden al final del fichero.

## Reglas

Las completas, en `apoyo/decidir.md` del plugin. Aquí, una línea por regla:

- **Solo se añade.** Una decisión no se edita ni se borra: la revierte una nueva que la
  sustituye (`supersedes`), y la vieja queda como historia.
- `decided_by` es una persona solo si decidió ella; si no, el apoyo que hubo: `derivada:` —una
  línea de una persona que prohíbe la alternativa—, `inclinada:` —una que solo inclina—, las
  dos con su `fichero:línea` en `measured_by`, o `juicio:`. **Llamar `derivada` a un juicio es
  el error grave.**
- Ninguna decisión de la obra es fuente de otra: ni la entrada ni las reglas de su
  `written_to` se citan para derivar.
- Toda decisión debe la alternativa que descartó y un `trip_wire`.
- Lo irreversible —la lista de `decidir.md` §2— lleva `irreversible: true`, y lo mira una
  persona antes de que la oleada suba.
- Una decisión, una entrada, con su sección y su fila en el índice.

## Los campos

| Campo | Qué dice |
|---|---|
| `trigger` | Qué forzó la decisión. `/design-ref` marca la de un rediseño con `trigger: /design-ref` y la de su cierre con `trigger: /design-ref cierre <DEC-ID>`: ese par distingue un rediseño abierto de uno cerrado. |
| `unidad` | El ID de la unidad en la que se tomó. Por él encuentra `review-unit` las decisiones de la unidad que revisa. |
| `reopens` | Unidades con evidencia —firmada o no— cuya evidencia ya no prueba lo que dice. Casi siempre porque cambió su contrato; un rediseño las reabre con el contrato intacto, y van aquí igual. `/reslice` obedece esta lista sin volver a comparar. Un cambio en `comun/` la exige escrita: ahí no se deduce sola. |
| `lote` | Todas las pantallas de un rediseño. Por él se mide si el rediseño sigue abierto: `reopens` no vale para eso, porque en el primer diseño ninguna tiene evidencia y sale vacío. |

## Antes de dar una entrada por buena

- `decided_by` nombra a una persona, o el apoyo que de verdad hubo, con su `fichero:línea` en
  `measured_by` para `derivada` e `inclinada`.
- Ninguna `derivada` cita como fuente otra decisión de la obra ni una regla de su `written_to`.
- Lo irreversible lleva `irreversible: true`.
- Tiene `rejected_alternative`, `trip_wire` y su **por qué**.
- Su `written_to` no está vacío: vacío, la decisión no se aplicó, y no debe quedarse así.
- Si contradice una anterior, la declara en `supersedes`; si invalida evidencia, en `reopens`.

## Índice

Una fila por decisión, en una línea que se sostenga sola: que conteste la pregunta que la
motivó, no que la etiquete. «Borrado lógico en pedidos y facturas» sirve; «Se adopta borrado
lógico» no dice para qué. Este índice se lee entero en cada unidad: con filas largas deja de caber.

| ID | Fecha | Decisión | Sustituye | Escrita en |
|---|---|---|---|---|
| DEC-001 | AAAA-MM-DD | `<UNA_LÍNEA>` | `<DEC-0NN \| —>` | `<IDs>` |

## DEC-001 — `<NOMBRE>`

```yaml
id: DEC-001
date: AAAA-MM-DD
decided_by: "<PERSONA | derivada: REGLA | inclinada: REGLA | juicio: RAZÓN>"
irreversible: false
trigger: "<un hueco que decidió la obra | conversación | /blueprint | /audit-blueprint | contrato de oleada | /audit-product AUDIT-<fecha> | /reslice | /new-unit <ID> | /design-ref | /design-ref cierre <DEC-ID>>"
unidad:                         # la unidad en la que se tomó, si se tomó construyendo una
rejected_alternative: "<lo que no se eligió>"
trip_wire: "<la condición observable que la invalidaría, y qué comprobación de las que ya corren tropezaría con ella>"
measured_by: "<derivada / inclinada: el fichero:línea citado, obligatorio. Si el porqué descansa en algo observado: la orden exacta y su salida, o la ruta que los guarda. En un juicio o una decisión de persona, se omite>"
supersedes: []                  # DEC-* anteriores que ésta revierte
written_to: [<ID>, <ID>]        # los ID cuyos ficheros llevan ahora esta verdad. Vacío: no se aplicó
reopens: []                     # unidades con evidencia que esta decisión invalida
lote: []                        # solo en una entrada de /design-ref: todas las pantallas del rediseño, tengan o no evidencia
sin_design_ref: []              # pantallas que se dejan sin diseño a propósito: las escribe /design-ref, o la decisión que corta un esqueleto andante en ruta de depuración
```

**Decisión:** `<QUÉ_SE_DECIDIÓ, en lenguaje de producto>`

**Por qué:** `<EL_RAZONAMIENTO — es la parte que si no se pierde>`

**Qué sustituye:** `<LO_QUE_ERA_CIERTO_ANTES, o «nada: terreno nuevo»>`

**Consecuencia:** `<QUÉ_HUBO_QUE_CAMBIAR: ficheros editados, unidades que vuelven a probarse>`
