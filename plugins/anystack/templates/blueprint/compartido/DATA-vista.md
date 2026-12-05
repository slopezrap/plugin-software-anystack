---
id: DATA-<vista>
uses: [DOM-<entidad>]
redactado_por: "<PERSONA | /blueprint AAAA-MM-DD>"
---

# DATA-<vista> — `<NOMBRE>`

> Una lectura que junta, filtra o agrega una o más entidades: un listado, un resumen, un total. El dato de **una** entidad vive en la sección
> «Dato» de su `DOM-*`; aquí va solo lo que es de la vista.

**Qué enseña:** `<QUÉ_DEVUELVE_Y_EN_QUÉ_ORDEN>`

**De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

| ID | Campo que se ve | Origen | Transformación | Quién lo ve |
|---|---|---|---|---|
| VU-1 | `<campo>` | `DOM-<entidad>/VU-n` | `<ninguna · suma · formato…>` | `<PERM-n>` |

- **Filtros, orden y paginación:** `<…>` · **Volumen esperado:** `<cuántos>`
- **Qué registros ve cada rol:** `<…>`
- **Si se guarda o se calcula al leer:** `<una proyección con su regla de invalidación · se
  calcula>`. Un agregado lo produce su `ENG-*`; aquí no se repite la fórmula.
- **Cuánto puede tardar en estar al día:** `<NÚMERO, o «al instante»>`

## Antes de darlo por bueno

- Cada campo tiene origen en un `VU` de una entidad.
- Filtros, orden y permisos están dichos.
- Un valor derivado cita el motor que lo produce.
