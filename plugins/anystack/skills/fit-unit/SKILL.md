---
name: fit-unit
description: Comprueba si una unidad encaja con las ya firmadas — el mismo dato con el mismo valor y formato en otras pantallas, el tramo de recorrido andado en vivo, el borde entre dos pantallas y lo compartido usado entero. La invoca /build-unit al evaluar, antes de firmar; también se lanza a mano con el ID de una unidad. Solo mira.
argument-hint: "<ID>"
allowed-tools: Read, Grep, Glob, Bash(grep *)
---

# /fit-unit

`$ARGUMENTS` es la unidad. **La pregunta es una sola: ¿encaja esto en el producto que ya hay?**

`validate-runtime` ya condujo la unidad contra sus criterios, y `review-unit` compara sus reglas
con su código y sus capturas con su diseño: eso no se repite. Lo tuyo es la costura, esta unidad
contra las ya firmadas, ahora que aún no está firmada y su runtime sigue vivo.

- **Aquí solo se mira.** Invocada desde `/build-unit` —`AHORA.md` nombra esta unidad—, la unidad
  está congelada: no toques su código, ni sus tests, ni su evidencia.
- **Invocada por `/build-unit` en una reconstrucción acotada** —su `result.txt` trae una línea
  `con costura: <ruta>…` y ninguna `entera:` detrás—, mira solo a las firmadas que usan ese fichero —quién lo importa, y el
  dato que sale de él—: lo demás no cambió.
- **Solo las firmadas afirman algo** (`${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md` §2). Una construida
  sin firmar, o que no existe todavía, no es con qué comparar.
- **Lo que no puedas comparar es «pendiente», no «encaja»**, con qué quedó fuera y por qué: la
  primera unidad de un producto no tiene con qué, ni una vecina sin construir. Un verde que no
  comparó nada es el fallo que este método persigue.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

Primero se lee y se busca (1 a 4); después, todo lo que se anda en vivo va junto (5).

---

## 1. El dato, contra las firmadas

Cada pantalla dice de dónde saca su dato; nadie dice que dos pantallas lo saquen igual.

- Los datos que pinta: sus `VU-n`, de «Qué usa y por qué» y «Lo que se ve». Los de «Lo propio» no
  los pinta nadie más.
- `Grep` de cada `DOM-…/VU-n` y de cada `DATA-…/VU-n` en `blueprint/unidades/` —de un
  `DATA-…/VU-n`, también el `DOM-…/VU-n` de su columna «Origen» en el `DATA-*`—: quién más
  pinta ese dato. De ésas, las firmadas; las construidas sin firmar, nómbralas como pendientes.
- Compara el mismo campo de la API y el mismo dato pintado con la misma forma. En vivo, la
  firmada que enseña el mismo origen tiene que enseñar el valor de las líneas `valor:` de esta
  unidad, con el mismo formato: `1.234,50 €` en una y `1234.5` en otra es la incoherencia entre
  pantallas, cazada el día que nace.

**Si es un eslabón de una cadena, el tramo que exista.** Qué alimenta a qué lo dicen los `uses`
de sus flujos y motores. En vivo, una entrada real por el eslabón anterior ya firmado, y se mira
el valor a la salida de éste y lo que queda en el almacén: cada motor prueba lo suyo y nadie la
composición. Un eslabón sin construir se dice y se salta; la cadena entera es de `/audit-product`.

**Y lo que promete y otra tendría que cumplir.** Lo que su código emite, encola, programa o
anuncia —un evento, un mensaje a una cola, un «enviado» en pantalla— necesita a alguien al otro
lado. Búscalo en el código, no en el blueprint: si nadie lo recoge pero una unidad del plan lo
va a construir, pendiente, con su ID; si nadie y no está planeado, no encaja. Sale en verde en
todo test que mira solo hasta la cola.

Sin dato, o sin firmada que comparta origen: una línea, y al siguiente.

## 2. El tramo del recorrido

`review-unit` comprueba que el control existe y apunta donde dice. Nadie lo ha pulsado.

Los recorridos que la nombran: `Grep` de su ID en `pantallas:` de `blueprint/compartido/JOUR-*.md`.
De cada uno, el tramo corto: la pantalla anterior → ésta → la siguiente, solo las firmadas.

Se anda **entrando por el control, no por la URL**: ir directo a la ruta prueba la ruta, y lo que
se rompe es el control que lleva hasta ella. Y se mira lo que solo aparece así: el dato que la
pantalla anterior deja y ésta no recibe; el control de salida que existe, va a otro sitio y aun
así cumple su criterio; y volver atrás y encontrar lo que dejó, o no.

Sin recorrido que la nombre, o sin nada que arrancar —un esquema, un módulo interno—: una línea,
y al siguiente.

## 3. El borde de la costura

Lo declarado ya se provocó dentro de la unidad, en su prueba en vivo. Lo que no prueba nadie es
el borde entre dos: con `${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md`
—y, si existe `blueprint/comun/agentes.md`,
`${CLAUDE_PLUGIN_ROOT}/apoyo/bateria-agentes.md`— y su alcance de `/fit-unit`, el
dato vacío, a medias o caducado que la anterior deja, y la transición prohibida que cruza dos
pantallas, que ninguna puede ejercitar sola. Una pregunta por tramo. Sin anterior construida, no
hay borde.

## 4. Lo compartido, usado entero

Subir algo a `compartido/` obliga a declararlo, no a usarlo entero.

- Qué comparte: los ficheros de su `uses` que también usa otra unidad, las fundaciones de su
  `after` y los componentes de `ARM-3`.
- Por cada uno, en su código: ¿lo importa, y lo usa entero o solo para un estado? El caso típico:
  el componente compartido importado para «error», con el «cargando» escrito a mano al lado. Y al
  revés: algo propio escrito donde ya había módulo, un formateador, un cálculo.
- Los guiones de preparación y captura cuentan como código: salen de copiar los de la unidad
  anterior, y nada obliga ahí a compartir. El aviso: el mismo arreglo llevado a mano a dos
  sitios.
- **Lo que esta unidad cambió de lo compartido** cambió en todas las firmadas que lo usan, y su
  evidencia lo sigue afirmando sin haberlo visto. Encuéntralas por el código —quién importa lo
  que tocó—: cada una entra en la pasada en vivo.

Apartarse a propósito es una decisión, y el fichero de la unidad dice por qué. Apartarse en
silencio es la costura.

## 5. En vivo, una llamada por plataforma

Lanza `anystack:validate-runtime` una vez por plataforma, no una por recorrido, con todo lo que se
anda: el valor en las firmadas y la entrada por el eslabón anterior (1), los tramos (2), su
pregunta de borde (3) y, por cada firmada que usa lo que esta unidad cambió (4), una vuelta corta
—entrar, el estado o el control que el cambio toca, captura; solo eso—.

```
   dónde corre    sobre el runtime que ya está vivo: pásale su asidero, no la orden de
                  arranque, que reconstruiría la app entera. Si no lo hay —lanzada a mano, o
                  se cayó—, arráncalo tú una vez con la orden de obra/stack.md, deja listo el
                  objetivo con <COMMAND_PREPARE_TARGET> y di que fue un arranque aparte;
                  lanzada a mano, páralo al acabar
   qué guarda     desde /build-unit, en evidence/<ID>/revisiones/fit/. A mano, nada: que solo
                  lo devuelva. Un fichero sin commitear en la carpeta de una unidad firmada la
                  haría pasar por «a medias»
```

Lo que no pudo andar —no arrancó, no respondió— es pendiente, con su causa.

## 6. ¿El contrato visual contrata algo?

Una línea. Si lo que apunta su `design_ref` no contrata ni estructura, ni los estados que la
unidad declara, ni qué controles son obligatorios, la comparación de `review-unit` no puede
fallar nunca. No se arregla aquí: es un pendiente, y su dueño es `/design-ref`.

---

## 7. Qué devuelves

Una línea por hecho:

```
   no encaja — <qué se vio> — <fichero:línea o captura> — contra <ID firmada> — <dónde cae>
   pendiente — <qué no se pudo comparar> — <por qué>
   encaja — <qué dato o qué tramo> — contra <IDs firmadas>
```

«Dónde cae» es su línea de la lista cerrada de `${CLAUDE_PLUGIN_ROOT}/skills/build-unit/evaluar.md`
§Triaje: un valor o un formato distinto, o lo que la anterior deja y ésta no recibe, es «el dato
que no cuadra»; un control de entrada o de salida que falta o va a otro sitio, «la puerta de un
recorrido»; lo emitido sin nadie que lo recoja, «lo que la unidad promete a otra»; una firmada
rota, lo que perdió ella —su criterio, su estado o su dato—. Lo compartido a medias es nota.

Si una pregunta resultó ser producto sin decidir —qué debe pasar cuando la anterior deja el dato
caducado—, no es un fallo del código: dilo así. Se decide con `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md`
en el triaje.

**No escribas en `result.txt`, ni en el blueprint, ni commitees.** Invocada desde `/build-unit`,
tu lista es lo que él guarda en `revisiones/fit-unit.md` y etiqueta en su triaje. Lanzada a mano,
dísela a la persona con la orden que sigue: `/anystack:build-unit <ID>` si la unidad no está
firmada, `/anystack:audit-product` si lo está: lo que haya que arreglar es de una de las dos.
