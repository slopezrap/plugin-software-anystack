---
id: DOM-<entidad>
uses: []                 # otros ficheros de compartido/ que éste necesita para entenderse
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# DOM-<entidad> — `<NOMBRE_EN_EL_NEGOCIO>`

> Una entidad del negocio, entera en un fichero: qué es, qué no puede dejar de ser cierto, por
> qué estados pasa y dónde vive su dato. Sin pantallas y sin endpoints.

## Qué es

`<LA_DEFINICIÓN_COMO_LA_ENTIENDE_EL_NEGOCIO>`

- **Se llama:** `<singular>` / `<plural>`. **No se llama:** `<alias ambiguos, prohibidos>`.
- **De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

| Atributo | Qué significa | Obligatorio | Un valor que vale |
|---|---|:-:|---|
| `<atributo>` | `<significado>` | sí/no | `<ejemplo>` |

**Relaciones:** `<A pertenece a B cuando…>`

## Lo que nunca deja de ser cierto

### INV-1 — `<NOMBRE>`

**Invariante:** `<LO_QUE_NUNCA_PUEDE_SER_FALSO>`

**Un caso que vale:** `<…>` · **Uno que no se permite:** `<…>`

**Cómo se impone:** `<una restricción del almacén, una validación del servicio — sin implementarla aquí>`

## Ciclo de vida

Sin estados, la sección dice «No tiene estados» y se queda solo con «A la vez y a destiempo»,
que hace falta igual si la entidad se modifica o se borra. Si solo se crea y se lee: «No
tiene: solo se crea y se lee».

**Nace en:** `<el estado inicial>`.

| Estado | Qué significa | Lo ve el usuario | Se guarda | Final |
|---|---|:-:|:-:|:-:|
| `<estado>` | `<significado único>` | sí/no | sí/no | sí/no |

**Transiciones permitidas** — quien ejecuta una cita su `TR-n`:

| ID | De | Con | A | Quién | Condición | Efecto |
|---|---|---|---|---|---|---|
| TR-1 | `<a>` | `<evento>` | `<b>` | `<rol o sistema>` | `<condición>` | `<efecto>` |

**Transiciones prohibidas** — cada una es una prueba negativa, con el error que debe dar:

| ID | De | A | Por qué | Error |
|---|---|---|---|---|
| TP-1 | `<a>` | `<c>` | `<motivo>` | `<ERR-conflicto — el TIPO; el mensaje concreto lo pone la unidad que la intenta>` |

**A la vez y a destiempo:** si dos acciones tocan lo mismo a la vez, `<REGLA>`; si el cliente
va atrasado o sin conexión, `<REGLA>`.

## Dato

**El almacén es la fuente de la verdad tras cada escritura.**

```yaml
almacen:
  clase: "<base de datos relacional | documental | registro de eventos | almacén de estado | libro mayor | sistema externo | ficheros>"
  recursos: ["<tabla_o_colección>"]
  propiedad: "<usuario | inquilino | global | sistema>"
  datos_personales: <true | false>    # si true: qué campos, quién los ve, si van cifrados, qué queda auditado y qué pasa al borrar y al exportar
  categoria_especial: "<salud, alergias, menores… — qué campos>"     # estos tres se borran si no toca
  consentimiento: "<cómo se pide, dónde queda y qué pasa si se retira>"
  encargados: ["<el INT-* que recibe este dato>"]
  conservacion: "<CUÁNTO SE GUARDA, Y QUÉ DESAPARECE Y QUÉ SE QUEDA CUANDO SE BORRA EL REGISTRO O LA CUENTA DE SU DUEÑO>"
camino_de_escritura: ["<la acción o el PIPE-* que escribe>", "<recurso>"]
como_se_genera: "<migración | semilla | relleno | trabajo | escritura por la API | acción de usuario | reproducción de eventos>"
```

| Campo | Tipo lógico | Obligatorio | Único | Cambia | Por defecto | Regla |
|---|---|:-:|:-:|:-:|---|---|
| `id` | identificador | sí | sí | no | generado | `<…>` |
| `<campo>` | `<tipo — con su unidad, precisión, moneda o zona si es una fecha, un importe o una medida>` | sí/no | sí/no | sí/no | `<…>` | `<…, y su límite o caducidad>` |

**Un valor calculado dice dónde queda guardado**, o «se recalcula» y qué `ENG-*` lo hace: un
segundo cálculo casi nunca coincide con el primero.

**Contrato de valor único** — cada dato que alguien ve, con sus coordenadas. Dónde aparece en
cada pantalla lo dice esa pantalla, citando el `VU`:

| ID | Dato de negocio | En el almacén | En la API | Invariante |
|---|---|---|---|---|
| VU-1 | `<dato>` | `<recurso>.<campo>` | `<ruta.de.la.respuesta — la fija /build-unit>` | el mismo valor para el mismo usuario y los mismos permisos |

**Consultas que se van a hacer:**

| Consulta | Para qué | Quién la ve | Filtro | Orden | Paginación | Volumen esperado | Caché |
|---|---|---|---|---|---|---|---|
| `<nombre>` | `<uso>` | `<PERM-n>` | `<filtro>` | `<orden>` | `<tamaño de página, o «ninguna»>` | `<cuántos>` | `<cuándo se invalida, o «ninguna»>` |

**Semilla mínima para comprobar** —se escribe por el camino real, nunca desde el cliente—:

```yaml
escenarios:
  - nombre: vacio
    registros: []
  - nombre: lleno
    registros: [{ id: "<id>", dueno: "<usuario>", campo: "<valor>" }]
  - nombre: de_otro          # lo que la segunda identidad no debe ver
    registros: [{ id: "<id>", dueno: "<otro>", campo: "<valor>" }]
  # y los que provoquen algo de esta entidad: el que hace fallar una regla, el de conflicto
  # —dos cambios a la vez—, el desactualizado —un dato que llega tarde—; o «no aplica»
```

## Antes de darlo por bueno

- Un solo nombre para el concepto, y los alias ambiguos, prohibidos.
- Cada invariante tiene su contraejemplo.
- Cada estado tiene un significado único, y solo existen las transiciones escritas.
- Cada transición prohibida tiene su error, y ese error existe.
- Si la entidad cambia después de nacer, «A la vez y a destiempo» tiene sus dos reglas.
- Lo que se conserva y lo que se borra está dicho, con número, también al borrar el registro o
  la cuenta de su dueño.
- Cada dato visible tiene su fila de valor único.
- Cada atributo, estado, condición de una transición y métrica que sale de aquí tiene su campo en la tabla.
- Cada plazo —borrar, recordar, reintentar— dice qué lo ejecuta y qué unidad lo construye.
- Lo que se guarda y lo que se ve de cada estado no se contradicen.
- La semilla crea cada escenario que una unidad tiene que provocar: vacío, lleno, de otro, y el
  de error, conflicto o desactualizado si los tiene.
