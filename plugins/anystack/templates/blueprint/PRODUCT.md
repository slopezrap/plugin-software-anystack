---
product_name: "<NOMBRE>"
status: draft            # draft · approved. Solo lo pasa a approved una persona que lo ha leído
approved_by:             # estos tres los escribe la aprobación, nadie más
last_reviewed:
approved_through:        # la última entrada de DECISIONS.md cuando se aprobó («—» si no había)
platforms: [<LAS_QUE_TENGA: web, android, ios, cli, desktop>]
languages: [es]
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

| Actor | Quién es | Qué quiere conseguir | Qué lo limita |
|---|---|---|---|
| `<ACTOR>` | `<QUIÉN>` | `<OBJETIVO>` | `<LÍMITES>` |

Los roles y lo que puede cada uno se detallan en `comun/acceso.md`.

## 4. Qué entra en la v1

Solo lo que tiene que existir en la primera versión aceptable.

- `<CAPACIDAD>`

## 5. Qué queda fuera de la v1

Lista explícita.

- `<FUERA>`

## 6. Reglas de negocio que no se rompen

Cada una con su ID estable. Las citan las unidades y los ficheros de `compartido/`.

### BR-1 — `<NOMBRE_DE_LA_REGLA>`

**Regla:** `<EN_LENGUAJE_DE_NEGOCIO>`

**Por qué existe:** `<MOTIVO>`

**Un caso que vale:** `<EJEMPLO_CON_VALORES>`

**Un caso que no se permite:** `<CONTRAEJEMPLO_CON_VALORES>`

**Cómo se ve que se cumple:** `<EL_HECHO_OBSERVABLE>`

## 7. Principios de experiencia

- `<PRINCIPIO>`

## 8. Tono y palabras

- **Voz:** `<CERCANA · FORMAL · TÉCNICA…>`
- **Palabras que se usan siempre:** `<…>`
- **Palabras que no se usan nunca:** `<…>`

## 9. Restricciones legales, de cumplimiento o de seguridad

- `<RESTRICCIÓN>`

## 10. Calidad, con número

Lo que el producto promete medido, no adjetivado. Sin número todavía: `sin fijar`, y lo fija
`/init-build` con su entrada en `DECISIONS.md`.

| Qué | Número | Cómo se mide |
|---|---|---|
| `<TIEMPO_DE_RESPUESTA · DISPONIBILIDAD · VOLUMEN · FRESCURA_DE_UN_DATO…>` | `<NÚMERO_Y_UNIDAD>` | `<DÓNDE_SE_LEE>` |

## 11. Cómo se sabrá que funciona

| Métrica | Definición | Cómo se observa en la v1 |
|---|---|---|
| `<MÉTRICA>` | `<DEFINICIÓN>` | `<EVENTO_O_COMPROBACIÓN>` |

## 12. Supuestos

- `<SUPUESTO>`

## 13. Preguntas abiertas

Una pregunta abierta sobre la que se construye la contestará, sin decirlo, la primera unidad
que la toque. Antes de construir, cada una se contesta, se decide con su DEC-nnn o se deja
fuera de la v1.

| ID | Pregunta | Qué cambia si no se resuelve | Decisión |
|---|---|---|---|
| Q-1 | `<PREGUNTA>` | `<IMPACTO>` | `<PENDIENTE_O_DEC-NNN>` |

## Antes de darlo por bueno

- Se entiende sin leer código.
- La v1 se puede construir y comprobar, y la lista de fuera impide construir de más.
- Cada `BR-*` nombra un hecho observable y trae su contraejemplo.
- Ninguna decisión técnica va disfrazada de necesidad de producto.
