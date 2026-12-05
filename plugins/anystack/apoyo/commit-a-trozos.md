# Commitear solo tus trozos de un fichero compartido

Lo abren `/build-unit`, `/build-loop` y `/new-unit` cuando un fichero de `blueprint/` lleva,
además de lo tuyo, cambios que no escribiste —alguien lo está editando a la vez—.

No lo añadas entero: bajo el ID de una unidad, los cambios ajenos viajarían a `main` sin
reconciliar, porque un commit de unidad no enciende la señal de blueprint cambiado.

Tuyos son: los ficheros de unidad que escribiste en esta tarea; las reglas que nombra el
`written_to:` de tus entradas de `DECISIONS.md`; y esas entradas con su fila en el índice. Lo
demás es de otro, y se queda en el árbol.

```
   git diff -U0 <fichero>                       todos los trozos, sin contexto
   escribe un parche solo con los tuyos
   git apply --cached --unidiff-zero <parche>   al índice; el árbol no se toca
   git diff --cached -U0 <fichero>              comprueba lo que quedó en el índice
```

**Recalcula el número de después del `+` de cada trozo tuyo** como si los ajenos de delante no
estuvieran: sin contexto, `git apply` coloca por ese número, y si un trozo ajeno anterior
añadía líneas, pone el tuyo en otra línea sin dar ningún error. En la comprobación, el número
tras el `-` de cada trozo es el mismo que en el diff entero.
