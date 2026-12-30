---
id: BLQ-<bloque>
uses: [AGT-<arnes>, EST-<obra>]     # EST, si deja ficheros; también el DOM-* cuyo estado cambia, y el INT-*, el ENG-* y el PIPE-* que nombra
redactado_por: "<PERSONA | /blueprint o /new-unit AAAA-MM-DD>"
---

# BLQ-<bloque> — `<DE QUÉ, A QUÉ>`

> Un trabajo que el principal encarga a otros agentes: uno hace, el código comprueba y otro revisa
> (`comun/agentes.md`, `AGE-3`). Si es una sola decisión con entrada y salida, y la llama el
> código, no es un bloque: es un `ENG-*`.

**Qué entrega:** `<EL_ARTEFACTO, observable>` · **De dónde sale:** `<BR-n, o la línea de ORIGINAL.md>`

| | Quién | Qué hace |
|---|---|---|
| **Hace** | `<agente · nadie, si solo mira lo que ya hicieron otros>` | `<…>` |
| **Comprueba el código** | `<verificador — con dos reglas o más, su ENG-*>` | `<lo que se decide sin modelo: forma, cálculo, citas, permisos; cada cosa, con su R-n o su verificador, que recibe el campo que mira>` |
| **Revisa** | `<otro agente, de cero cada vez>` | `<contra qué lo compara>` |
| **Aprueba** | `<la persona, el principal o nadie; con hacia_fuera, siempre una persona>` | `<en qué caso, cuánto se la espera y qué pasa si no contesta>` |

Las herramientas, el alias y las instrucciones de cada agente, en su fila de `AGT-<arnes>`.

```yaml
entrada: "<lo que recibe quien hace, y de dónde sale>"
lee: [FI-<n>]                 # de EST-<obra>; si no deja ficheros, DOM-x/VU-n, o DOM-x y el campo si nadie lo ve. Solo lo que necesita
escribe: [FI-<n>]             # sin ficheros, como en `lee`
mira_quien_revisa: [FI-<n>]   # la entrega entera, lo que pidió la persona y todo con lo que se compara, con el origen de cada dato; sin ficheros, como en `lee`
esquema_de_salida: "<el esquema cerrado, donde caben también no poder y discutir un fallo>"
salida_sin_resultado: "<qué entrega quien hace si no puede —falta un dato, no está claro—, y si va a quien revisa o directo al principal>"
salida_de_la_revision: "<cada fallo: qué, en qué fichero y línea, o en qué campo, y cuándo se da por cerrado>"   # la devuelve; si queda en un fichero, lo escribe el código
# los números de aquí abajo, si nadie los dijo: un valor de partida, con una sola decisión `juicio:` para todos y qué los confirma
vueltas: <N>                  # cuántas veces se corrige antes de que decida el principal
si_no_acaba: "<agotadas las vueltas o los límites, decide el principal: otra manera, apartarlo o preguntar a la persona>"
necesita_antes: "<nada | el BLQ-* que tiene que haber acabado>"
a_la_vez: "<N, y por qué clave: uno por conversación, uno por obra…>"   # lo que no cabe queda `en_cola`
si_cambia_el_encargo: "<con uno a medias: qué se para, qué vale de lo hecho y qué se rehace>"
sin_revisor_porque: "<cómo decide entero el código, o el principal>"   # se borra si hay revisor
limites: { max_pasos: <N>, presupuesto: "<CANTIDAD_Y_UNIDAD>" }        # por encargo, con todas sus vueltas dentro
repetir_es_seguro: "<con qué clave se reconoce el mismo encargo, y cómo distingue un doble clic de un segundo intento pedido>"
hacia_fuera: "<qué sale fuera o no se deshace, cuándo —al aprobarse, o a la hora de su PIPE-*—, por qué INT-*, y quién lo aprueba: cada vez, o con un permiso de antes, PERM-n y sus límites>"   # AGE-8; se borra si no hace nada así
pasos_propios: ["<lo que se ve bajo `haciendo`, en palabras de la persona>"]
evaluacion:                   # si lo que entrega es un juicio que el código no puede decidir; si no: no_aplica_porque
  conjunto_de_referencia: "<ruta, o el DOM-* que guarda los casos>"
  de_partida: "<persona: la línea que trae los casos | agente: los escribe uno que no construye el bloque, provisionales hasta que una persona los confirme, en la pantalla de revisión o con sus primeras N aprobaciones; y si llevan fotos o documentos, quién los da>"
  criterios: ["<CRITERIO>"]
  umbral: <N>
  no_puede_fallar: ["<el criterio que no admite ni un caso mal, aparte del umbral>"]   # se borra si no hay ninguno
  en_vivo: { juzgado: "<qué parte>", revisado: "<qué parte>", sin_juez: null, no_aplica_porque: null }   # AGT/EVAL
```

- **El orden no cambia:** el código antes que el revisor. Lo que el código puede rechazar no gasta
  una revisión.
- **Quien hace entrega con su herramienta —o con su salida, si es una `llamada_unica`—; esa entrega
  dispara la comprobación** y, si pasa, el
  núcleo abre a quien revisa y le devuelve los fallos a quien lo hizo. El principal lo sabe todo.
- **Cada salida tiene su transición en `DOM-encargo`**: hecho, sin resultado, vueltas agotadas, fallo
  discutido, apartado y vuelto a pedir.
- **Quien revisa no lo ha hecho**: conversación aparte, sin lo que pensó quien lo hizo, y sin
  herramientas de escribir. Que revise no sustituye a la evaluación con casos reales de `AGT/EVAL`.
- **Lo que revisa quien revisa se cierra, no se repite entero**: en la vuelta siguiente se mira si
  cada fallo quedó arreglado.
- **Con `hacia_fuera`, sale justo lo aprobado**: si cambia después del sí, se aprueba otra vez. Tras un
  corte se le pregunta al proveedor si salió; si no lo dice, no se repite, y lo sabe el principal.

## Cómo se prueba

La batería del plugin (`apoyo/bateria-agentes.md`) lo deriva de esta ficha: una salida que
rechaza el código, un fallo que caza quien revisa, las vueltas agotadas, un corte a mitad y el
estado comparado en los tres sitios.

## Antes de darlo por bueno

- Entrada, esquema de salida y verificador dicen hechos observables; `vueltas`, `limites` y
  `a_la_vez`, con números; y `si_cambia_el_encargo`, dicho.
- Quien revisa es otro, empieza de cero y no puede escribir; o `sin_revisor_porque` lo explica.
- `salida_sin_resultado` dice qué pasa cuando quien hace no puede.
- `si_no_acaba` deja la decisión en el principal, nunca en el código.
- Quien hace y quien revisa tienen su fila en «Los agentes, uno a uno» de su `AGT-*`.
- Si algo sale fuera o no se deshace, `hacia_fuera` nombra su `INT-*`, que dice con qué clave se reconoce
  la repetición, y lo aprueba una persona. Si no, el campo no está.
- El estado es el de `AGE-4`, sin campos propios fuera de `pasos_propios`.
