---
name: fit-unit
description: Comprueba si una unidad encaja con las ya firmadas — el mismo dato con el mismo valor y formato en otras pantallas, el tramo de recorrido andado en vivo y lo compartido usado entero. La invoca /build-unit al evaluar, antes de firmar; también se puede lanzar a mano con el ID. Solo mira.
argument-hint: "<ID>"
allowed-tools: Read, Grep, Glob
---

# /fit-unit

`$ARGUMENTS` es la unidad. **La pregunta es una sola: ¿encaja esto en el producto que ya hay?**

`validate-runtime` ya condujo la unidad contra sus propios criterios, y `review-unit` compara
sus reglas con su código y sus capturas con su diseño: no lo repitas. Tú miras la costura: esta
unidad contra las que ya están firmadas.

**Aquí solo se mira.** En el paso de evaluar de `/build-unit` la unidad está congelada: no
toques su código, ni sus tests, ni su evidencia.

Lo que no puedas comparar —la primera unidad de un producto no tiene con qué; una vecina que no
existe todavía— no es «encaja»: es «pendiente», y se dice así, nombrando qué quedó fuera y por
qué.

Qué unidades están firmadas lo dice `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md` §2. Solo ésas
afirman algo.

---

## 1. El dato, contra las que ya están firmadas

Cada pantalla dice de dónde saca su dato; nadie dice que dos pantallas lo saquen igual.

- De «Qué usa y por qué» y «Lo que se ve» de esta unidad, los datos que pinta: sus `VU-n`.
- `Grep` de cada uno en `blueprint/unidades/`: qué otras unidades pintan ese mismo dato. De
  ésas, las firmadas. Las construidas y sin firmar, nómbralas como pendientes.
- Compara: el mismo campo de la API, y el mismo dato pintado con la misma forma.

**Con el runtime vivo, míralo de verdad.** `/build-unit` ya anotó el valor del almacén y el de
la API: abre la pantalla firmada que enseña el mismo origen y mira si enseña el mismo valor con
el mismo formato. Dos pantallas que sacan el mismo número de la misma columna y lo pintan
`1.234,50 €` y `1234.5` son la incoherencia entre pantallas, cazada el día que nace.

**Si esta unidad es un eslabón de una cadena, anda el tramo que exista.** Qué alimenta a qué lo
dicen los `uses` de sus flujos y motores. Coge el eslabón anterior que ya esté firmado, mete por
ahí una entrada real, y mira el valor a la salida de éste y lo que queda en el almacén. Cada
motor prueba lo suyo; nadie prueba la composición. Un eslabón sin construir se dice y se salta.

**Y lo que esta unidad promete y otra tendría que cumplir.** Lo que su código emite, encola,
programa o anuncia —un evento, un mensaje a una cola, un «enviado» en pantalla— necesita a
alguien al otro lado. Búscalo en el código: ¿hay quien lo recoja? Si no lo hay pero una unidad
del plan lo va a construir, pendiente, con su ID. Si no existe ni está planeado, no encaja:
promete algo que nadie cumple, y sale en verde en todo test que mira hasta la cola.

Sin dato, o sin ninguna firmada que comparta origen: una línea, y al siguiente.

## 2. El tramo del recorrido, andado

`review-unit` comprueba que el control existe y apunta donde dice. Nadie lo ha pulsado.

- Los recorridos que la nombran: `Grep` de su ID en `pantallas:` de `compartido/JOUR-*.md`.
- Por cada uno, el tramo corto: la pantalla anterior → ésta → la siguiente, solo las firmadas.
  Una que no existe se dice y se salta.
- Lánzalo con `anystack:validate-runtime`, **sobre el runtime que ya está vivo**: su asidero,
  no la orden de arranque. Un agente por plataforma, no uno por recorrido: todos los tramos en
  la misma llamada. Invocada desde `/build-unit`, que guarde lo suyo en
  `evidence/<ID>/revisiones/fit/`; lanzada a mano, que no guarde nada y solo lo devuelva: un
  fichero sin commitear en la carpeta de una unidad firmada la haría pasar por «a medias».
- Sin runtime vivo —lanzada a mano—, arráncalo tú una vez con la orden de `obra/stack.md`, deja
  listo el objetivo con `<COMMAND_PREPARE_TARGET>`, y di que fue un arranque aparte.

Pídele que entre **por el control, no por la URL**: ir directo a la ruta prueba la ruta, y lo
que se rompe es el control que lleva hasta ella. Y que mire tres cosas que solo aparecen así: el
dato que la pantalla anterior deja y ésta no recibe; el control de salida que existe, va a otro
sitio y aun así cumple su criterio; y volver atrás y encontrar lo que dejó, o no.

Sin recorrido que la nombre, o sin nada que arrancar: una línea, y al siguiente.

## 3. El borde de la costura

Lo declarado se provoca dentro de la unidad, en su prueba en vivo. Lo que no prueba nadie es el
borde entre dos. Con `${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md` y su alcance de costura: el dato
vacío, a medias o caducado que la anterior deja, y la transición prohibida que cruza dos
pantallas, que ninguna puede ejercitar sola. Una pregunta por tramo, en la misma llamada del
punto 2. Sin anterior construida, no hay borde.

## 4. Lo compartido, usado entero

Subir algo a `compartido/` obliga a declararlo, no a usarlo entero.

- Qué comparte esta unidad: los ficheros de su `uses` que también usa otra, las fundaciones de
  su `after`, y el inventario de componentes de `ARM-3`.
- Por cada uno, en su código: ¿lo importa? ¿y lo usa entero, o solo para un estado? El caso
  típico: el componente compartido importado para «error», con el «cargando» escrito a mano.
- Al revés: ¿escribió algo propio para lo que ya había módulo? Un formateador, un cálculo.
- **Y lo que esta unidad cambió de lo compartido.** Si su cambio toca un módulo o un componente
  compartido, lo que cambió aquí cambió en todas las firmadas que lo usan, y su evidencia lo
  sigue afirmando sin haberlo visto. Encuéntralas por el código —quién importa lo que tocó— y,
  en el runtime vivo, una vuelta corta por cada una: entrar, el estado o el control que el
  cambio toca, captura. Solo eso. Si rompió una firmada, no encaja.

Los guiones de preparación y captura cuentan como código: los que hay detrás de preparar el objetivo, de
arrancar y de comprobar. El aviso se reconoce solo: el mismo arreglo llevado a mano a dos
sitios.

Apartarse a propósito es una decisión, y el fichero de la unidad dice por qué.

## 5. ¿El contrato visual contrata algo?

Una línea. Si lo que apunta su `design_ref` no contrata ni estructura, ni los estados que la
unidad declara, ni qué controles son obligatorios, la comparación de `review-unit` no puede
fallar nunca. No se arregla aquí —es de `/design-ref`—: dilo.

---

## 6. Qué devuelves

Una lista de hechos, cada uno con su `fichero:línea` o su captura:

```
   no encaja      qué, contra qué unidad firmada, y qué se vio. Si el dato de dos pantallas
                  no coincide, o una firmada se rompió, dilo como tal: en el triaje es
                  «el dato que no cuadra»
   pendiente      lo que no se pudo comparar, y por qué
   encaja         contra qué unidades se comparó cada dato, y qué tramos se anduvieron
```

Si alguna pregunta resultó ser producto sin decidir —qué debe pasar cuando la anterior deja el
dato caducado—, no es un fallo del código: dilo así. Se decide con
`${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` en el triaje.

**No escribas en `result.txt`, ni en el blueprint, ni commitees.** Invocada desde
`/build-unit`, tu lista es lo que él guarda en `revisiones/fit-unit.md`. Lanzada a mano,
dísela a la persona, con la orden que sigue: `/anystack:build-unit <ID>` si la unidad no está
firmada, `/anystack:audit-product` si lo está. Lo que haya que arreglar es de una de las dos.
