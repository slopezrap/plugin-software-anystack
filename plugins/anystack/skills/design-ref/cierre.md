# /design-ref — la pasada de cierre (paso 9)

Lo abre el paso 9 de `SKILL.md`, en otra llamada, cuando la última unidad del `lote:` está
firmada otra vez. La batería sale de `${CLAUDE_PLUGIN_ROOT}/apoyo/bateria.md`, y una prueba se
retira con `${CLAUDE_PLUGIN_ROOT}/skills/build-unit/retirar-prueba.md`: `SKILL.md` los nombra
para abrirlos con éste.

Quedan cosas que una revisión por unidad no puede ver:

- **Lo que se quedó huérfano.** Componentes, estilos, iconos y utilidades del diseño viejo.
  Por cada cosa que el diseño anterior usaba, ¿la sigue citando alguien? Lo que no, se borra,
  no se rodea.
- **Lo que divergió entre ellas.** Compáralas entre sí, no contra la maqueta: el mismo estado
  pintado de dos formas, el mismo dato con dos formatos, dos versiones del mismo control.
- **Una vuelta como una persona**, con `anystack:validate-runtime`, por un camino que cruce
  varias de las rediseñadas —entrar, hacer algo que escriba, salir—, con el objetivo listo
  antes. Es lo que solo se ve enlazando.
- **La batería declarada, con su alcance de `/design-ref`**: los errores visibles —su mensaje, su
  salida y sobre todo lo que no puede pasar— y los estados declarados de cada pantalla tocada.
  Provocados, no mirados en la maqueta. **Mientras quede uno sin provocar, no se escribe la entrada
  de cierre** —salvo lo que la batería deja `pendiente:` porque no hay con qué, que se dice en
  ella—: un estado que se pierde es producto. Con la batería hecha, detén el runtime
  (`${CLAUDE_PLUGIN_ROOT}/skills/build-unit/prueba-en-vivo.md` §1).

Lo que salga es una tarea: pequeño y claro, se arregla ahora, con su test y la suite; si cambia
lo que afirma la evidencia de una unidad, se le retira la prueba y vuelve por su `/build-unit`;
si pide criterios propios, es `/new-unit`. Toda la evidencia de la pasada, también la de
`validate-runtime`, va a `evidence/DESIGN-<DEC-ID>/`, no a la carpeta de ninguna unidad.

**Al terminar, su entrada de cierre** en `DECISIONS.md`, con `trigger: /design-ref cierre
<DEC-ID>`: qué se miró, qué salió, y que el rediseño queda cerrado; su cuerpo y su
`written_to`, como dice `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` §4. Es la única señal de que
el lote terminó; si la pasada retiró alguna prueba, la lleva en su `reopens:`. Commit
`design-ref: cierre <DEC-ID>` —los dos con el ID del rediseño, no con el de esta entrada—, ruta a
ruta, con lo arreglado, `evidence/DESIGN-<DEC-ID>/`, lo
movido a `history/`, la memoria de `validate-runtime` si la escribió y la entrada; y después
`anystack:reslice` con la herramienta `Skill`: ese commit enciende la señal, y es quien la
apaga.
