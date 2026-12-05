---
name: blueprint
description: Convierte la idea de un producto, en las palabras de quien lo quiere, en el blueprint —PRODUCT.md, DECISIONS.md y las zonas comun/, compartido/ y unidades/— desde los moldes. Se ejecuta después de /arranque y antes de /audit-blueprint.
disable-model-invocation: true
argument-hint: "[ruta a la idea, a un brief, a las respuestas de las preguntas o a una carpeta de notas]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash(git *)
---

# /blueprint

De una idea a un plan que se puede construir y comprobar. `$ARGUMENTS` es dónde está la idea:
un fichero, un PDF, una carpeta con notas, o nada —y entonces se pregunta—. El caso más común
es «bajar» un documento que ya existe: aquí se reparte en las zonas sin perder nada, y que no se
ha perdido nada lo comprueba después `/audit-blueprint`.

Lo que sale son ficheros, y **ninguna regla que no se pueda observar ni cifra sin origen**
(`blueprint/README.md`, «Qué hace buena una regla»).

Nada de lo que redactas cuenta como escrito por una persona (`decidir.md` §1): cada fichero que
escribes lleva `redactado_por: /blueprint <AAAA-MM-DD>` en su cabecera, y ese campo no lo
cambias nunca.

Antes de escribir, abre con `Read`:

- `blueprint/README.md` — qué va en cada zona;
- `${CLAUDE_PLUGIN_ROOT}/apoyo/cortar.md` — qué es una unidad, las fundaciones y lo que falta siempre;
- `${CLAUDE_PLUGIN_ROOT}/apoyo/decidir.md` — con qué apoyo se decide lo que nadie dijo;
- `${CLAUDE_PLUGIN_ROOT}/apoyo/preguntas.md` — las preguntas que contesta un blueprint completo,
  y a qué fichero va cada apartado.

## 1. Antes de empezar

- **¿Corrió `/arranque`?** Si no existe `blueprint/README.md`, para y mándalo primero.
- **¿Es un `/blueprint` que se cortó?** Si hay cambios sin commitear en `blueprint/` y son de
  esta skill —`ORIGINAL.md` lleva su línea «Añadido por /blueprint», o algún fichero su
  `redactado_por: /blueprint`—, es una pasada que no llegó al final: se retoma. Mira qué ficheros
  existen ya y qué apartados del documento faltan por bajar; no vuelvas a preguntar lo que ya
  está en `ORIGINAL.md`.
- **¿Ya hay blueprint?** Si `PRODUCT.md` describe un producto —no son los `<…>` del molde— y no
  es el caso anterior, esta skill no es la tuya: no se pisa lo escrito. Sin unidades
  construidas, se edita a mano y se pasa por `/audit-blueprint`; con ellas, lo que falta es
  `/new-unit`. Dilo y para.
- **¿Hay ya código del producto?** Dilo y pregunta antes de seguir: un blueprint escrito
  leyendo el código describe lo que hay y no lo que se quería. Si la persona sigue, el código
  es una fuente de hechos —se cita con su `fichero:línea`—, nunca de intención.
- **¿Hubo un producto anterior** —otra versión, un prototipo, con su `DECISIONS.md` y sus
  `/retro`—? Lee qué costó allí: es lo primero que este blueprint tiene que prevenir. Sus
  reglas no se copian: se vuelven a decidir.
- **Guarda las palabras de quien lo pide, tal cual**, en `blueprint/ORIGINAL.md`, bajo una
  línea `> Añadido por /blueprint el <AAAA-MM-DD>, de <dónde viene>; escrito por <la persona |
  una herramienta, revisado o no por ella>`. Si el documento ya vive en el repo, nómbralo —su
  ruta y su commit; si no está commiteado, commitéalo antes, solo ese fichero— en vez de
  copiarlo: dos copias se desvían. Si viene de fuera, cópialo entero. Si el documento no dice
  quién lo escribió, **es la primera pregunta del paso 2**: de eso depende cuánto pesa cada
  línea suya. Si `ORIGINAL.md` ya tiene algo, añade debajo.

## 2. Preguntar lo que no se puede decidir

Si no hay documento, lo primero es pedir que la persona describa el producto como quiera, sin
orden. Después, las preguntas son las de `preguntas.md`, apartado a apartado: **lo que el
documento ya contesta no se pregunta**, y tampoco lo que se puede decidir desde la finalidad. De
lo que queda, primero lo que más cambia lo que se construye:

1. qué hace y para quién: cada actor, con su objetivo;
2. qué entra en la primera versión y qué queda fuera, aunque parezca útil;
3. las reglas que no se pueden romper, cada una con un caso que vale y uno que no;
4. desde dónde se usa —web, móvil, una API, procesos sin pantalla—, con qué de fuera habla, y
   qué hace cuando eso no responde;
5. qué dato es privado o está regulado, y qué pasa cuando alguien borra lo suyo;
6. cómo se sabrá que la primera versión funciona, con número donde lo haya.

Lo técnico de `preguntas.md` —lo de §2 que su «Va a» manda a `/init-build`, y §19— no se
pregunta aquí: si el documento lo trae, se queda en `ORIGINAL.md` para `/init-build`.

**De una en una**: explica en el chat lo que hace falta para contestarla y qué cambia con cada
respuesta, y después haz la pregunta sola, sin vistas previas. Lo que la persona contesta va a
`ORIGINAL.md` con su fecha: si lo escribió, como lo dijo; si eligió una opción, la pregunta, las
opciones y cuál eligió —las opciones las redactaste tú, y pulsar una no es escribirla—. Lo
demás lo decides con `decidir.md`, con su apoyo dicho.

## 3. Escribir, desde los moldes

Abre cada molde de `${CLAUDE_PLUGIN_ROOT}/templates/blueprint/` justo antes de escribir su
fichero, no todos a la vez, y escribe fichero a fichero: lo escrito está en disco aunque el
contexto se compacte. La lista «Antes de darlo por bueno» del final de cada molde no se copia
al fichero: se queda en el molde, y desde ahí la juzga `/audit-blueprint`.

Los moldes son éstos, y se abren con `Read` por su ruta —la carpeta del plugin no se puede
listar con una orden de consola—:

```
   PRODUCT.md   ORIGINAL.md   DECISIONS.md   README.md
   comun/reglas.md   comun/acceso.md   comun/errores.md   comun/armazon.md
   compartido/DOM-entidad.md    compartido/DATA-vista.md   compartido/INT-sistema.md
   compartido/ENG-motor.md      compartido/PIPE-flujo.md   compartido/AGT-arnes.md
   compartido/JOUR-recorrido.md
   unidades/unidad.md
```

En este orden:

1. **`PRODUCT.md`**: la finalidad. Qué es y para quién, los actores, lo que queda fuera, las
   reglas `BR-*` —cada una observable y con su contraejemplo—, los principios, las palabras, lo
   legal y la calidad con número. Su `status` se queda en `draft` y los tres campos de
   aprobación, vacíos.
2. **`comun/`**, los cuatro: lo que vale para todo el producto. Cortos: se leen en cada unidad.
   Un área que no aplica se dice con su porqué.
3. **`compartido/`**, un fichero por cosa que usen dos unidades o más: `DOM-<entidad>.md`,
   `DATA-<vista>.md`, `INT-<sistema>.md`, `ENG-<motor>.md`, `PIPE-<flujo>.md`, `AGT-<arnes>.md`
   y `JOUR-<recorrido>.md`. El nombre del fichero es su ID, en minúsculas tras el prefijo. Lo
   que es de una sola unidad no viene aquí: va en ella.
4. **`unidades/`**, un fichero por unidad, `SCR-<nnn>-<slug>.md`, cortadas como manda
   `cortar.md`. Cada una con su cabecera —`after` en una sola línea— y las secciones del molde.
   `uses` nombra los ficheros de `compartido/` que hay que leer; el cuerpo cita los ID
   concretos que le aplican. El `design_ref` se deja vacío: lo escribe `/design-ref`.
5. **`DECISIONS.md`**: no cada frase, sino lo que de verdad decidiste tú —lo que tenía una
   alternativa real, lo irreversible, un actor o un `BR-*` que la persona no nombró, lo que
   dejaste fuera sin que ella lo dijera, lo que llenó un hueco de «lo que falta siempre»—, con
   su apoyo, su alternativa, su `trip_wire`, su `written_to` y su fila en el índice.

**Cada apartado del documento va a su sitio:**

```
   qué es, para quién, alcance, reglas de negocio, calidad      PRODUCT.md
   identidad, inquilinos, tiempo, auditoría, idempotencia       comun/reglas.md
   roles, permisos, sesión                                      comun/acceso.md
   cómo falla y qué se ve                                       comun/errores.md, y cada ERR-n en su unidad
   marco, navegación, componentes, rutas, API propia, tokens    comun/armazon.md
   una entidad: vocabulario, invariantes, estados, su dato      compartido/DOM-*  (o su unidad)
   un listado o un resumen que cruza entidades                  compartido/DATA-* (o su unidad)
   un sistema de fuera                                          compartido/INT-*  (o su unidad)
   una decisión o un cálculo                                    compartido/ENG-*  (o su unidad)
   cómo llega un dato al almacén                                compartido/PIPE-* (o su unidad)
   cómo se construye lo que llama a un modelo                   compartido/AGT-*  (o su unidad)
   un recorrido de varias pantallas                             compartido/JOUR-*
   una acción, un caso de uso, lo que se ve en una pantalla     su unidad
   arquitectura, stack, entornos, despliegue, operación         no va al blueprint: se queda en el
                                                                original y lo toma /init-build
```

«(o su unidad)»: en su fichero de unidad, en la sección «Lo propio» que describe
`blueprint/README.md`; salvo lo que se gana una fundación propia (`cortar.md`), que va en
`compartido/` aunque hoy tenga un solo consumidor.

**Lo técnico no se inventa aquí**, salvo una restricción de verdad —una tecnología impuesta,
una región, un presupuesto—, que es producto y va a `PRODUCT.md`. El blueprint dice el qué. La
sección «Dato» de una entidad declara qué clase de almacén es la fuente de la verdad, pero no el
motor ni la versión. Las órdenes de «Cómo se comprueba» se dejan con el nombre que les da
`stack.md` —`<COMMAND_TEST_UI>`—: una orden inventada aquí llega a `/init-build` como «lo que
declara el blueprint». Y los huecos que el molde marca «la fija /init-build» o «la fija
/build-unit» se dejan en hueco, con su `<…>`.

## 4. Comprobar lo que escribiste

Lo mínimo para no entregar lo roto; el repaso entero es `/audit-blueprint`:

- cada fichero de `uses` existe, y cada ID citado en un cuerpo existe en el fichero que nombra;
- `after` solo nombra unidades que existen, y no tiene ciclos;
- cada `BR-*` tiene una unidad que lo cita;
- cada fichero de `compartido/` lo usan dos unidades o más —o es un recorrido, o se gana una
  fundación propia—;
- ningún `<…>` de un molde se ha quedado, salvo los nombres de orden `<COMMAND_*>` y los huecos
  marcados «la fija …»;
- `PRODUCT.md` y cada fichero de `comun/`, `compartido/` y `unidades/` lleva su `redactado_por`.

## 5. Cerrar

Commit `blueprint: <nombre del producto>` con solo `blueprint/`, y para. Di, corto: cuántas
unidades hay y cuáles se pueden construir primero; las decisiones irreversibles y las de
`juicio`, con su `trip_wire`; y **qué tiene que leer la persona antes de seguir**: `PRODUCT.md`
entero —cada `BR-*` con su contraejemplo, y los que decidiste tú, dichos— y la lista de unidades.

**Lo siguiente es `/anystack:audit-blueprint`, en una sesión nueva o tras `/clear`**: quien
acaba de escribir el blueprint ya se ha convencido de él. Después, `/anystack:init-build`, que
empieza preguntando si se aprueba `PRODUCT.md`.
