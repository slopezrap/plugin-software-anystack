---
name: higiene
description: Busca en todo el repo duplicación, código muerto y abstracciones de más — corre los instrumentos, el agente jardinero propone y se aplica lo que conserva el comportamiento, con la suite entera tras cada grupo. La invoca /build-loop al cerrar cada oleada; también se puede lanzar a mano.
allowed-tools: Read, Grep, Glob, Bash(git *)
---

# /higiene

Mira en todo el repo lo que ninguna revisión por unidad ve: la misma regla escrita en dos
unidades, lo que dejó de usarse cuando otra cosa cambió, la abstracción que se quedó con un solo
llamador.

No hay umbrales, ni un porcentaje que cumplir, ni nada que impida subir. **Una pasada**: no se
repite hasta que salga limpia.

## 1. Mirar

- **El candado**: con una unidad en curso en `AHORA.md`, espera. Invocada por `/build-loop`, ya
  está entre unidades.
- **El árbol, limpio**: `git status --porcelain` sin código sin commitear. Lo de una unidad
  bloqueada está apartado en su stash y no cuenta.
- **¿Es una higiene que se cortó?** Si la carpeta `evidence/HIGIENE-*` más reciente —sea de hoy
  o de otro día— tiene su `propuestas.md` y su `result.txt` no acaba en una línea `cerrada:`,
  retómala en esa carpeta: el código que haya sin commitear es un grupo que no llegó a pasar la
  suite —reviértelo, `git checkout -- <sus rutas>`—, y sigue por la primera propuesta que
  `result.txt` no dé por aplicada, revertida o dejada. No lances el agente otra vez.
- **La carpeta de esta pasada**, si no se retoma otra: `evidence/HIGIENE-<AAAA-MM-DD>/`; si la de
  hoy ya existe y está cerrada, con sufijo `-b`. Todo lo que sigue se guarda en ella.
- **La suite, en verde antes de tocar nada**: `<COMMAND_TEST>`, con la salida a `antes.log` en
  la carpeta de esta pasada. Si está en rojo, esto no corre: dilo, con la unidad dueña del rojo
  si se sabe.

## 2. Los instrumentos

Con las órdenes de `obra/stack.md`, cada una con la salida entera a su fichero en la carpeta de
esta pasada y su `echo "exit=$?"` detrás:

```
   <COMMAND_DUPLICATION>   bloques repetidos, en cualquier lenguaje
   <COMMAND_DEAD_CODE>     exportaciones, ficheros y dependencias que nadie usa
```

Su código de salida no decide nada: un instrumento que «falla» porque encontró algo ha hecho
su trabajo. Si una es «no aplica», o no está instalada, dilo y sigue con la otra; sin ninguna,
el agente lee igual, con búsquedas.

**Y las notas**: las líneas `hallazgo: … nota` de los `result.txt` de las unidades firmadas
desde la última higiene, las que hablan de código.

## 3. El agente propone

Lanza **`anystack:jardinero`** con: la carpeta de esta pasada, las notas, y desde qué commit
mirar —el `desde` de la oleada, o el último commit `higiene:`—. Devuelve propuestas y no edita
nada. **En cuanto vuelva, guarda su respuesta tal cual en `propuestas.md`, en la carpeta de esta
pasada.**

## 4. Tú aplicas

Por cada propuesta, comprueba el puntero antes de usarla, y:

```
   ¿cambia lo que AFIRMA la evidencia de una unidad firmada?   no se toca aquí. Al resumen,
   —un valor que se ve, una respuesta, un texto, un estado—    con la unidad dueña
   ¿lo «muerto» lo va a usar una unidad sin construir?         no está muerto: se deja
   —mira los `uses` y los criterios de las que faltan—
   ¿pide decidir algo de producto?                             no es higiene: al resumen
   lo demás: conserva el comportamiento                        se aplica
```

Lo que sobra se borra, no se rodea. Aplica de uno en uno, o en grupos pequeños que se entiendan
juntos. **Después de cada grupo, la suite entera**, con la salida a la carpeta de esta pasada.
En verde, commitea ese grupo —`higiene: <fecha> — <qué>`, ruta a ruta— y escribe una línea en
`result.txt` que lo dé por aplicado: así el árbol queda limpio entre grupo y grupo, y un corte no
deja nada a medias. En rojo, revierte ese grupo —`git checkout -- <sus rutas>`— y anótalo en
`result.txt` como no aplicado: aquí no se depura. **Ningún test se borra ni se afloja para que
un arreglo pase**; un test que solo probaba el código borrado se va con él, y se dice.

Al final, `<COMMAND_BUILD>` y `<COMMAND_LINT>`, con la salida a la carpeta de esta pasada. Si
fallan, revierte el último grupo aplicado y dilo.

## 5. Cerrar

- `result.txt`, en la carpeta de esta pasada: qué señalaron los instrumentos, qué propuso el
  agente, qué se aplicó, qué se revirtió y qué no se tocó, con su porqué. Sin recuentos: qué y
  dónde. Su última línea, `cerrada: <fecha>`: es lo que distingue una pasada terminada de una
  cortada.
- **Un último commit** `higiene: <fecha> — cierre`, con esa carpeta. Sin nada que aplicar,
  commitea igual: dice que se miró.
- **Di, corto**: lo aplicado; lo que no se tocó porque cambiaría la evidencia de una unidad
  firmada, con esa unidad —es candidato a `/audit-product`—; y lo que resultó ser una decisión
  de producto.

Invocada por `/build-loop`, devuélvele el control. A mano, para aquí: no se sube nada.
