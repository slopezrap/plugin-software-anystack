# El blueprint: qué va dónde

> Léeme antes de escribir o leer un fichero de esta carpeta. Los moldes con la forma exacta de
> cada fichero los trae el plugin, en `templates/blueprint/`. La lista «Antes de darlo por
> bueno» del final de cada molde no va en el fichero: se juzga desde el molde. Si rellenas a
> mano un fichero copiado del molde, bórrala al terminar.

El blueprint es la intención de producto. De él se deriva el código, y no al revés. Tiene tres
zonas, y la zona dice **cuándo se lee**:

```
blueprint/
  PRODUCT.md      qué es, para quién, qué entra y qué no, y las reglas BR-*
  ORIGINAL.md     las palabras de quien lo pide, tal cual. Opcional
  DECISIONS.md    lo que se decidió por el camino, con su porqué. Solo se añade

  comun/          lo que vale para TODO el producto. Se lee entero en cada unidad
    reglas.md       identidad, aislamiento, tiempo, auditoría, idempotencia   CORE-n
    acceso.md       roles, matriz de permisos, sesión, identidades de prueba  PERM-n
    errores.md      la forma común de un error y sus tipos                    ERR-<tipo>
    armazon.md      marco, navegación, componentes, rutas, API, tokens       ARM-n
    agentes.md      el principal, los bloques, el estado. Solo si hay        AGE-n
                    agentes que trabajan para una persona

  compartido/     lo que usan dos o más unidades. Un fichero por cosa;
                  se lee solo si la unidad lo nombra en su `uses`
    DOM-<entidad>.md     qué es, invariantes, ciclo de vida y su dato
    DATA-<vista>.md      una lectura que junta o agrega entidades
    INT-<sistema>.md     un sistema de fuera
    ENG-<motor>.md       un motor de reglas, de cálculo o con modelo
    PIPE-<flujo>.md      un flujo que mueve dato al almacén
    AGT-<arnes>.md       con qué se construye todo motor que llama a un modelo
    BLQ-<bloque>.md      un trabajo de agentes: quién hace, qué comprueba el código, quién revisa
    EST-<obra>.md        si es una fábrica: los ficheros de cada obra que produce, que no son éstos
    JOUR-<recorrido>.md  un recorrido que cruza varias pantallas

  unidades/       una unidad = un fichero, que se entiende solo
    SCR-012-<slug>.md
```

## Las reglas que lo sostienen

- **El puntero es el nombre del fichero.** `uses: [DOM-pedido, INT-pasarela]` carga
  `compartido/DOM-pedido.md` y `compartido/INT-pasarela.md`. No hay índice que mantener.
- **Enlace en un solo sentido.** La unidad nombra lo que usa; lo usado no lista a quién lo usa.
  «¿Quién usa esto?» es buscar su ID en `unidades/`. La única excepción es un recorrido
  `JOUR-*`, que declara él en `pantallas:` las que cruza: una unidad no lo nombra en su `uses`,
  y quien la construye busca allí su ID.
- **Las reglas llevan ID también dentro de un fichero**, y se citan con la ruta corta:
  `PERM-2`, `CORE-1`, `ERR-conflicto`, `DOM-pedido/INV-1`, `DOM-pedido/TR-2`, `ENG-precio/R-2`,
  `AGE-3`, `EST-curso/FI-2`.
  `uses` sirve para cargar el fichero; el cuerpo de la unidad cita los ID concretos que le
  aplican, y solo ésos se prueban en ella.
- **Lo que es de una sola unidad vive en su fichero** —salvo un recorrido y un `BLQ-*`, que van siempre
  a `compartido/`—, en una sección `## Lo propio: <qué>`
  —una entidad, una integración, un motor, un flujo—, con la misma forma y los mismos nombres
  de campo que su molde de `compartido/`, y se cita sin prefijo de fichero: `INV-1`, `F-2`,
  `R-1`. Sube a `compartido/` tal cual cuando lo necesita una segunda, o cuando lo nombra en su
  `uses` otro fichero de `compartido/`: es una mudanza, no un cambio de contrato, y no retira
  ninguna prueba.
- **Un fichero de `compartido/` puede usar otro** —un flujo usa una entidad—, con su propio `uses`; y
  dos pueden usarse entre sí: `uses` dice qué se lee, no un orden.
- **Prosa, y un bloque YAML solo para lo que se prueba tal cual**: el contrato de un dato, una
  política de reintentos, un umbral.
- **`after:` va en una sola línea** en la cabecera de cada unidad, y el fichero empieza por su
  ID. De esas dos cosas sale el mapa del producto con una búsqueda.

## Qué hace buena una regla

Que pase **el test de la frase**: que se pueda escribir en una frase el hecho observable que la
haría verdadera o falsa. «Los datos deben estar seguros» no lo pasa; «un usuario no ve nunca
los pedidos de otro, ni en la lista ni pidiendo su id», sí.

Las **palabras-señal** son un hueco con forma de palabra dentro de una regla o un criterio:
*razonable, adecuado, apropiado, suficiente, rápido, fácil, robusto, flexible, intuitivo, según
corresponda, si procede, etc.* Lo mismo una cifra —un límite, un volumen, un plazo— sin origen. Una
estimación sin medir lo tiene si lleva su decisión y dice qué prueba la confirma.

Cada zona contesta su pregunta y cede el resto: `PRODUCT.md` no habla de tablas ni de
frameworks; una entidad no habla de pantallas; una pantalla no esconde reglas de negocio; un
flujo no define el esquema de lo que escribe; un motor no orquesta la acción que lo llama.

## Quién escribió cada cosa

`PRODUCT.md` y cada fichero de `comun/`, `compartido/` y `unidades/` dicen en su cabecera
`redactado_por`. Lo que redactó una herramienta —`/blueprint`, `/new-unit`— no cuenta como
escrito por una persona hasta que una persona lo lee y cambia ese campo a su nombre. En
`PRODUCT.md` cuenta solo `status: approved`, que escribe quien pregunta la aprobación
—`/init-build`— con el sí de la persona. Las reglas completas de qué cuenta como escrito por una
persona, en `apoyo/decidir.md` del plugin.

Lo que la persona no escriba lo decide quien construye, desde la finalidad de `PRODUCT.md`, sin
parar a preguntar; lo que vayan a heredar otras unidades queda en `DECISIONS.md` con su apoyo:
`derivada`, `inclinada` o `juicio`.
