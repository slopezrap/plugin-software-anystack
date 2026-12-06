---
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# comun/armazon.md — lo que comparten todas las pantallas

> Lo que hace que todas las pantallas sean un solo producto, y la convención de la API propia.
> Un producto sin pantallas deja solo ARM-5 y dice que lo demás no aplica.
>
> Un componente compartido que falta se añade aquí primero, con su decisión, y se construye una vez.

## ARM-1 — El marco

**Regla:** toda pantalla se pinta dentro del marco común: `<cabecera, navegación principal, pie
o barra de pestañas, y dónde se ve quién está dentro>`. Ninguna pantalla trae su copia.

| Plataforma | Forma del marco |
|---|---|
| web | `<…>` |
| android / ios | `<…>` |

## ARM-2 — El mapa de navegación

**Regla:** las entradas, su orden y quién las ve. Toda pantalla se alcanza desde este mapa o es
un punto de entrada; una a la que no enlaza nadie es un hueco.

| Entrada | Lleva a | La ve (`PERM-*`) | Orden |
|---|---|---|---:|
| `<ETIQUETA>` | `<SCR-nnn>` | `<PERM-n>` | 1 |

## ARM-3 — Los componentes compartidos

**Regla:** antes de dibujar un patrón, se usa el inventario.

| Componente | Para qué | Estados que soporta | Dónde vive, una vez construido |
|---|---|---|---|
| `<Botón>` | `<acciones principales>` | normal · cargando · deshabilitado | `<RUTA — la fija /init-build>` |
| `<EstadoVacío>` | `<listas sin datos>` | icono + mensaje + acción | `<RUTA — la fija /init-build>` |
| `<EstadoError>` | `<errores recuperables>` | mensaje + reintentar | `<RUTA — la fija /init-build>` |

## ARM-4 — Rutas y enlaces

**Regla:** `<la única convención: forma de la ruta, plural para listas y singular para el
detalle, un solo término por entidad, y la forma del enlace profundo en móvil>`. Excepciones:
`<ninguna, o la lista>`.

## ARM-5 — La API propia

**Regla:** `<lo que cumple todo endpoint del producto: ruta base, envoltorio de la respuesta,
forma del error —la de comun/errores.md—, cómo se autentica, cómo se pagina — la fija
/init-build>`. Es para la API del producto; los sistemas de fuera van en su `INT-*`.

## ARM-6 — Tokens y formato

- **Tokens:** `<el fichero ejecutable del que salen color, tipografía, espaciado, radios y
  sombras — la fija /init-build>`. Las pantallas usan tokens, nunca valores sueltos. Una copia
  para las maquetas va aguas abajo de ese fichero, nunca al revés.
- **Formato:** `<el único módulo que da formato a fechas, moneda y números — la fija
  /init-build>`. Dos pantallas no enseñan el mismo valor con formato distinto.

## ARM-7 — Lo que cumple toda pantalla

- **Estados:** toda pantalla que lee datos tiene `cargando`, `vacio`, `error` y `lleno`, salvo
  que su unidad diga por qué no. Lo que ve quien no tiene permiso no es un quinto estado: lo
  dice el «Al denegar» de su `PERM-*`.
- **Accesibilidad:** `<teclado, etiquetas, contraste mínimo, lector de pantalla, tamaño mínimo
  de toque — con número donde lo haya>`
- **Adaptación:** `<los cortes de ancho y qué cambia en cada uno>`
- **Idiomas:** `<los de PRODUCT.md, y de dónde salen los textos>`

## Antes de darlo por bueno

- Cada regla se puede comprobar con una captura, un recorrido, una ruta o una llamada.
- El mapa cubre todas las pantallas del plan.
- El inventario nombra estados, no solo componentes.
- La unidad de fundación que construye el armazón cita estos ID.
