---
paths:
  - "**/engines/**"
  - "**/engine/**"
  - "**/pipelines/**"
  - "**/pipeline/**"
  - "**/workers/**"
  - "**/jobs/**"
---

# Al escribir un motor (`ENG-*`), un ciclo de vida (`DOM-*`) o un flujo (`PIPE-*`)

> Cómo se escribe. Cómo se prueba en vivo, en `/build-unit`; la forma de la evidencia, en su
> `ENG-*` del blueprint.

**Motor determinista y ciclo de vida**

- **El núcleo, puro**: sin almacén, sin red y sin reloj global —la hora entra por parámetro—.
  Los estados, con los tipos cerrados del lenguaje, para que un estado ilegal no compile.
- **El test por tabla va antes que el cuerpo**: cada regla; la precedencia y el resultado por
  defecto; cada transición legal y cada prohibida; los bordes —cero, la unidad mínima,
  negativo, vacío, la frontera de una ventana o de una zona horaria—; y las invariantes
  declaradas —un total igual a la suma de su detalle, el redondeo en la única etapa declarada,
  el mismo resultado al recalcular—.
- **`engine_assertions` lo escribe la corrida de verificación** —la que pasa la tabla por el
  motor y lee el almacén real—, con su orden en `produced_by`, nunca literales copiados a mano.
  Escribe en `evidence/<ID>/` solo cuando una variable le dice dónde: en cada suite reescribiría
  la evidencia de una unidad ya firmada.

**Motor con modelo**: por el arnés. Las guardas deterministas —el esquema de salida, el
verificador, la alternativa al bajar los límites, el perímetro de herramientas— se prueban
primero y en seco, en milisegundos; el conjunto de referencia, después.

**Flujo**

- **La transformación, pura y separada** de quien habla con el almacén; el tamaño de lote y el
  fallo provocado se pueden fijar desde el test.
- **La clave de idempotencia es una restricción única real en el almacén**, no una
  comprobación en memoria: si dos corridas pueden escribir lo mismo, es el esquema quien lo impide.
