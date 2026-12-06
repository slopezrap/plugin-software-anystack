---
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# comun/reglas.md — lo que vale en todo el sistema

> Las invariantes que ninguna unidad puede romper porque no son de ninguna; la de una sola
> entidad va en su `DOM-*`. Un área que no aplica se dice con su porqué —«Aislamiento: no
> aplica, el producto es de un solo inquilino»—: así no se confunde con lo olvidado.

## CORE-1 — `<NOMBRE>`

**Área:** `<identidad · aislamiento · tiempo · idempotencia · auditoría · trazabilidad · consistencia>`

**Regla:** `<LA_INVARIANTE>`

**De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

**Protege de:** `<EL_RIESGO>`

**Un caso que vale:** `<…>` · **Uno que se rechaza:** `<…>`

**Cómo se ve que se cumple:** `<UN_TEST, UN_REGISTRO, UNA_RESTRICCIÓN_DEL_ALMACÉN O UN_COMPORTAMIENTO_VISIBLE>`

## Para rellenar — bórralo al escribir los CORE-n

Lo que suele faltar en cada área:

- **Identidad y propiedad.** Cada dato privado tiene dueño o una regla explícita de quién lo
  ve. Ninguna operación se fía de un identificador de usuario que manda el cliente cuando hay
  sesión.
- **Aislamiento.** Lo que es de un inquilino se filtra por inquilino al leer **y** al escribir.
- **Tiempo.** Cada fecha de negocio dice su zona horaria y de dónde sale.
- **Idempotencia.** Lo que se puede repetir —una operación, una llamada a fuera— dice con qué
  clave se reconoce la repetición.
- **Auditoría.** Las acciones críticas dejan quién, sobre qué, qué hizo, cómo acabó y cuándo.
- **Trazabilidad.** Un fallo que no se recupera queda en el registro con lo necesario para
  seguirle el rastro.
- **Consistencia.** Una operación que cambia varias cosas en el almacén las deja todas o
  ninguna; si además toca algo de fuera que no se puede deshacer, dice cómo se compensa.

## Antes de darlo por bueno

- Cada regla es de todo el sistema, no de una pantalla.
- Cada regla dice cómo se observa, con un caso que vale y uno que se rechaza.
- Identidad y aislamiento no descansan solo en la interfaz.
- Las acciones críticas dejan su rastro de auditoría.
