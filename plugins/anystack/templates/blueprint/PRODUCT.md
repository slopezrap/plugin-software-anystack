---
product_name: "<NOMBRE>"   # si nadie se lo ha puesto, uno de trabajo, con su decisión
status: draft            # draft · approved: solo con el sí explícito de una persona que lo ha leído
approved_by:             # estos tres, vacíos hasta entonces: los escribe la aprobación, nadie más
last_reviewed:
approved_through:        # la última entrada de DECISIONS.md al aprobarlo («—» si no había)
platforms: [<LAS_QUE_TENGA: web, android, ios, cli, desktop>]
languages: [<LOS_QUE_TENGA: es, en…>]
redactado_por: "<PERSONA | /blueprint AAAA-MM-DD>"
---

# PRODUCT.md — <NOMBRE>

> Prosa de producto. Ni componentes, ni tablas, ni endpoints, ni frameworks, salvo que sean
> una restricción de negocio de verdad.

## 1. Qué es

`<NOMBRE>` es `<DOS_O_TRES_FRASES>`: qué problema resuelve, qué tarea deja completar, qué
resultado observable obtiene quien lo usa y en qué se diferencia de hacerlo a mano.

## 2. Por qué existe

- **El problema:** `<DOLOR_O_NECESIDAD>`
- **Lo que cuesta no resolverlo:** `<QUÉ_PASA_HOY_SIN_ESTO>`
- **El resultado que se busca:** `<QUÉ_TIENE_QUE_MEJORAR>`

## 3. Para quién

| Actor | Quién es | Qué quiere conseguir | Qué resultado ve | Cómo lo hace hoy | Qué lo limita |
|---|---|---|---|---|---|
| `<ACTOR>` | `<QUIÉN>` | `<OBJETIVO>` | `<RESULTADO_OBSERVABLE>` | `<A_MANO_O_CON_QUÉ>` | `<LÍMITES>` |

Los roles y lo que puede cada uno se detallan en `comun/acceso.md`.

## 4. Qué entra en la v1

Solo lo que tiene que existir en la primera versión aceptable.

- `<CAPACIDAD>`

## 5. Qué queda fuera de la v1

Lo que parece útil y no entra, cosa a cosa: es el freno que impide construir de más.

- `<FUERA>`

## 6. Reglas de negocio que no se rompen

Cada una con su ID estable: la citan las unidades y los ficheros de `compartido/`.

### BR-1 — `<NOMBRE_DE_LA_REGLA>`

**Regla:** `<EN_LENGUAJE_DE_NEGOCIO>`

**Por qué existe:** `<MOTIVO>` · **Cuándo se aplica:** `<SIEMPRE, O EN QUÉ CONTEXTO>`

**Un caso que vale:** `<EJEMPLO_CON_VALORES>`

**Un caso que no se permite:** `<CONTRAEJEMPLO_CON_VALORES>`

**Cómo se ve que se cumple:** `<EL_HECHO_OBSERVABLE>`

## 7. Principios de experiencia

- `<PRINCIPIO, que se pueda comprobar: «quien lo usa sabe siempre qué ha pasado, qué puede hacer después y si lo suyo está guardado»>`

## 8. Tono y palabras

- **Voz:** `<CERCANA · FORMAL · TÉCNICA…>`
- **Palabras que se usan siempre:** `<…>`
- **Palabras que no se usan nunca:** `<…>`

## 9. Restricciones

Lo innegociable: legal, de cumplimiento, de privacidad, de seguridad o de accesibilidad; y una
tecnología impuesta, un presupuesto, una región, una conexión intermitente, unos dispositivos,
un plazo o el equipo que hay.

- `<RESTRICCIÓN, Y DE DÓNDE VIENE — una norma, con la página oficial donde se leyó, o «sin contrastar»>`

## 10. Calidad, con número

Lo que el producto promete medido, no adjetivado. Sin número todavía: `sin fijar`, y lo fija
`/init-build` con su entrada en `DECISIONS.md`. El orden dice cuál gana cuando dos chocan.

| Orden | Qué | Número | Cómo se mide |
|---:|---|---|---|
| 1 | `<PRIVACIDAD · DISPONIBILIDAD · TIEMPO_DE_RESPUESTA · VOLUMEN · FRESCURA_DE_UN_DATO · COSTE…>` | `<NÚMERO_Y_UNIDAD>` | `<DÓNDE_SE_LEE>` |

## 11. Cómo se sabrá que funciona

| Métrica | Definición | Cómo se observa en la v1 |
|---|---|---|
| `<MÉTRICA>` | `<DEFINICIÓN>` | `<EVENTO_O_COMPROBACIÓN>` |

## 12. Supuestos y riesgos

- `<SUPUESTO>`

| Riesgo de producto | Impacto | Probabilidad | Qué lo mitiga | La señal de que ha pasado |
|---|---|---|---|---|
| `<RIESGO>` | `<…>` | `<…>` | `<…>` | `<…>` |

Los riesgos técnicos y de operación van a `obra/stack-infra.md`, que rellena `/init-build`.

## 13. Preguntas abiertas

Una pregunta abierta sobre la que se construye la contestará, sin decirlo, la primera unidad
que la toque. Antes de construir, cada una se contesta, se decide con su DEC-nnn o se deja
fuera de la v1. Un sistema de fuera que aún no se sabe cuál es se decide así: su `INT-*`, «sin nombrar».

| ID | Pregunta | Qué cambia si no se resuelve | Decisión |
|---|---|---|---|
| Q-1 | `<PREGUNTA>` | `<IMPACTO>` | `<PENDIENTE_O_DEC-NNN>` |

## Antes de darlo por bueno

- Se entiende sin leer código.
- Cada actor dice qué quiere conseguir, qué resultado ve y qué lo limita.
- La v1 se puede construir y comprobar, y la lista de fuera impide construir de más.
- Cada `BR-*` nombra un hecho observable y trae su contraejemplo.
- Ninguna decisión técnica va disfrazada de necesidad de producto.
