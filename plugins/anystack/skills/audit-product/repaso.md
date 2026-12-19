# /audit-product — el repaso

> Lo abre `SKILL.md` cuando `$ARGUMENTS` empieza por `repaso`. Los pasos que nombra son los de
> `SKILL.md`.

`/audit-product repaso <IDs>`; sin ID, las que la pasada más reciente (`estado.md` §2) reabrió
y ya se firmaron otra vez, que son las que van en tu línea `alcance:`. Un ID que ninguna pasada
reabrió no tiene nada que repasar: dilo, y pregunta si esa parte se quiere entera —en modo
autónomo (`decidir.md` §8), no preguntes: se repasa lo que sí tiene lista, y el resto queda
dicho—. **No es una
pasada entera más pequeña, es otra pregunta**: no *¿qué está mal en el conjunto?*, que no tiene
fondo, sino *¿quedó cerrado lo que encontró la anterior, y cerrarlo rompió algo?*, que es una
lista cerrada y por eso termina.

**La lista está escrita**: la entrada de `DECISIONS.md` de aquella pasada, que enumera qué
reabrió cada unidad; su `result.txt`; y la línea `reconstrucción:` de cada unidad. Si varias
pasadas reabrieron la misma, la de la más reciente. **Cópiala a tu `result.txt` al empezar y
marca cada punto según lo compruebas.**

**El mismo punto sin cerrar en dos repasos seguidos bloquea esa unidad**: dos reconstrucciones
no lo han cerrado, y una tercera no lo va a cerrar sola. Retírale la prueba como a las demás y,
en la carpeta `evidence/<ID>/` nueva, escribe un `result.txt` con dos líneas —`reconstrucción:
firma <commit> — <la carpeta AUDIT- de este repaso>: <el punto> — entera: dos reconstrucciones
no lo cerraron` y `bloqueada: <fecha> — dos reconstrucciones no cerraron <el punto> — stash:
ninguno`—, commiteadas con la pasada. Así el mapa la ve bloqueada y no entra en la siguiente
oleada hasta que la mire una persona. Si queda sin cerrar una parte grande de la lista, dilo
aparte: lo que falla entonces es el método, y es materia de `/retro`.

```
    1 Mirar        como la entera, sin la puerta de las dos unidades: aquí no se compara,
                   se comprueba. Cada ID, firmado otra vez; el que no, se nombra y queda fuera
  2-3 Flujos       no se montan ni se aprueban otra vez
    4 Hechos       entero: es la regresión de lo que tocaron las reconstrucciones
  5-6 Sobra y      solo sobre lo que cambió desde el commit que cerró aquella pasada
      compartido
    7 Lectura      sin lectores: cada punto de la lista, en su fichero:línea, cerrado o no
    8 En vivo      donde aquella pasada encontró algo, con los valores anotados otra vez;
                   el recorrido por quien no sabe el camino, solo donde fue él quien lo
                   encontró
    9 Trabajo      lo no cerrado reabre su unidad. Lo nuevo que veas de paso: lo que no
                   cambia ninguna evidencia se arregla; lo de la lista cerrada de bloqueos
                   de /build-unit reabre también; lo demás, una línea en result.txt con su
                   fichero:línea. La duda sobre algo nuevo se anota: aquí no retira
   10 Cerrar       igual; el result.txt dice que fue un repaso, y de qué pasada
```
