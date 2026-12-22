# /build-loop — un «no» a una irreversible (paso 6)

> Lo abre el paso 6 de `SKILL.md` cuando la persona dice que no a una de las irreversibles que van a
> subir, y el paso 5 cuando un «no» se cortó a medias. Entonces: si `git status` enseña código
> deshecho a medias, sin commitear, déjalo como estaba (punto 3) y sigue por ese punto; y si entras
> por el 4, corre antes la suite entera del punto 3, que no consta que llegara a pasar. Al acabar,
> vuelve al paso 6, a «Después, lo que contestó…».

Lo rechazado no sube, ni su código:

1. Qué va en su lugar lo dice la persona con su «no», o se le pide entonces: es parte de la
   misma respuesta. Si dice que no a más de una, apunta todas al final de `resumen.md`, sin
   commitear, antes de deshacer la primera: si la sesión muere a mitad, es lo único que dice cuáles
   faltan.
2. Una entrada nueva en `DECISIONS.md`, a su nombre, que sustituye a la rechazada
   —`supersedes`—, con el qué reescrito en su fichero —su `written_to`— y en su `reopens:` la
   unidad que la tomó. Una del contrato que implementa una firmada de lo que sube cuenta como
   tomada por ella: si no, su código subiría. Si no la tomó ninguna firmada —una de
   `/init-build`, del diseño, de `/new-unit`, de una bloqueada, o de un contrato sin eso—, las
   firmadas que cumplen esa regla: su código no se revierte, se rehace, y hasta entonces no
   sube nada (punto 5). Commit `blueprint: <DEC nueva> sustituye a <DEC rechazada>`; en ese
   caso, acabado en ` — sin revertir`.
3. Si la tomó una unidad firmada, se deshace su código, no su registro —si ya lo deshizo otro «no», con
   un `<ID>: revertida` posterior a su firma, directo al 4—. Con un parche de vuelta de
   su commit de firma, sin lo que es registro; el parche, fuera del repo:

   ```
      git diff --binary --no-renames <firma> <firma>^ -- . ':!blueprint' ':!evidence' ':!history' \
        ':!obra' ':!.claude' > <parche>
      git apply --index --3way <parche>
   ```

   Así no toca la decisión rechazada —se queda, sustituida—, ni la evidencia —la retira `/reslice`—,
   ni la memoria de los agentes, ni lo que otro tenga ahí sin commitear. Vacío, no había código que
   deshacer. Si choca, un commit posterior tocó lo mismo —cuál, lo dice
   `git log --format='%h %s' <firma>..HEAD -- <la ruta que choca>`—. En un fichero de registro
   (`obra/stack.md` §Ficheros de registro), quita a mano solo las líneas que añadió la rechazada. En
   otro, déjalo todo como estaba
   —`git restore --source=HEAD --staged --worktree -- <las rutas del parche>`, que da ese mismo
   `diff` con `--name-only`— y deshaz antes ése, del más reciente al más antiguo: la firma de otra
   unidad, igual que ésta; un `higiene:` o un arreglo, con su parche de vuelta y un commit que lo
   diga —`higiene: <fecha> — revierte <qué>`, `<ID>: revierte <qué>`—. Commit
   `<ID>: revertida — <DEC rechazada>`: un commit nuevo, sin reescribir la historia. Después, la
   suite entera. Si queda en rojo porque otra unidad firmada después se apoyaba en ese código,
   deshaz ésa igual, hasta verde —que admite el rojo esperado de `build-unit/retirar-prueba.md`—.
   Cada revertida que no estaba en el `reopens:` lleva otra entrada que la nombre en el suyo —una
   entrada commiteada no se edita—, commiteada antes del punto 4, `blueprint: <DEC> reabre <ID>`:
   `/reslice` se salta una entrada sin commitear. Si no la tomó ninguna unidad firmada, no hay
   código que deshacer: directo al 4.
4. `/reslice`, que retira la prueba de las del `reopens:`. Vuelven en la siguiente oleada, y
   leerán la regla ya corregida.
5. En la línea `unidades:` de `resumen.md`, cada una de ésas pasa a «revertida», y el commit del
   resumen no la cuenta como firmada. Lo demás sube. Salvo con un ` — sin revertir`: el código de lo
   rechazado sigue en las unidades que lo cumplían, y `main` no sube hasta que todas las de ese
   `reopens:` se firmen otra vez. La oleada se cierra en local, con su resumen; las siguientes las
   rehacen, y la lectura «retenido» del paso 6 lo comprueba antes de cada subida.
