---
id: JOUR-<recorrido>
pantallas: [SCR-nnn, SCR-nnn]     # las que cruza, en orden
uses: []
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# JOUR-<recorrido> — `<NOMBRE>`

> Un recorrido completo de un actor, de un estado inicial a un resultado: se anda de punta a
> punta para comprobar que la navegación encaja y que el mismo dato se ve igual en todas.

**Quién y para qué:** `<ACTOR>` quiere `<OBJETIVO>`. **De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

**De dónde parte:** con el rol `<ROL>`, con `<DATO_PREVIO_O_SEMILLA>`, en `<SCR-nnn>`.

| Paso | Pantalla | Qué hace el actor o el sistema | Qué pasa | Reglas |
|---:|---|---|---|---|
| 1 | SCR-nnn | `<acción>` | `<resultado>` | `<IDs, y el VU de cada dato que cambia o se ve>` |
| 2 | SCR-nnn | `<acción>` | `<resultado>` | `<IDs>` |

**Ramas:**

| Rama | Cuándo | Qué pasa | Cómo se sale | Reglas |
|---|---|---|---|---|
| A1 | `<condición>` | `<…>` | `<…>` | `<ERR-…>` |

Las que suele tener —cada una, una fila o «no aplica»—: cancelar, no hay datos, permiso
denegado, un error, se pierde la red, un conflicto con otro cambio.

**Termina bien cuando:** `<EL_RESULTADO_OBSERVABLE>`

**Si el actor lo deja a medias:** `<QUÉ_SE_CONSERVA_Y_QUÉ_NO>`

**Cómo se comprueba:** se anda de punta a punta en la app real, con el dato de «De dónde parte»
creado por el camino real: cada paso, cada rama y el abandono.

## Antes de darlo por bueno

- Empieza y acaba en estados claros.
- Cada paso nombra una pantalla que existe, y ni un permiso ni un dato que falte lo hace
  imposible.
- Cada dato que pasa de una pantalla a otra lleva su `VU`.
- Cada rama de error cita su error, y el abandono dice qué se conserva.
