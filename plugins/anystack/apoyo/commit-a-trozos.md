# Commitear solo tus trozos de un fichero compartido

Para cuando un fichero de `blueprint/` —o la maqueta de la que el contrato corrigió un literal,
`criterios.md` §2— lleva, además de lo tuyo, cambios que no escribiste: otra sesión o una
persona lo está editando a la vez.

No lo añadas entero. Lo ajeno es una edición a medias: bajo el ID de una unidad viajaría a
`main` sin reconciliar —un commit de unidad no enciende la señal de blueprint cambiado
(`estado.md` §4)—, y bajo cualquier otro prefijo lo reconciliaría `/reslice` a medio escribir.

Tuyos son: los ficheros de unidad que escribe tu tarea; las reglas que nombra el `written_to:`
de tus entradas de `DECISIONS.md`; el literal de maqueta que corrigió el contrato; y esas
entradas, con su fila en el índice. Tus entradas se reconocen en disco por su `unidad:` o su
`trigger:`, también tras compactar. Lo demás es de otro, y se queda en el árbol.

1. `git diff -U0 <fichero>`: todos los trozos, sin contexto.
2. Escribe un parche solo con los tuyos. **Recalcula el número de después del `+` de cada
   uno**: réstale el saldo —líneas añadidas menos quitadas— de los trozos ajenos que van
   delante. Sin contexto, `git apply` coloca por ese número, y si un trozo ajeno anterior
   añadía líneas, pone el tuyo en otra línea sin dar ningún error. Si un trozo mezcla líneas
   tuyas y ajenas, pártelo y deja solo las tuyas, con su cabecera recalculada.
3. `git apply --cached --unidiff-zero <parche>`: al índice; el árbol no se toca.
4. Comprueba: en `git diff --cached -U0 <fichero>`, el número tras el `-` de cada trozo es el
   mismo que en el diff del paso 1, y `git diff -U0 <fichero>` ya solo enseña los ajenos. Si
   no, `git restore --staged <fichero>` y vuelve al paso 2.
