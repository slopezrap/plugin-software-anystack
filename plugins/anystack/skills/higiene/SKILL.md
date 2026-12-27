---
name: higiene
description: Busca en todo el repo duplicación, código muerto, abstracciones de más y módulos que mezclan responsabilidades — corre los instrumentos, el agente jardinero propone y se aplica lo que conserva el comportamiento, con sus tests tras cada grupo y la suite entera al final. La invoca /build-loop al cerrar cada oleada; también se puede lanzar a mano.
allowed-tools: Read, Grep, Glob, Bash(git *), Bash(grep *)
---

# /higiene

Mira en todo el repo lo que ninguna revisión por unidad ve: la misma regla escrita en dos
unidades, lo que dejó de usarse cuando otra cosa cambió, la abstracción que se quedó con un solo
llamador.

Una pasada, sin umbrales ni porcentaje que cumplir: no se repite hasta que salga limpia, y lo
que encuentra no impide subir.

**Donde aquí o en `apoyo/` dice `Grep` o `Glob` y la sesión no los trae** —en Mac y en Linux, lo
normal—, es `grep -rnE` y `find`, una orden por llamada.

## 1. Mirar

- **El candado**: con una unidad en curso en `AHORA.md`, espera. Invocada por `/build-loop`, ya
  está entre unidades.
- **¿Es una higiene que se cortó?** Si una carpeta de higiene —una `evidence/HIGIENE-*` o la
  `higiene*/` de una `evidence/OLEADA-*`, de hoy o de otro día— tiene su `propuestas.md` y su
  `result.txt` no acaba en una línea `cerrada:`, se cortó. El código sin commitear es un grupo que
  no llegó a pasar sus tests: reviértelo como en el paso 4. Si es la carpeta de esta pasada —la que
  da el punto de abajo, o una `HIGIENE-*` tras cuyo `<commit>` solo hay commits `higiene:`—,
  retómala en ella: sigue por la primera propuesta que ni `result.txt` ni un commit `higiene:` de
  esta pasada den por aplicada, revertida o dejada, sin lanzar el agente otra vez. Si es otra
  carpeta, sus propuestas no vieron lo de después: corre la suite entera, que lo suyo puede no
  haberla pasado, revierte como al final del paso 4 lo que la rompa, y ciérrala con lo aplicado —su
  `cerrada:`, commiteada sola con `higiene: <fecha> — <su carpeta> a medias`, que no es un
  `— cierre` y no mueve desde dónde miras— y empieza la tuya.
- **El árbol, limpio**: `git status --porcelain` sin código sin commitear —lo de una unidad
  bloqueada está apartado en su stash y no cuenta—. Si lo hay, no es tuyo: para y di qué rutas
  son.
- **La carpeta de esta pasada** sale del cursor: si `AHORA.md` lleva `oleada:`, corres dentro
  de esa oleada, y es `evidence/OLEADA-<fecha>-<desde>/higiene/` —`higiene-b/` si ésa ya está
  cerrada—, con la `oleada` y el `desde` del cursor; si no,
  `evidence/HIGIENE-<AAAA-MM-DD>-<commit>/`, como dice `${CLAUDE_PLUGIN_ROOT}/apoyo/estado.md`
  §2. Si ya existe sin `cerrada:` ni `propuestas.md` —se cortó antes de que volviera el
  agente—, es ésta: sigue en ella, sin `-b`. Al crearla, la primera línea de su `result.txt` es
  la `alcance:` de ese apartado, y lo que mira, «todo el repo desde <el commit del paso 3>».
  Todo lo que sigue se guarda en ella.
- **La suite, en verde antes de tocar nada**: `<COMMAND_TEST>`, con la salida a `antes.log` en esa
  carpeta. Si el código es el mismo de la última corrida entera —desde el commit de esa firma no ha
  cambiado ninguno, `git diff --stat <firma> HEAD` sin rutas de código ni de tests—, vale aquélla:
  apunta cuál en `result.txt` y no la repitas. En rojo, esto no corre: dilo, con la unidad dueña del
  rojo si se sabe. Verde, aquí y tras cada grupo, admite el rojo esperado de
  `build-unit/retirar-prueba.md`.

## 2. Los instrumentos

Con las órdenes de `obra/stack.md`, cada una con la salida entera a su fichero en la carpeta, como
manda su «Política de evidencia»:

```
   <COMMAND_DUPLICATION>   bloques repetidos, en cualquier lenguaje
   <COMMAND_DEAD_CODE>     exportaciones, ficheros y dependencias que nadie usa
```

Su código de salida no decide nada: un instrumento que «falla» porque encontró algo ha hecho su
trabajo. Si una es «no aplica» o no está instalada, dilo y sigue con la otra; sin ninguna, el
agente lee igual, con búsquedas.

Y el tamaño, que ningún instrumento señala: los ficheros de código propios —con `Glob`, sin
tests, generados, dependencias ni lo declarativo: esquemas, catálogos de textos, hojas de
muestras— y sus líneas, con un `grep -c -H '' <fichero> <fichero> …` suelto —una línea
`fichero:recuento` por fichero, también si es uno solo (`-H`), y cabe en el `Bash(grep *)` de
esta skill—, a `tamanos.log` en la
carpeta. Es por dónde empieza el agente a buscar «el módulo que mezcla»; el tamaño no decide
nada por sí solo.

Y las notas: las líneas `hallazgo: … — nota` de los `result.txt` de las unidades firmadas desde el
último `higiene: … — cierre`, las que hablan de código. Y los bloqueos,
`grep -H '^bloqueo:' evidence/*/result.txt`, que dice de qué unidad es cada uno, de todas las
firmadas —con cientos, de las treinta últimas—: cada una arregló el suyo, y el mismo tropiezo en
tres no lo ha visto nadie.

## 3. El agente propone

Lanza `anystack:jardinero` con la carpeta de esta pasada, las notas, los bloqueos, y desde qué
commit mirar: el último `higiene: … — cierre`, o el `init-build:` si no hubo ninguno. Devuelve
propuestas y no edita nada. En cuanto vuelva, guarda su respuesta tal cual en `propuestas.md`, en la
carpeta: es lo que permite retomar sin lanzarlo otra vez.

## 4. Tú aplicas

Por cada propuesta, comprueba su puntero antes de usarla —el agente también se equivoca—, y:

```
   ¿cambia lo que afirma la evidencia de una unidad firmada?   no se toca aquí. Al resumen,
   —un valor que se ve, una respuesta, un texto, un estado—    con la unidad dueña
   ¿lo «muerto» lo va a usar una unidad sin construir?         no está muerto: se deja
   —mira lo que declaran las que faltan: sus `uses`, «Qué
   usa y por qué», «Cómo ocurre»; criterios aún no tienen—
   ¿pide decidir algo de producto?                             no es higiene: al resumen
   lo demás: conserva el comportamiento                        se aplica
```

**Una clase que vuelve se cierra, no solo se unifica.** En el mismo grupo que la unifica: su `grep`
entra en la orden de lint de `obra/stack.md` —o en lo que esa orden corre—, y falla si encuentra
algo fuera de la definición única. Y lo que dice, una línea en «Patrones», o en el fichero de su
zona si solo vale ahí (`${CLAUDE_PLUGIN_ROOT}/skills/build-unit/trampas.md` §El tamaño), con su `DEC-nnn`
—`trigger: /higiene`—, como manda `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` §3: así el contrato y el
revisor de la siguiente unidad la ven antes de que se construya, y no una higiene después. Si no se
puede buscar con `grep`, solo la línea. Si unificarla cambia la evidencia de una unidad firmada, la
clase entera va al resumen, sin cerrar.

Lo que sobra se borra, no se rodea. Aplica de uno en uno, o en grupos pequeños que se entiendan
juntos, y después de cada grupo, `<COMMAND_LINT>` y los tests de lo que toca —la orden de su capa—,
con la salida a la carpeta. La suite entera va una vez, al final; si tarda menos de un par de
minutos, también tras cada grupo:

```
   verde   commit del grupo —`higiene: <fecha> — <qué>`, ruta a ruta— y una línea en
           result.txt que lo dé por aplicado. Así el árbol queda limpio entre grupo y
           grupo, y un corte no deja nada a medias
   rojo    revierte el grupo —`git reset -q`, que un `git mv` deja preparado lo que creó;
           `git checkout HEAD -- <sus rutas>`; y lo que creó, `git clean -f -- <ruta>`—
           y anótalo en result.txt como revertido: aquí no se depura. Corre otra vez lo que
           fallaba: si sigue en rojo sin él, no era suyo. Revierte los ya aplicados, como al
           final de este paso; si sin ninguno sigue, la suite ya estaba así y, como en el
           paso 1, esto no sigue: dilo, con la unidad dueña
```

**Ningún test se borra ni se afloja para que un cambio pase**; un test que solo probaba el
código borrado se va con él, y se dice.

Al final, la suite entera —en verde como arriba, con su rojo esperado—, `<COMMAND_BUILD>` y
`<COMMAND_LINT>`, con la salida a la carpeta. Si algo falla, busca el grupo que lo rompió: revierte
los de esta pasada, del último hacia atrás, y tras cada uno corre solo lo que fallaba, hasta que pase —`git revert --no-commit <commit>` y
commit `higiene: <fecha> — revierte <qué>`—, y anótalo. Los que no eran, reponlos, revirtiendo su
reversión —el que choque, `git revert --abort` y al resumen—, y al acabar, la suite entera otra vez. Si sin ninguno sigue fallando, no era de esta
pasada: repónlos todos y dilo, con la unidad dueña si se sabe.

## 5. Cerrar

- **El tamaño de `obra/stack.md`**: `wc -m obra/stack.md`. Si pasa de 40.000 caracteres, repártelo
  ahora como dice `${CLAUDE_PLUGIN_ROOT}/skills/build-unit/trampas.md` §El tamaño: por zonas, a
  `obra/patrones/`, y las órdenes por extenso, a `obra/ordenes.md`, sin perder una línea. En su
  commit, `higiene: <fecha> — stack.md, repartido por zonas`. No toca código: no pide la suite.
- `result.txt`, en la carpeta: qué señalaron los instrumentos, qué propuso el agente, qué se
  aplicó, qué se revirtió y qué no se tocó, con su porqué. Sin recuentos: qué y dónde. Su última
  línea, `cerrada: <fecha>`: es lo que distingue una pasada terminada de una cortada.
- Un último commit, `higiene: <fecha> — cierre`, con esa carpeta. Sin nada que aplicar,
  commitea igual: dice que se miró, y es desde donde mira la siguiente.
- Di, corto: lo aplicado, y las clases que se cerraron y con qué; lo que no se tocó porque
  cambiaría la evidencia de una unidad firmada, con esa unidad —es candidato a
  `/audit-product`—; y lo que resultó ser una decisión de producto.

Invocada por `/build-loop`, devuélvele el control. A mano, para aquí: no se sube nada.
