# /build-unit — retirar la prueba de una unidad, y rehacerla

Dos cosas que van juntas: quitarle a una unidad una prueba que ya no vale, y volver a
construirla después. Lo abren `/build-unit` —su paso 1 al rehacer; su paso 10 y `evaluar.md` al
retirársela a otra—, `/reslice`, `/design-ref`, `/audit-product` y cualquier skill que reescriba
una regla que otras unidades citan (`decidir.md` §4).

---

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
            git mv no crea la carpeta de destino. Siempre bajo su fecha: una unidad puede
            perder la prueba dos veces, y result.txt es un nombre fijo. Si ya hay una de
            hoy, con sufijo: -b
   apunta   por qué, en la entrada de DECISIONS.md que la reabre —con su ID en el
            `reopens:`—; si la descubrió una unidad, escribe esa entrada: el result.txt
            de quien lo descubrió no lo lee la reconstrucción
   commitea ese movimiento con lo que lo causó, nunca solo: git add history/<ID>/<fecha>
            —git mv deja sin añadir lo que no estaba commiteado—. La salida de
            evidence/<ID>/ ya la preparó git mv: no la añadas, esa ruta ya no existe.
            Y dilo en el resumen
```

Sin `evidence/<ID>/`, el mapa ya la ve sin empezar. Su código no se toca: rehacerla es su
propio `/build-unit`.

### A quién se le retira

- Por el ID de la regla que cambió, no por el fichero: busca ese ID en `blueprint/unidades/`.
  Quien usa el mismo fichero pero cita otra regla no cae: quien cita `DOM-pedido/INV-2` no cae
  porque cambie `DOM-pedido/INV-1`.
- Firmada o con evidencia sin firmar, da igual: esa evidencia probaba la regla vieja lo mismo.
  Sin empezar o bloqueada: no se le retira nada; leerá la regla ya corregida, y su contrato
  re-deriva los criterios que la citan (`apoyo/criterios.md` §3).
- Un cambio en `comun/` lo lee toda unidad, y no se deduce a quién alcanza: su decisión lleva
  escrito el `reopens:`. Sin él, no retires nada a ciegas: escríbelo primero.
- Una mudanza no retira nada: una regla que sube de una unidad a `compartido/` con el mismo
  contenido solo cambia de sitio.
- Y las que se apoyan en ella: si lo que cambió es lo que una unidad afirma —su dato, su
  contrato—, las que la tienen en su `after` se miran con sus tests, no se retiran por defecto:
  lo hace el paso 10 al rehacerla.

Solo el paso 10 de `/build-unit` pone la firma; la retira cualquiera que tenga el hecho que la
desmiente, y lo dice.

---

## Rehacer

Mira primero en cuál de estos tres sitios está, porque no se hace lo mismo:

```
   su última terminal es `firmada:` y          un fallo encontrado después. Retírasela tú,
   tiene su evidencia                          entera, como arriba: con la carpeta dentro,
                                               una captura vieja y bonita se cuela

   no tiene evidence/<ID>/ y lo que queda      ya se la retiraron: /reslice, /design-ref,
   de ella es history/<ID>/                    /audit-product u otra unidad. No hay nada
                                               que retirar

   tiene evidence/<ID>/ sin `firmada:`         es esta misma reconstrucción, a medias. No
                                               retires nada ni reescribas su línea
                                               `reconstrucción:`: se retoma como dice el
                                               paso 1 de SKILL.md
```

Su código existe —salvo tras un «no» antes de subir (`/build-loop` §6), que lo revirtió—: esto
no es empezar de cero.

Anota de qué firma vienes, salvo en el tercer caso. La primera línea del `result.txt` nuevo:

```
   reconstrucción: firma <commit> — <qué la reabrió: DEC-nnn, o el hallazgo>
```

El commit es el de su última firma: `git log -1 --format=%h --grep='^<ID>: firmada'`. De ahí
saca `review-unit` desde dónde mirar, en vez de releer la unidad entera. Si esa orden no
devuelve nada —nunca llegó a estar firmada—, no escribas la línea: entonces se revisa entera,
que es lo seguro.

Abre su expediente: `Read` de `history/<ID>/<la fecha más reciente>/result.txt`. Qué se llevó
intentos y por qué, qué se decidió, qué quedó pendiente. Sin abrirlo reconstruyes sabiendo lo
que se hizo y no lo que costó, y vuelves a pagar el mismo tropiezo: en la misma pantalla, con la
misma semilla y la misma ruta, no es ruido.

En una reconstrucción se repite entero lo que corre —la suite, la prueba en vivo, `/fit-unit`—,
y la evidencia es toda nueva.
