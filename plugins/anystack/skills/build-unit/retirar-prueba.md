# /build-unit — retirar la prueba de una unidad, y rehacerla

Dos cosas que van juntas: quitarle a una unidad una prueba que ya no vale, y volver a
construirla después. Lo abren `/build-unit` —su paso 1 al rehacer; el 4, con un rojo esperado
o si es acotada; y `evaluar.md` al retirársela a otra—, `/reslice`, `/design-ref`, `/audit-product` y
cualquier skill que reescriba una regla que otras unidades citan (`decidir.md` §4).

---

**Índice:** Retirar la prueba · A quién se le retira · Rehacer, entera o acotada.

## Retirar la prueba

Cuando tienes en la mano el hecho de que la evidencia de una unidad ya no prueba lo que dice
—la regla que cita se reescribió, sus tests acaban de fallar, un «no» a una decisión
irreversible—:

```
   mira     su result.txt antes de moverlo, solo lo que salta a la vista: lo que sirva
            fuera de esa unidad —una trampa con la orden que la cierra— no puede irse
            dentro de la carpeta que archivas. Va donde muerde (trampas.md). Lo demás lo
            leerá quien la reconstruya
   mueve    mkdir -p history/<ID>
            git mv evidence/<ID> history/<ID>/<AAAA-MM-DD>
            git mv no crea la carpeta de destino, y falla con una evidencia que nunca se
            commiteó: ésa, con mv. Siempre bajo su fecha: una unidad puede
            perder la prueba dos veces, y result.txt es un nombre fijo. Si ya hay una de
            hoy, con sufijo: -b
   apunta   por qué, en la entrada de DECISIONS.md que la reabre —con su ID en el
            `reopens:`—; si la descubrió una unidad, escribe esa entrada: el result.txt
            de quien lo descubrió no lo lee la reconstrucción
   commitea ese movimiento con lo que lo causó, nunca solo: git add history/<ID>/<fecha>
            —git mv deja sin añadir lo que no estaba commiteado—. La salida de
            evidence/<ID>/ ya la preparó git mv: no la añadas, esa ruta ya no existe
            —salvo al bloquear una unidad, que vacía el índice (bloquear.md)—.
            Y dilo en el resumen
```

Sin `evidence/<ID>/`, el mapa ya la ve sin empezar. Su código no se toca: rehacerla es su
propio `/build-unit`.

Sus tests tampoco se tocan, y siguen en la suite. Los que fallen hasta que se rehaga son
**rojo esperado**: un test en rojo que cita un criterio de una unidad con `history/<ID>/` que
no se ha vuelto a firmar —sin `evidence/<ID>/`, o con una cuya última línea terminal no es
`firmada:`— y cuyo fichero sigue en `blueprint/unidades/`, y que ya fallaba antes de tu cambio
o falla por lo que cambió la entrada que la reabrió. Uno suyo que pasaba en tu corrida anterior
y cae con tu cambio lo rompiste tú, y se arregla en lo tuyo. La suite de cualquier otra unidad
cuenta como verde si todos sus rojos son esperados —leídos de su salida, test a test: el
código de salida ya no basta—, cada uno en una línea `pendiente: rojo esperado — <el test> —
<ID>` de su `result.txt`. Nadie los arregla, los salta ni los borra fuera del `/build-unit` de
esa unidad, y `main` no sube con ninguno (`/build-loop` §6).

### A quién se le retira

- Por el ID de la regla que cambió, no por el fichero: busca ese ID en `blueprint/unidades/`.
  Quien usa el mismo fichero pero cita otra regla no cae: quien cita `DOM-pedido/INV-2` no cae
  porque cambie `DOM-pedido/INV-1`.
- A la firmada: su evidencia probaba la regla vieja. A una a medias no: su código está sin
  commitear, y al seguir vuelve a `leer` (`SKILL.md` §El cursor). Sin empezar o bloqueada: no se le
  retira nada; leerá la regla ya corregida, y su contrato re-deriva los criterios que la citan
  (`apoyo/criterios.md` §3).
- Un cambio en `comun/` lo lee toda unidad, y no se deduce a quién alcanza: su decisión lleva
  escrito el `reopens:`. Sin él, no retires nada a ciegas: escríbelo primero.
- Una mudanza no retira nada: una regla que sube de una unidad a `compartido/` con el mismo
  contenido solo cambia de sitio.
- Y las que se apoyan en ella: si lo que cambió es lo que una unidad afirma —su dato, su
  contrato—, las que la tienen en su `after` se miran con sus tests, no se retiran por defecto:
  lo hace §Rehacer, con la suite del paso 4.

Solo el paso 10 de `/build-unit` pone la firma; la retira cualquiera que tenga el hecho que la
desmiente, y lo dice.

---

## Rehacer

Mira primero en cuál de estos tres sitios está, porque no se hace lo mismo:

```
   su última terminal es `firmada:` y          un fallo encontrado después. Retírasela tú,
   tiene su evidencia                          toda, como arriba: con la carpeta dentro,
                                               una captura vieja y bonita se cuela

   no tiene evidence/<ID>/ y lo que queda      ya se la retiraron: /reslice, /design-ref,
   de ella es history/<ID>/                    /audit-product u otra unidad. No hay nada
                                               que retirar

   tiene evidence/<ID>/ sin `firmada:`         es esta misma reconstrucción, a medias. No
                                               retires nada ni reescribas sus líneas
                                               `reconstrucción:`: se retoma como dice el
                                               paso 1 de SKILL.md
```

Su código existe —salvo tras un «no» antes de subir (`/build-loop` §6), que lo revirtió—: esto
no es empezar de cero.

Anota de qué firma vienes y cuánto se rehace, salvo en el tercer caso. La primera línea del
`result.txt` nuevo:

```
   reconstrucción: firma <commit> — <qué la reabrió: DEC-nnn, o el hallazgo> — <alcance>
```

El commit es el de su última firma: `git log -1 --format=%h --grep='^<ID>: firmada'`. De ahí
saca `review-unit` desde dónde mirar, en vez de releerla toda. Si esa orden no devuelve nada
—nunca llegó a estar firmada—, no escribas la línea: entonces se rehace y se revisa entera, que
es lo seguro.

Abre su expediente: `Read` de `history/<ID>/<la fecha más reciente>/result.txt`. Qué se llevó
intentos y por qué, qué se decidió, qué quedó pendiente. Sin abrirlo reconstruyes sabiendo lo
que se hizo y no lo que costó, y vuelves a pagar el mismo tropiezo: en la misma pantalla, con la
misma semilla y la misma ruta, no es ruido.

Una reconstrucción es entera o acotada. Lo que la reabrió son las entradas de `DECISIONS.md`
posteriores a esa firma que la nombran: la búsqueda de `apoyo/criterios.md` §3, contada desde el
commit de la firma y no desde su último contrato. Qué cambió en su fichero desde esa firma
—criterios, `design_ref`, plataforma, ruta— lo enseña
`git diff <commit> -- 'blueprint/unidades/<ID>-*.md'`. El alcance se decide al escribir la
primera línea y va en ella, porque tras compactar solo queda `result.txt`:

```
   entera: <por qué>     basta una de éstas:
                         · la reabrió un rediseño —una entrada de /design-ref, o su
                           design_ref apunta a otro sitio—, o cambió su plataforma o su ruta
                         · la reabrió un fallo sin regla concreta: /build-unit <ID>
                           rehacer, o una entrada que, en lo que dice de ella, trae algún
                           hallazgo o cambio sin una regla que cita ni un criterio suyo
                         · le añadieron un trozo: una entrada de /new-unit la nombra en su
                           `written_to` —recibe el trozo— y en su `reopens:`. Es superficie
                           nueva, no una corrección
                         · se revirtió su código: hay un `<ID>: revertida` posterior a la
                           firma (/build-loop §6)

   acotada: <reglas      ninguna de ésas: lo que la reabrió nombra reglas que cita —en el
   y criterios>          `written_to` de la entrada o en su cuerpo: las de /reslice y
                         /audit-product las llevan ahí— o criterios suyos por su número
```

Sin línea `reconstrucción:`, o con una sin alcance —anterior a esta regla—, es entera.

Entera, se repite todo lo que corre —la suite, la prueba en vivo, `/fit-unit`— y la evidencia es
toda nueva. Acotada, la evidencia también es toda nueva, pero en vivo se prueba solo lo que el
cambio toca:

```
   2 leer · 3 construir   como siempre: se cambia lo que pide la regla nueva
   4 correr               la suite entera, build, lint y smoke; cada criterio, con su test
                          en la salida nueva —o su orden, en su línea `correr:`—
   5 probar en vivo       los criterios que citan entre paréntesis una regla de su línea
                          `acotada:` o una que cambió después de la firma —también los
                          re-derivados y los nuevos del contrato—, los que esa línea nombra
                          por su número, y los que alcanza lo que esta reconstrucción
                          cambió en el código, con la vara de evaluar.md §Arreglar; con su
                          batería —su alcance de reconstrucción acotada, en bateria.md— y
                          el BD == API == pantalla de los valores que tocan. Y una pasada
                          rápida que captura cada estado de ui_states por plataforma,
                          abierta y comprobada como manda prueba-en-vivo.md §8, sin
                          comparar valores: es lo que review-unit pone junto al diseño. Un
                          criterio de borde que su test ya provoca de punta a punta no va
                          en vivo (prueba-en-vivo.md §4)
   6 evaluar              /fit-unit, solo si tocó código compartido (abajo);
                          /security-review, si lo que cambió toca una frontera
                          (evaluar.md)
```

Si al rehacerla un test de otra unidad sale en rojo en la suite del paso 4, mira qué afirma —en una
vuelta de arreglos lo decide `evaluar.md` §Arreglar—. Si afirma la regla vieja —o lo que esta unidad
deja ahora distinto a propósito—, no lo arregles ni toques esa unidad: si aún tiene su evidencia,
retírasela como arriba, con su entrada, y su test pasa a rojo esperado; la rehace su `/build-unit`.
Si falla por otra cosa, lo rompiste tú: arréglalo en lo tuyo.

Lo que sale de una orden sin conducir la app se repite siempre: la suite y el `result.json` de
un motor determinista (`prueba-en-vivo.md` §7), que `review-unit` abre en la carpeta nueva. Los
criterios que no se prueban en vivo los cubren la suite nueva —o su orden, en su línea
`correr:`— y esas capturas: la evidencia de la firma anterior no prueba nada de esta
reconstrucción, y `history/` se abre solo como expediente.

El código compartido es un fichero de código de producto de las rutas de la unidad (`SKILL.md`
§Las rutas de la unidad) que cumple una de éstas —un test no cuenta: la suite entera ya corre—:

```
   lo tocó otra unidad   ya existía, y git log --format=%s -- <ruta> enseña algún
                         `<otro ID>: …` (apoyo/estado.md §4)
   lo usa otra unidad    Grep de lo que exporta —su ruta de importación o sus nombres—
                         en el código de producto que no es suyo da algún fichero:
                         quién importa lo que tocó, como en /fit-unit §4. Basta con que
                         lo importe, aunque el nombre que usa no haya cambiado
```

Un fichero de registro —los que lista «Patrones» de `obra/stack.md`— no cuenta si esta
reconstrucción solo le añade líneas: `git diff HEAD --numstat -- <ruta>` da 0 en su segunda
columna, las borradas. Si cambia o borra una que ya estaba, cuenta.

Suyo es lo que tocaron sus firmas, `git log --name-only --format= --grep='^<ID>: firmada'`, y
lo que tiene sin commitear. En una acotada, míralo al acabar el paso 4. Tocar alguno no la hace
entera: lo de esta unidad que ese cambio alcanza va en vivo con lo demás, y a las firmadas que lo
usan las visita `/fit-unit` en el paso 6. Lo dice otra línea: `reconstrucción: con costura: <ruta>,
que tocó <otro ID> o usa <fichero>`. Y siempre, qué se prueba en vivo y por qué, en otra línea antes
del paso 5; la primera no se reescribe:

```
   reconstrucción: en vivo: <cada criterio, con la regla que cita o lo cambiado que lo alcanza>
```

No lista los criterios de borde que su test ya provoca de punta a punta (`prueba-en-vivo.md`
§4): ésos no van en vivo.

Si después cambia lo que hay que probar —el paso 5 o un arreglo cambian código, o se retoma con otra
regla cambiada—, mira otra vez el código compartido —si ahora lo toca, su línea `con costura:`— y
añade otra línea `en vivo:` con lo nuevo: ninguna se reescribe, y cuentan todas. Sin ninguna al
entrar al paso 5, escríbela antes. Si al retomarla la reabrió algo de lo que hace entera una
reconstrucción —un rediseño, un fallo sin regla—, pasa a entera igual, con eso como razón. Si pasa a
entera en una vuelta de arreglos, el paso 5 entero y `/fit-unit` van en esa vuelta, con lo que
`evaluar.md` §Arreglar vuelve a probar.

Las demás que citan la misma regla encuentran ese código ya cambiado y commiteado por la
primera: su cambio no lo toca, y van sin `/fit-unit`. Por eso converge: lo compartido se rehace una
vez, en la primera, que lo compara con las firmadas; la costura entre las reabiertas por la
misma regla la mira `/audit-product` tras la oleada.
