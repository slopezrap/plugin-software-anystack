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

> Cómo se escribe. Cómo se prueba en vivo lo dice `/build-unit`; la forma de la evidencia, su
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
  motor y, si la unidad guarda su salida, lee el almacén real; el test puro no ve
  `stored_value`—, con su orden en `produced_by`, nunca literales copiados a mano: una entrada
  por motor, y cada corrida escribe la suya sin pisar las demás. Escribe en `evidence/<ID>/`
  solo cuando una variable le dice dónde: si no, cada suite reescribiría la evidencia de
  unidades ya firmadas.

**Bloque de agentes (`BLQ-*`)**: sobre el núcleo que dice su `AGT-*`, que no se toca ni nombra a ningún
bloque ni carpeta. Primero el verificador, en seco; el estado lo escribe solo el código, con los campos
de `AGE-4`; y cada agente se abre solo con las herramientas de su ficha.

**Motor con modelo**: por el arnés (`AGT-*`). Las guardas deterministas —`esquema_de_salida`,
`verificador`, la `alternativa` forzada bajando los `limites`, el perímetro de `herramientas`—
se prueban primero y en seco, en milisegundos; el `conjunto_de_referencia`, después. Sus casos
no los escribe ni los cambia quien construye el motor. **La suite no llama al modelo**: prueba
en seco lo que decide el código. Lo que solo el modelo hace cierto lo prueba la evaluación
—`eval_result` en su umbral, y la compuerta cuando cambia algo de lo suyo—: el criterio que
depende de ello cita esa evaluación, y su test afirma lo que decide el código.

**Flujo**

- **La `transformacion`, pura y separada** de quien habla con el almacén; `tamano_de_lote` y
  `como_provocar_un_fallo` se pueden fijar desde el test.
- **La `clave_de_idempotencia` es una restricción única real en el almacén**, no una
  comprobación en memoria: si dos corridas pueden escribir lo mismo, es el esquema quien lo
  impide.
