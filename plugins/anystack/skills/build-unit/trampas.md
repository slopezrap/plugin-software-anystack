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

Lo abre el paso 10 de `SKILL.md` si la unidad tocó `obra/stack.md` o `CLAUDE.md`. Los dos se
cargan en cada sesión. El total de `stack.md` no es la señal —el de `CLAUDE.md` lo mide
`/status`—: «Patrones» y cada orden con su trampa se quedan, midan lo que midan, porque los lee
o los corre cada unidad. Lo que sí sale de cualquiera de los dos, al escribirlo: la orden
que solo vale para una unidad, a su «Cómo se comprueba» (paso 10); el relato largo de una
trampa, a «Trampas medidas» (arriba); lo que la obra no ejecuta, a `obra/stack-infra.md`; y una
nota que ya no es cierta —«aún no hay código», con el esqueleto firmado—, fuera.
