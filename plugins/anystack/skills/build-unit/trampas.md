# /build-unit — escribir una trampa (paso 10)

Lo abren `SKILL.md` —antes del cuarto intento y en el paso 10—, `bloquear.md` y
`retirar-prueba.md`, cuando un fallo se llevó dos intentos o más y la causa no fue producto sino
herramienta o entorno: un servidor rancio, dos suites que se pisan, una captura que sale tarde.
La siguiente unidad va a caer en ella igual. Un tropiezo de un intento no es una trampa: dos es
el mínimo para que sea patrón y no ruido.

Primero: ¿se cierra de clase? Si cambiar la orden o la configuración hace que no pueda volver a
pasar, cámbiala y no escribas nada: está cerrada.

Si no, escríbela donde muerde, en tres líneas —síntoma → comprobación → regla—:

```
   muerde al correr una orden canónica    una línea de comentario junto a esa orden, en
                                          obra/stack.md. Una por orden: si ya tiene la
                                          suya, se funden, o la vieja pasa a stack-infra.md
   muerde al escribir o leer tests        junto a la orden de test de esa capa, en
                                          obra/stack.md. No en .claude/rules/testing.md:
                                          .claude/ es de la persona: la obra no escribe ahí
   muerde al conducir la app              la apunta validate-runtime, en su memoria. Si la
                                          descubriste tú, pásasela en su siguiente encargo
                                          para que la apunte
```

Y el relato largo —qué pasó, qué parecía, qué la cerró— en `obra/stack-infra.md`, en «Trampas
medidas», con su fecha.

- Sin orden o hecho que la cierre no es una trampa: es una opinión, y no entra.
- Lo que salió bien no se escribe: está en el código, en los tests y en las órdenes.

## El tamaño

Lo abre el paso 10 de `SKILL.md` si la unidad tocó `obra/stack.md`, `obra/patrones/`,
`obra/ordenes.md` o `CLAUDE.md`; y `/higiene`, al cerrar. `stack.md` y `CLAUDE.md` se cargan
enteros en cada sesión, y Claude Code avisa cuando entre todos pasan de 150.000 caracteres:
**`stack.md` no pasa de 40.000**. Mídelo con `wc -m obra/stack.md`. Cada cosa, en su sitio al
escribirla:

```
   un patrón que vale para cualquier       «Patrones» de obra/stack.md
   unidad, toque lo que toque
   el que solo vale al tocar una parte     obra/patrones/<zona>.md: su línea, con su DEC-nnn.
   —las rutas y la API de una sección,     Una zona nueva, además, su fila en «Por zona» de
   un motor, un flujo, una capa entera—    «Patrones»: qué se toca cuando hay que leerla
   el que nació en una sección y vale      la zona de su capa, no la de la sección: nadie abre
   para cualquier pantalla, o para         la de avisos para hacer cuotas. Un componente de
   cualquier código del servidor           diálogo, el foco, la forma de una ruta, un candado.
                                           Si una línea mezcla las dos cosas, se parte
   una orden                               «Órdenes canónicas» de obra/stack.md: su llamada,
                                           qué hace en una o dos líneas, y su trampa
   lo demás de esa orden —variantes,       su sección de obra/ordenes.md. Una bandera nueva
   códigos de salida, qué deja—            de una orden que ya está va ahí, no a stack.md
   la orden que solo vale para una unidad  su «Cómo se comprueba» (paso 10)
   el relato largo de una trampa           «Trampas medidas» (arriba)
   lo que la obra no ejecuta               obra/stack-infra.md
   lo que ya no es cierto                  fuera
```

Si `stack.md` pasa de 40.000 y en `HEAD` no pasaba —`git cat-file -s HEAD:obra/stack.md`, que da
bytes: un poco más que caracteres—, no se firma así: saca a su zona o a `obra/ordenes.md` lo que no
vale para cualquier unidad, empezando por lo tuyo, hasta que quepa. Si en `HEAD` ya pasaba, la
unidad solo coloca lo suyo, y lo reparte entero la siguiente `/higiene`. Se mueve, no se resume ni
se borra: cada línea que sale está entera en su destino, y se comprueba con `Grep` antes de seguir.
Es mover un texto, no decidir: no lleva entrada en `DECISIONS.md`, y un `written_to` que dice
`stack.md/Patrones` vale también para lo que está en su zona.

En un producto anterior a las zonas, la primera línea que va a una crea lo que falta, copiado de
`${CLAUDE_PLUGIN_ROOT}/templates/producto/`: «Por zona», con su párrafo, de `obra/stack.md`; y las
líneas de `obra/patrones/` de `CLAUDE.md` —en «Dónde está cada cosa» y en «Compact instructions»—.
Sin ellas, quien no corre `/build-unit` no sabe que esos ficheros existen ni que obligan.

Un fichero de zona que pase de 20.000 se parte en dos zonas, cada una con su fila.
