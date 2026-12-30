---
id: SCR-000
kind: ui                  # foundation · ui · backend
platforms: [web]          # web · android · ios · cli · desktop — o [all] si no tiene superficie
route: /<ruta>            # null si no tiene. Con móvil, una por plataforma: { web: /<ruta>, android: <enlace profundo>, ios: <enlace profundo> }
order: 10
after: [SCR-000]          # en una sola línea: de ella sale el mapa. Las unidades que tienen que estar firmadas antes
uses: [DOM-<entidad>]     # los ficheros de compartido/ que hay que leer para construirla
ui_states: [cargando, vacio, error, lleno]    # y obsoleto si el dato puede llegar tarde; [] si no tiene pantalla
design_ref:               # lo escribe /design-ref. Vacío en kind: ui = todavía sin contrato visual
redactado_por: "<PERSONA | /blueprint, /new-unit, /build-unit o /audit-product AAAA-MM-DD>"
---

# SCR-000 — `<NOMBRE_QUE_VE_EL_USUARIO>`

## Qué consigue el actor

Como `<ACTOR>`, `<QUÉ_CONSIGUE>`, para `<BENEFICIO>`.

- **Llega desde:** `<pantalla, evento o enlace>`, con `<el dato que ya tiene que existir>`.
- **Al terminar:** queda guardado `<QUÉ_CAMBIA>`, responde `<QUÉ>`, deja en el registro `<QUÉ,
  o «nada»>`, se ve `<QUÉ_AVISO>` y se va a `<DESTINO>`.
- **Hace cierta:** `<BR-n, o el AGE-n que construye esta unidad>`: el caso que vale ocurre en `<el paso o la variante>`; el que no se
  permite lo rechaza `<la variante o el ERR-n>`. O «ninguna».
- **Mide:** `<el número de PRODUCT.md §10 o la métrica de §11 que se comprueba aquí, con su
  valor o «sin fijar» — o «nada»>`

## Cómo ocurre

1. `<PASO>`
2. `<PASO>`

**Variantes:**

| Cuándo | Qué pasa | Cómo acaba |
|---|---|---|
| `<condición>` | `<…>` | `<…>` |

**Lo que valida al entrar:**

| Campo | Tipo lógico | Obligatorio | Regla |
|---|---|:-:|---|
| `<campo>` | `<tipo>` | sí/no | `<regla, o DOM-x/INV-n>` |

La acción `<es / no es>` una sola transacción, y repetirla `<es / no es>` seguro: una repetición
se reconoce por `<LA_CLAVE, o el CORE-n que la fija>`.

## Qué usa y por qué

Cada línea, un puntero con las reglas concretas que le aplican —a `compartido/`, o a «Lo
propio» de abajo, sin prefijo—, o «no aplica porque…».

- **Dato:** `<DOM-x/VU-1, DATA-y/VU-2 — o VU-1 de «Lo propio»>`
- **Reglas de la entidad:** `<DOM-x/INV-1, la transición que ejecuta DOM-x/TR-1, las prohibidas DOM-x/TP-2>`
- **Reglas de todo el sistema:** `<CORE-n>`
- **Integración:** `<INT-y/F-1 — o no aplica porque…>`
- **Motor:** `<ENG-z/R-1 — o no aplica porque…>`
- **Flujo:** `<PIPE-w — o no aplica porque…>`
- **Arnés y bloques de agentes:** `<AGT-…, BLQ-…, EST-…/FI-n, AGE-n — o no aplica porque nada de esta unidad llama a un modelo>` Sin ningún agente
  en el producto, esta línea se borra.
- **Armazón:** `<ARM-1, ARM-3 — los componentes compartidos que usa>`

## Quién puede

`<PERM-n>`: `<quién puede y quién no, en una frase>`. Lo que no puede ver la segunda identidad
de prueba: `<QUÉ>`.

## Estados de pantalla

Sin pantalla, esta sección y «Lo que se ve» dicen «No tiene pantalla», y nada más. Si la ruta la abrió otra
unidad, los estados son de aquélla: aquí, y en `ui_states`, solo los que ésta añade.

| Estado | Qué se ve | Qué se puede hacer |
|---|---|---|
| cargando | `<…>` | `<…>` |
| vacio | `<mensaje>` | `<acción principal>` |
| error | `<mensaje>` | `<reintentar…>` |
| lleno | `<contenido>` | `<acciones>` |

Se abre en `<ESTADO>`. Si el dato puede llegar tarde, también `obsoleto`; el que no tenga de
los cuatro, fuera, con su porqué aquí, salvo si la ruta la abrió otra. Y cada acción que se deshabilita, con cuándo. Lo que ve
quien no tiene permiso no es un estado: lo dice el «Al denegar» de su `PERM-*`.

## Qué puede fallar

Los errores propios de esta unidad, cada uno con su tipo de `comun/errores.md`. Cada transición
prohibida y cada fallo de integración que la unidad cita tiene aquí el suyo: es donde lleva su
mensaje.

### ERR-1 — `<NOMBRE>`  (tipo: `<ERR-conflicto>`)

- **Cuándo ocurre:** `<la condición —que es también cómo se provoca—, y la TP-n o el F-n de donde viene, si viene de uno>`
- **Qué se ve:** `<el mensaje literal>`
- **Qué puede hacer:** `<la salida>`
- **Qué responde:** `<el código, y si persiste algo o no persiste nada>`
- **Qué queda en el registro:** `<la línea que tiene que aparecer, o «la del tipo»>`
- **Qué no pasa:** `<lo que se comprueba mirando>`

## Lo propio: `<qué>`

> Solo si esta unidad tiene algo que no usa ninguna otra; cómo se escribe lo dice
> `blueprint/README.md`. Si no tiene nada, se borra.

## Lo que se ve

- **Diseño:** el de `design_ref`. **Componentes que reutiliza:** `<ARM-3: …>`
- **Controles obligatorios:** `<los que el diseño no puede perder: la acción principal, el campo
  que exige una regla, la salida de un error>`
- **Dónde aparece cada dato:**

| Dato | Dónde en la pantalla | Formato |
|---|---|---|
| `<DOM-x/VU-1>` | `<selector o componente — la fija /build-unit>` | `<ARM-6>` |

- **Textos:** `<los literales que fija el producto>`
- **Adaptación y accesibilidad propias:** `<lo que se salga de ARM-7, o «las de ARM-7»>`
- **Diferencias entre plataformas:** `<lo que cambia entre web, Android e iOS, o «ninguna»>`

## Criterios

«lo rellena el contrato de su oleada»

Los deriva de lo que afirma este fichero el contrato de la oleada que la construye, y quita la
línea de arriba; hasta entonces, debajo solo van los que trae una persona, cada uno con su línea
(`apoyo/criterios.md` del plugin). Numerados —los tests los citan: uno nuevo va al final, uno
que se quita se queda «anulado» y ningún número se reutiliza—, cada uno con un hecho observable
y, entre paréntesis, su origen: el ID de la regla de la que sale, o, si no tiene,
`(Al terminar)`, `(Lo que valida)`, `(Cómo ocurre)`, `(ui_states)`, `(Mide)`, `(design_ref)` o,
en un criterio de borde, `(borde: <clase>)`, con el ID de su regla detrás si lo tiene. Las
formas: «Cuando…», «Si…», «Mientras `<estado>`…», «Donde `<contexto o rol>`…».

- **AC1:** Cuando `<…>`, el sistema `<…>`. (`<BR-n>`)
- **AC2:** Si `<la condición de ERR-1>`, el sistema `<lo que ERR-1 promete>`. (ERR-1)
- **AC3:** Cuando `<la segunda identidad pide por su id lo que no es suyo>`, el sistema `<lo deniega con …>`. (`<PERM-n>`)

## Cómo se comprueba

«lo rellena el contrato de su oleada»

Lo escribe el contrato con los criterios; hasta entonces, debajo solo va lo que una persona
pidió comprobar, con su línea. Las órdenes llevan el nombre que les da `stack.md`; aquí no se
inventa ninguna.

```yaml
tests: ["<COMMAND_TEST_UI>", "<COMMAND_TEST_API>"]
semilla: "<los escenarios de semilla que necesita —vacio, lleno, de_otro…, de su DOM-* o de «Lo propio»— y cómo se crean cada vez igual: <COMMAND_SEED>, una escritura por la API…>"
ordenes_propias: []       # la que solo vale para esta unidad —la de su flujo, el registro de su servicio—; la añade /build-unit
comprobacion_del_dato:
  consulta_al_almacen: "<la consulta real que enseña lo que se ve — la fija /build-unit>"
  sonda_de_la_api: "<el endpoint o servicio real — la fija /build-unit>"
  donde_se_ve: "<el selector o componente — la fija /build-unit>"      # sin pantalla: «no aplica»
  se_espera: "Lo que se ve es lo que devuelve la API y lo que hay en el almacén, con los permisos de quien mira."
evidencia:                # quita lo que no tenga; sin pantalla, la evidencia es la respuesta del servicio, su registro y el almacén
  web: [captura, consola, red]
  vistas: [{ nombre: escritorio, ancho: 1440, alto: 900 }, { nombre: movil, ancho: 390, alto: 844 }]
  movil: [captura, registro_del_dispositivo, grabacion_del_flujo]
limpio: "sin errores en la consola, sin 5xx ni excepciones sin controlar, sin restricciones violadas"
```

## Antes de darla por buena

- `after` solo nombra unidades que existen —con el armazón, si es `ui` y lo hay—, y `uses`,
  ficheros que existen.
- Cada ID citado en el cuerpo existe en el fichero que se nombra.
- Cada paso de «Cómo ocurre» y cada variante nombran un hecho observable, sin palabras-señal
  (`blueprint/README.md`), y lo que hacen —reintentar, autorizar, cambiar de estado— cita la
  regla que lo gobierna. Igual cada criterio que ya tenga.
- Cada `BR-*` de «Hace cierta» tiene aquí su caso que vale y el que no se permite, y lo que
  «Mide», su número o «sin fijar».
- Hasta su contrato, «Criterios» y «Cómo se comprueba» llevan su marca, y debajo solo lo que
  trae una persona, con su línea. Después, cada afirmación observable tiene su criterio
  (`apoyo/criterios.md` §2): cada variante, cada `ERR-n`, cada transición prohibida, cada
  permiso con su caso de negación, cada lado de cada `BR-*`, cada estado.
- Cada transición prohibida y cada fallo de integración que cita tienen su `ERR-n`.
- Con pantalla, cada estado de `ui_states` está descrito, y el que falta de los cuatro dice por
  qué, salvo si la ruta la abrió otra.
- Cada dato que se ve tiene su fila de valor único, citada en «Lo que se ve», con su origen en
  el almacén y en la API.
- Lo que decide o calcula cita la regla de su motor, sin copiarla en «Cómo ocurre».
- Nada depende de constantes del cliente, JSON local ni respuestas simuladas.
